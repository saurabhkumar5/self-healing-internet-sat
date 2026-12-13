"""
SysML v2 (textual) -> knowledge graph mapper for the Self-Healing Internet Satellite.

Pipeline:  model/*.sysml  ->  parse  ->  resolve references  ->  knowledge graph
           ->  exports (JSON, GraphML, Neo4j Cypher)  ->  queries  ->  diagrams

The parser handles the subset of SysML v2 textual notation used in this model
(packages, part/port/item/occurrence/state/action definitions and usages, doc
comments, attributes, connect, satisfy, allocate, dependency, transition).
It is not a full SysML v2 parser. Every reference is resolved, and any reference
that cannot be resolved is reported as a model error.

Outputs: results/kg/
"""
import json
import os
import re
import subprocess
import sys
from collections import defaultdict

import networkx as nx

ROOT = os.path.join(os.path.dirname(__file__), "..")
MODEL_DIR = os.path.join(ROOT, "model")
OUT = os.path.join(ROOT, "results", "kg")

KEYWORDS_DEF = {"part def": "PartDef", "port def": "PortDef", "item def": "ItemDef",
                "occurrence def": "OccurrenceDef", "state def": "StateDef", "action def": "ActionDef",
                "requirement def": "RequirementDef", "verification def": "VerificationDef",
                "attribute def": "AttributeDef"}


# =================================================================== parsing
def strip_comments(text):
    docs = []

    def keep_doc(m):
        docs.append(" ".join(m.group(1).split()))
        return f'doc "__DOC{len(docs) - 1}__";'

    text = re.sub(r"doc\s*/\*(.*?)\*/", keep_doc, text, flags=re.S)
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    text = re.sub(r"//[^\n]*", " ", text)
    return text, docs


def segments(text):
    """Yield (statement, delimiter) pairs split at '{', '}' and ';'."""
    buf, in_str = [], False
    for ch in text:
        if ch == '"':
            in_str = not in_str
        if not in_str and ch in "{};":
            yield " ".join("".join(buf).split()), ch
            buf = []
        else:
            buf.append(ch)


class Model:
    def __init__(self):
        self.elements = {}            # id -> dict
        self.rels = []                # (kind, src_ref, dst_ref, scope_id, extra)
        self.errors = []

    def add(self, eid, kind, name, parent, typ=None, short=None):
        self.elements[eid] = {"id": eid, "kind": kind, "name": name, "parent": parent,
                              "type": typ, "short": short, "doc": "", "attrs": {}}
        return eid


def child_id(parent, name, parent_kind):
    if parent is None:
        return name
    sep = "::" if parent_kind in ("Package",) else "."
    return f"{parent}{sep}{name}"


def parse_files(paths):
    m = Model()
    for path in paths:
        text, docs = strip_comments(open(path, encoding="utf-8").read())
        stack = []   # list of element ids (None for anonymous blocks)
        for stmt, delim in segments(text):
            scope = next((s for s in reversed(stack) if s is not None), None)
            scope_kind = m.elements[scope]["kind"] if scope else None
            if delim == "}":
                if stack:
                    stack.pop()
                continue
            s = stmt.strip()
            created = None
            if not s:
                if delim == "{":
                    stack.append(None)
                continue
            s = re.sub(r"^(private|public)\s+", "", s)
            md = re.match(r'^doc "__DOC(\d+)__"$', s)
            if md:
                if scope:
                    m.elements[scope]["doc"] = docs[int(md.group(1))]
                continue
            if s.startswith("import ") or s in ("entry", "then boot") or s.startswith("entry"):
                continue
            mp = re.match(r"^package (\w+)$", s)
            if mp:
                created = m.add(child_id(scope, mp.group(1), "Package"), "Package", mp.group(1), scope)
            if not created:
                for kw, kind in KEYWORDS_DEF.items():
                    md2 = re.match(rf"^{kw} (\w+)", s)
                    if md2:
                        created = m.add(child_id(scope, md2.group(1), scope_kind), kind, md2.group(1), scope)
                        break
            if not created:
                mu = re.match(r"^(exhibit state|part|port|item|occurrence|action|state) (\w+)\s*(?::\s*([\w:]+))?$", s)
                if mu:
                    kw, name, typ = mu.groups()
                    kind = {"part": "Part", "port": "Port", "item": "Item", "occurrence": "FailureMode",
                            "action": "Function", "state": "State", "exhibit state": "StateMachine"}[kw]
                    created = m.add(child_id(scope, name, scope_kind), kind, name, scope, typ)
            if not created:
                mr = re.match(r"^(requirement|verification) <'([\w-]+)'> (\w+)(?:\s*:\s*([\w:]+))?$", s)
                if mr:
                    kind = "Requirement" if mr.group(1) == "requirement" else "Verification"
                    created = m.add(child_id(scope, mr.group(3), scope_kind), kind,
                                    mr.group(3), scope, typ=mr.group(4), short=mr.group(2))
            if created:
                if scope:
                    m.rels.append(("CONTAINS", scope, created, None, {}))
                if delim == "{":
                    stack.append(created)
                continue
            # attributes
            ma = re.match(r'^(?:attribute\s+)?(?::>>\s*)?(\w+)\s*(?::\s*\w+)?\s*=\s*"?([^"]*)"?$', s)
            if ma and scope:
                m.elements[scope]["attrs"][ma.group(1)] = ma.group(2)
                continue
            if re.match(r"^attribute \w+\s*:\s*\w+$", s):
                continue
            if s == "objective" and delim == "{":
                stack.append(None)
                continue
            mv = re.match(r"^verify ([\w.:]+)$", s)
            if mv:
                m.rels.append(("VERIFIES", scope, mv.group(1), scope, {}))
                continue
            mc = re.match(r"^connect ([\w.:]+) to ([\w.:]+)$", s)
            if mc:
                m.rels.append(("CONNECT", mc.group(1), mc.group(2), scope, {}))
                continue
            ms = re.match(r"^satisfy ([\w.:]+) by ([\w.:]+)$", s)
            if ms:
                m.rels.append(("SATISFIES", ms.group(2), ms.group(1), scope, {}))
                continue
            mal = re.match(r"^allocate ([\w.:]+) to ([\w.:]+)$", s)
            if mal:
                m.rels.append(("ALLOCATED_TO", mal.group(1), mal.group(2), scope, {}))
                continue
            mdp = re.match(r"^dependency (\w+) from ([\w.:]+) to ([\w.:]+)$", s)
            if mdp:
                name = mdp.group(1)
                kind = ("DERIVES_FROM" if name.startswith("derives") else
                        "AFFECTS" if name.startswith("affects") else
                        "OBSERVES" if name.startswith("observes") else "DEPENDS_ON")
                m.rels.append((kind, mdp.group(2), mdp.group(3), scope, {"name": name}))
                continue
            mt = re.match(r"^transition (\w+) first (\w+) accept (\w+) then (\w+)$", s)
            if mt:
                m.rels.append(("TRANSITION", mt.group(2), mt.group(4), scope,
                               {"name": mt.group(1), "trigger": mt.group(3)}))
                continue
            if delim == "{":
                stack.append(None)
            m.errors.append(f"{os.path.basename(path)}: unhandled statement: {s[:80]}")
    return m


# =================================================================== resolution
def norm(x):
    return x.replace("::", ".")


def resolve(m, ref, scope):
    if ref in m.elements:
        return ref
    candidates = []
    s = scope
    while s:
        k = m.elements[s]["kind"]
        candidates.append(child_id(s, ref.split(".")[0].split("::")[0], k) + ref[len(ref.split(".")[0].split("::")[0]):])
        s = m.elements[s]["parent"]
    for c in candidates:
        for eid in m.elements:
            if norm(eid) == norm(c):
                return eid
    hits = [eid for eid in m.elements if norm(eid).endswith("." + norm(ref)) or norm(eid) == norm(ref)]
    if len(hits) == 1:
        return hits[0]
    return None


# =================================================================== graph
def build_graph(m):
    g = nx.MultiDiGraph()
    for e in m.elements.values():
        g.add_node(e["id"], label=e["kind"], name=e["name"], short=e["short"] or "",
                   type=e["type"] or "", doc=e["doc"], **{f"attr_{k}": v for k, v in e["attrs"].items()})
    port_owner = {}
    for e in m.elements.values():
        if e["kind"] == "Port":
            port_owner[e["id"]] = e["parent"]
    for kind, a, b, scope, extra in m.rels:
        if kind == "CONTAINS":
            g.add_edge(a, b, key=kind, label=kind)
            continue
        if kind == "TRANSITION":
            sa, sb = resolve(m, a, scope), resolve(m, b, scope)
            ev = resolve(m, "Definitions::" + extra["trigger"], None)
            if sa and sb:
                g.add_edge(sa, sb, key=extra["name"], label="TRANSITION", trigger=extra["trigger"])
            else:
                m.errors.append(f"unresolved transition {a} -> {b}")
            if not ev:
                m.errors.append(f"unresolved trigger {extra['trigger']}")
            continue
        ra, rb = resolve(m, a, scope), resolve(m, b, scope)
        if not ra or not rb:
            m.errors.append(f"unresolved {kind}: {a if not ra else ''} {b if not rb else ''}".strip())
            continue
        if kind == "CONNECT":
            pa, pb = m.elements[ra], m.elements[rb]
            ptype = (pa["type"] or "").split("::")[-1]
            g.add_edge(ra, rb, key="CONNECTED", label="CONNECTED", bus=ptype)
            oa, ob = port_owner.get(ra), port_owner.get(rb)
            if oa and ob:
                if ptype == "PowerPort":
                    g.add_edge(oa, ob, key=f"POWERS:{ra}", label="POWERS")
                else:
                    g.add_edge(oa, ob, key=f"LINK:{ra}:{rb}", label="LINK", bus=ptype)
            continue
        g.add_edge(ra, rb, key=f"{kind}:{extra.get('name', '')}", label=kind)
    # typed-by edges
    for e in m.elements.values():
        if e["type"]:
            t = resolve(m, e["type"], e["parent"])
            if t:
                g.add_edge(e["id"], t, key="TYPED_BY", label="TYPED_BY")
            else:
                m.errors.append(f"unresolved type {e['type']} of {e['id']}")
    return g


def nodes(g, label):
    return [n for n, d in g.nodes(data=True) if d["label"] == label]


def out_by(g, n, label):
    return [v for _, v, d in g.out_edges(n, data=True) if d["label"] == label]


def in_by(g, n, label):
    return [u for u, _, d in g.in_edges(n, data=True) if d["label"] == label]


def short(g, n):
    d = g.nodes[n]
    if d["short"]:
        return d["short"]
    return n.split("::")[-1]


# =================================================================== queries
def run_queries(g):
    res = {}
    reqs = nodes(g, "Requirement")
    mrs = [r for r in reqs if g.nodes[r]["short"].startswith("MR")]
    syss = [r for r in reqs if g.nodes[r]["short"].startswith("SYS")]

    # Q1 traceability coverage
    unsatisfied = sorted(short(g, r) for r in syss if not in_by(g, r, "SATISFIES"))
    no_parent = sorted(short(g, r) for r in syss if not out_by(g, r, "DERIVES_FROM"))
    mr_no_child = sorted(short(g, r) for r in mrs if not in_by(g, r, "DERIVES_FROM"))
    funcs = [f for f in nodes(g, "Function") if "_" in g.nodes[f]["name"]]
    unalloc = sorted(g.nodes[f]["name"] for f in funcs if not out_by(g, f, "ALLOCATED_TO"))
    res["Q1"] = {"system_requirements": len(syss), "mission_requirements": len(mrs),
                 "sys_without_satisfying_part": unsatisfied, "sys_without_mission_parent": no_parent,
                 "mission_without_system_children": mr_no_child, "functions_not_allocated": unalloc}

    # Q2 fault propagation for doctor targets
    q2 = []
    for fm in sorted(nodes(g, "FailureMode")):
        tgt = g.nodes[fm].get("attr_doctorTarget", "none")
        parts = out_by(g, fm, "AFFECTS")
        impacted = set()
        for p in parts:
            impacted |= nx.descendants(nx.DiGraph([(u, v) for u, v, d in g.edges(data=True)
                                                    if d["label"] == "POWERS"]), p) \
                if p in [u for u, v, d in g.edges(data=True) if d["label"] == "POWERS"] else set()
        impacted -= set(parts)
        all_parts = set(parts) | impacted
        fns = sorted({g.nodes[f]["name"] for p in all_parts for f in in_by(g, p, "ALLOCATED_TO")})
        rq = sorted({short(g, r) for p in all_parts for r in out_by(g, p, "SATISFIES")})
        sev, prob = int(g.nodes[fm].get("attr_severity", 0)), int(g.nodes[fm].get("attr_probability", 0))
        q2.append({"failure_mode": short(g, fm).replace("_", "-"), "doc": g.nodes[fm]["doc"],
                   "doctor_target": tgt, "criticality": sev * prob,
                   "affected_parts": [p.split("::")[-1] for p in parts],
                   "downstream_parts": sorted(p.split("::")[-1] for p in impacted),
                   "functions_at_risk": fns, "requirements_at_risk": rq})
    res["Q2"] = q2

    # Q3 detection coverage: how many different signal kinds observe each affected part
    kind_of = {"ThermalCamera": "thermal image", "VisibleCamera": "visible image",
               "PowerSensor": "electrical", "TemperatureSensor": "temperature", "Software": "ground link"}
    q3 = []
    for fm in sorted(nodes(g, "FailureMode")):
        for p in out_by(g, fm, "AFFECTS"):
            sensors = in_by(g, p, "OBSERVES")
            kinds = sorted({kind_of.get(g.nodes[s]["type"].split("::")[-1], g.nodes[s]["type"]) for s in sensors})
            q3.append({"failure_mode": short(g, fm).replace("_", "-"),
                       "doctor_target": g.nodes[fm].get("attr_doctorTarget", "none"),
                       "part": p.split("::")[-1], "observers": [s.split("::")[-1] for s in sensors],
                       "signal_kinds": kinds, "fusion_possible": len(kinds) >= 2})
    res["Q3"] = q3

    # Q4 handover readiness: Sat A service functions that Sat B can also perform
    q4 = []
    for f in sorted(funcs):
        parts = out_by(g, f, "ALLOCATED_TO")
        on_a = [p for p in parts if ".satA." in norm(p) + "."]
        on_b = [p for p in parts if ".satB." in norm(p) + "."]
        fname = g.nodes[f]["name"]
        if fname.startswith(("F1_", "F2_", "F5_")):
            q4.append({"function": fname.replace("_", "."), "doc": g.nodes[f]["doc"],
                       "sat_A": bool(on_a), "sat_B": bool(on_b)})
    res["Q4"] = q4

    # Q5 mode logic: reachability and a path to safe mode from every mode
    sg = nx.DiGraph()
    for u, v, d in g.edges(data=True):
        if d["label"] == "TRANSITION":
            sg.add_edge(u.split("::")[-1].split(".")[-1], v.split("::")[-1].split(".")[-1], trigger=d["trigger"])
    states = sorted(sg.nodes)
    reach = sorted(nx.descendants(sg, "boot") | {"boot"}) if "boot" in sg else []
    to_safe = {s: (s == "safe" or nx.has_path(sg, s, "safe")) for s in states}
    safe_out = sorted(sg.successors("safe")) if "safe" in sg else []
    res["Q5"] = {"states": states, "reachable_from_boot": reach,
                 "unreachable": sorted(set(states) - set(reach)),
                 "path_to_safe": to_safe, "exits_from_safe": safe_out,
                 "transitions": [{"from": u, "to": v, "trigger": d["trigger"]} for u, v, d in sg.edges(data=True)]}
    # Q6 verification coverage and full chain requirement -> part -> verification
    unverified = sorted(short(g, r) for r in syss if not in_by(g, r, "VERIFIES"))
    vers = nodes(g, "Verification")
    by_status = defaultdict(int)
    by_phase = defaultdict(int)
    for v in vers:
        by_status[g.nodes[v].get("attr_status", "?")] += 1
        by_phase[g.nodes[v].get("attr_phase", "?")] += 1
    chain_ok = [r for r in syss if in_by(g, r, "SATISFIES") and in_by(g, r, "VERIFIES") and out_by(g, r, "DERIVES_FROM")]
    res["Q6"] = {"verifications": len(vers), "sys_without_verification": unverified,
                 "by_status": dict(by_status), "by_phase": dict(sorted(by_phase.items())),
                 "complete_chains": len(chain_ok), "system_requirements": len(syss)}
    return res


# =================================================================== exports
def export(g, res, errors):
    os.makedirs(OUT, exist_ok=True)
    data = nx.node_link_data(g, edges="edges")
    json.dump(data, open(os.path.join(OUT, "graph.json"), "w"), indent=1, default=str)
    gg = nx.MultiDiGraph()
    for n, d in g.nodes(data=True):
        gg.add_node(n, **{k: str(v) for k, v in d.items()})
    for u, v, k, d in g.edges(keys=True, data=True):
        gg.add_edge(u, v, key=k, **{kk: str(vv) for kk, vv in d.items()})
    nx.write_graphml(gg, os.path.join(OUT, "graph.graphml"))

    def q(s):
        return s.replace("\\", "\\\\").replace("'", "\\'")
    lines = ["// Neo4j import generated by kg/sysml_to_kg.py", "MATCH (n) DETACH DELETE n;"]
    for n, d in g.nodes(data=True):
        props = {"id": n, "name": d["name"], "short": d["short"], "type": d["type"], "doc": d["doc"]}
        props.update({k: v for k, v in d.items() if k.startswith("attr_")})
        ps = ", ".join(f"{k}: '{q(str(v))}'" for k, v in props.items())
        lines.append(f"CREATE (:{d['label']} {{{ps}}});")
    lines.append("CREATE INDEX node_id IF NOT EXISTS FOR (n:Part) ON (n.id);")
    for u, v, d in g.edges(data=True):
        extra = "".join(f", {k}: '{q(str(val))}'" for k, val in d.items() if k not in ("label",))
        lines.append(f"MATCH (a {{id: '{q(u)}'}}), (b {{id: '{q(v)}'}}) "
                     f"CREATE (a)-[:{d['label']} {{src: 'model'{extra}}}]->(b);")
    open(os.path.join(OUT, "neo4j_import.cypher"), "w").write("\n".join(lines) + "\n")
    json.dump({"errors": errors, **res}, open(os.path.join(OUT, "query_results.json"), "w"), indent=1)


def write_report(g, res, errors):
    L = ["# Knowledge graph query results", "",
         "Generated by `kg/sysml_to_kg.py` from `model/*.sysml`.", ""]
    counts = defaultdict(int)
    for _, d in g.nodes(data=True):
        counts[d["label"]] += 1
    ecounts = defaultdict(int)
    for _, _, d in g.edges(data=True):
        ecounts[d["label"]] += 1
    L += ["## Graph size", "", "| Node type | Count |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in sorted(counts.items())]
    L += ["", "| Edge type | Count |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in sorted(ecounts.items())]
    L += ["", "## Model check", "",
          f"Unresolved references or unhandled statements: **{len(errors)}**", ""]
    L += [f"- {e}" for e in errors]
    q1 = res["Q1"]
    L += ["", "## Q1 Traceability coverage", "",
          "| Check | Result |", "|---|---|",
          f"| System requirements | {q1['system_requirements']} |",
          f"| System requirements with no satisfying part | {', '.join(q1['sys_without_satisfying_part']) or 'none'} |",
          f"| System requirements with no mission-requirement parent | {', '.join(q1['sys_without_mission_parent']) or 'none'} |",
          f"| Mission requirements with no system requirement | {', '.join(q1['mission_without_system_children']) or 'none'} |",
          f"| Level-2 functions not allocated to any part | {', '.join(q1['functions_not_allocated']) or 'none'} |", ""]
    L += ["## Q2 Fault propagation (what is at risk if this failure happens)", "",
          "| Failure mode | Target | C | Affected part | Downstream parts (power) | Functions at risk | Requirements at risk |",
          "|---|---|---|---|---|---|---|"]
    for r in res["Q2"]:
        L.append(f"| {r['failure_mode']} {r['doc']} | {r['doctor_target']} | {r['criticality']} | "
                 f"{', '.join(r['affected_parts'])} | {len(r['downstream_parts'])}: {', '.join(r['downstream_parts']) or '-'} | "
                 f"{len(r['functions_at_risk'])} | {len(r['requirements_at_risk'])} |")
    L += ["", "## Q3 Detection coverage (signals that can see each failure)", "",
          "| Failure mode | Target | Part | Observed by | Signal kinds | Fusion possible |", "|---|---|---|---|---|---|"]
    for r in res["Q3"]:
        L.append(f"| {r['failure_mode']} | {r['doctor_target']} | {r['part']} | {', '.join(r['observers']) or '-'} | "
                 f"{', '.join(r['signal_kinds']) or '-'} | {'yes' if r['fusion_possible'] else '**no**'} |")
    L += ["", "## Q4 Handover readiness (service functions Sat B can take over)", "",
          "| Function | Description | Sat A | Sat B |", "|---|---|---|---|"]
    a_only, b_only = {"F5.1", "F5.5"}, {"F5.4"}   # by design: done only by the failing or the receiving satellite

    def cell(ok, fn, other_only):
        return "yes" if ok else ("not needed" if fn in other_only else "**no**")
    for r in res["Q4"]:
        L.append(f"| {r['function']} | {r['doc']} | {cell(r['sat_A'], r['function'], b_only)} | "
                 f"{cell(r['sat_B'], r['function'], a_only)} |")
    q5 = res["Q5"]
    L += ["", "## Q5 Mode logic checks", "",
          "| Check | Result |", "|---|---|",
          f"| Modes | {', '.join(q5['states'])} |",
          f"| Unreachable from boot | {', '.join(q5['unreachable']) or 'none'} |",
          f"| Modes with no path to safe | {', '.join(s for s, ok in q5['path_to_safe'].items() if not ok) or 'none'} |",
          f"| Ways out of safe mode | {', '.join(q5['exits_from_safe']) or 'none'} |", ""]
    q6 = res["Q6"]
    L += ["## Q6 Verification coverage", "",
          "| Check | Result |", "|---|---|",
          f"| Verification activities | {q6['verifications']} |",
          f"| System requirements with no verification | {', '.join(q6['sys_without_verification']) or 'none'} |",
          f"| Complete chains (mission requirement -> system requirement -> part -> verification) | "
          f"{q6['complete_chains']} of {q6['system_requirements']} |",
          f"| By status | {', '.join(f'{k}: {v}' for k, v in q6['by_status'].items())} |",
          f"| By phase | {', '.join(f'{k}: {v}' for k, v in q6['by_phase'].items())} |", ""]
    open(os.path.join(OUT, "query_results.md"), "w").write("\n".join(L) + "\n")


# =================================================================== diagrams
BUS_COLOR = {"PowerPort": "#C0392B", "CanPort": "#8E44AD", "SpiPort": "#1F3A5F", "I2cPort": "#2E7D32",
             "UartPort": "#D35400", "OneWirePort": "#7F8C8D", "GpioPort": "#16A085", "RfPort": "#2980B9"}


def dot_render(src, name):
    p = os.path.join(OUT, name)
    for fmt in ("svg", "png"):
        subprocess.run(["dot", f"-T{fmt}", "-Gdpi=140" if fmt == "png" else "-Gdpi=72",
                        "-o", f"{p}.{fmt}"], input=src.encode(), check=True)


def diagrams(g):
    def label(n):
        d = g.nodes[n]
        model = d.get("attr_model", "")
        t = d["type"].split("::")[-1]
        return f"{d['name']}\\n<{t}>" + (f"\\n{model}" if model else "")

    # architecture block diagram of Sat A
    sat_parts = [n for n in nodes(g, "Part") if norm(n).startswith("SelfHealingSat.Architecture.satA.")
                 and norm(n).count(".") == 3]
    src = ["digraph A {", 'rankdir=LR; fontname="Helvetica"; node [shape=box, style="rounded,filled", '
           'fillcolor="#E8EEF5", color="#1F3A5F", fontname="Helvetica", fontsize=10]; '
           'edge [fontname="Helvetica", fontsize=8];',
           'label="Sat A architecture (generated from model/system.sysml)"; labelloc=t; fontsize=14;']
    watched = {"battery", "powerBoard", "radio", "mainConnectors"}
    for n in sat_parts:
        nm = g.nodes[n]["name"]
        fill = "#FDEBD0" if nm in watched else "#E8EEF5"
        src.append(f'"{n}" [label="{label(n)}", fillcolor="{fill}"];')
    seen = set()
    for u, v, d in g.edges(data=True):
        if u in sat_parts and v in sat_parts and d["label"] in ("POWERS", "LINK"):
            bus = "PowerPort" if d["label"] == "POWERS" else d["bus"]
            key = (u, v, bus)
            if key in seen:
                continue
            seen.add(key)
            style = "bold" if bus == "PowerPort" else "solid"
            dirx = "forward" if bus == "PowerPort" else "both"
            src.append(f'"{u}" -> "{v}" [color="{BUS_COLOR.get(bus, "black")}", style={style}, dir={dirx}, '
                       f'label="{bus.replace("Port", "")}", fontcolor="{BUS_COLOR.get(bus, "black")}"];')
    src.append('subgraph cluster_leg { label="Legend"; fontsize=10; style=dashed; '
               'leg [shape=plaintext, fillcolor=white, label="red: power (arrow = powers)\\n'
               'purple: CAN  blue: SPI  green: I2C\\norange: UART  grey: 1-Wire  teal: GPIO\\n'
               'orange boxes: watched bay (cameras look here)"]; }')
    src.append("}")
    dot_render("\n".join(src), "architecture_satA")

    # mode state machine
    src = ["digraph M {", 'rankdir=LR; node [shape=box, style="rounded,filled", fillcolor="#E8EEF5", '
           'color="#1F3A5F", fontname="Helvetica"]; edge [fontname="Helvetica", fontsize=9];',
           'label="Operating modes (generated from model/system.sysml)"; labelloc=t; fontsize=14;',
           'start [shape=circle, label="", width=0.2, style=filled, fillcolor=black];']
    for u, v, d in g.edges(data=True):
        if d["label"] == "TRANSITION":
            a, b = u.split(".")[-1], v.split(".")[-1]
            col = "#C0392B" if d["trigger"] == "CriticalFault" else "#1F3A5F"
            src.append(f'"{a}" -> "{b}" [label="{d["trigger"]}", color="{col}", fontcolor="{col}"];')
    src.append('start -> boot; safe [fillcolor="#FADBD8"]; handover [fillcolor="#FDEBD0"];')
    src.append("}")
    dot_render("\n".join(src), "modes")

    # fault view for the doctor targets: sensors -> watched parts <- failure modes
    src = ["digraph F {", 'rankdir=LR; nodesep=0.25; ranksep=1.2; node [fontname="Helvetica", fontsize=11, style=filled]; '
           'edge [fontname="Helvetica", fontsize=8];',
           'label="Doctor targets: sensors that observe each watched part, and the failure modes in it"; '
           'labelloc=t; fontsize=14; fontname="Helvetica";']
    edges, sens, parts_, fms = set(), set(), set(), []
    for fm in sorted(nodes(g, "FailureMode")):
        t = g.nodes[fm].get("attr_doctorTarget", "none")
        if t == "none":
            continue
        f = fm.split("::")[-1]
        fms.append((f, t, g.nodes[fm]["doc"]))
        for p in out_by(g, fm, "AFFECTS"):
            pn = p.split(".")[-1]
            parts_.add(pn)
            edges.add((pn, f, "affected by", "#C0392B", "solid"))
            for s_ in in_by(g, p, "OBSERVES"):
                sn = s_.split(".")[-1]
                sens.add(sn)
                edges.add((sn, pn, "", "#2E7D32", "dashed"))
    for sn in sorted(sens):
        src.append(f'"{sn}" [shape=ellipse, fillcolor="#EAF5EA"];')
    for pn in sorted(parts_):
        src.append(f'"{pn}" [shape=box, style="rounded,filled", fillcolor="#FDEBD0"];')
    for f, t, d in fms:
        src.append(f'"{f}" [shape=box, fillcolor="#FADBD8", label="{f.replace("_", "-")} ({t})\\n{d}"];')
    for a, b, lab, col, sty in sorted(edges):
        src.append(f'"{a}" -> "{b}" [label="{lab}", color="{col}", style={sty}];')
    src.append("}")
    dot_render("\n".join(src), "doctor_targets")


def main():
    paths = sorted(os.path.join(MODEL_DIR, p) for p in os.listdir(MODEL_DIR) if p.endswith(".sysml"))
    m = parse_files(paths)
    g = build_graph(m)
    res = run_queries(g)
    export(g, res, m.errors)
    write_report(g, res, m.errors)
    diagrams(g)
    print(f"elements: {len(m.elements)}  nodes: {g.number_of_nodes()}  edges: {g.number_of_edges()}  "
          f"errors: {len(m.errors)}")
    for e in m.errors:
        print("  ERROR", e)
    print(json.dumps(res["Q1"], indent=1))
    return 1 if m.errors else 0


if __name__ == "__main__":
    sys.exit(main())
