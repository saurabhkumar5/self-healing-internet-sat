# Knowledge Graph from the System Model

**Document:** PB-04 Knowledge Graph · **Phase:** B · **Version:** 0.2 · **Date:** 14 December 2026
**Code:** `kg/sysml_to_kg.py` · **Results:** `results/kg/`

## 1. Why a knowledge graph

The system model holds many relations: which part satisfies which requirement, which part powers which other part, which sensor sees which part, which failure happens where. A knowledge graph puts all of them in one connected structure, so questions that cross several relations can be answered with one query, for example: *if the battery degrades, which functions and requirements are at risk, and which sensors can see it?*

## 2. Pipeline

```
docs/phaseA/requirements.md
        |  kg/req_to_sysml.py
        v
model/requirements.sysml + system.sysml + verification.sysml   (SysML v2 textual notation)
        |  kg/sysml_to_kg.py: parse -> resolve every reference -> build graph
        v
knowledge graph (NetworkX)
        |-- results/kg/graph.json, graph.graphml   (open in any graph tool)
        |-- results/kg/neo4j_import.cypher         (load into a Neo4j database)
        |-- results/kg/query_results.md / .json    (queries Q1 to Q5)
        +-- results/kg/*.png, *.svg                (diagrams generated from the model)
```

This follows the same steps as a SysML-to-knowledge-graph mapping (model, model access, mapper, graph database, queries). Here the model is read directly from the textual files; a later version can read it through the SysML v2 API instead.

## 3. Graph schema

| Node type | Count | Example |
|---|---|---|
| Requirement | 63 | SYS-031 |
| Part | 43 | satA.battery |
| Port | 81 | satA.obc.spiRadio |
| Function | 48 (9 top level, 39 level 2) | F5.2 Transfer undelivered messages |
| State | 6 | handover |
| FailureMode | 14 | FM-01 |
| Verification | 51 | VT-031 |
| Definitions, packages, state machine | 53 | PowerPort, Microcontroller, SystemRequirement |

| Edge type | Meaning |
|---|---|
| SATISFIES | part -> requirement |
| DERIVES_FROM | system requirement -> mission requirement |
| ALLOCATED_TO | function -> part |
| POWERS | part -> part (from power connections) |
| LINK | part <-> part data or RF link, with bus type |
| CONNECTED | port -> port |
| OBSERVES | sensor -> part |
| AFFECTS | failure mode -> part |
| VERIFIES | verification -> requirement |
| TRANSITION | mode -> mode, with trigger |
| CONTAINS, TYPED_BY | structure of the model |

## 4. Queries

| ID | Question |
|---|---|
| Q1 | Is every system requirement satisfied by a part and derived from a mission requirement? Does every mission requirement have system requirements? Is every function allocated? |
| Q2 | If a failure mode happens, which parts lose power downstream, and which functions and requirements are at risk? |
| Q3 | Which sensors observe the part where each failure happens, and how many different kinds of signal are there (is fusion possible)? |
| Q4 | Can Sat B perform every service function after a handover? |
| Q5 | Is every mode reachable, and can every mode reach safe mode? |
| Q6 | Does every system requirement have a verification, and is the full chain mission requirement -> system requirement -> part -> verification complete? |

## 5. What the graph found (first run, before the SRR)

| Query | Finding | Fix |
|---|---|---|
| Q1 | SYS-018 and SYS-042 had no mission-requirement parent (they pointed only to Phase 0 statements). | MR-04 added as parent (requirements v0.2). |
| Q1 | MR-10 (cost limit) had no system requirement. | New SYS-092: cost of every part tracked in the bill of materials. |
| Q4 | Sat B could not accept telecommands, adapt the data rate, or keep messages across a reset, so a takeover would be fragile. | New SYS-037 and allocation of F1.4, F1.5 and F2.3 to Sat B. |

The first-run results are kept in `results/kg/query_results_run1.md`.

## 6. Results after the fixes

| Query | Result |
|---|---|
| Q1 | All 51 system requirements satisfied by a part and derived from a mission requirement; all 12 mission requirements covered; all 39 level-2 functions allocated. |
| Q2 | Battery (FM-01, FM-02) and power board (FM-03) failures put almost the whole satellite at risk through the power path (14 to 15 parts). A high-resistance main connection (FM-06) affects 13 parts. A radio amplifier failure (FM-05) affects the radio functions only. This confirms that the doctor targets are the right ones. |
| Q3 | Every doctor target (T1 to T4) is observed by at least three kinds of signal (thermal image, visible image, electrical, and for T1 to T3 also temperature), so fusion is possible for all of them. Non-target failures (latch-up, bit flips, CAN errors) have one or no observer, which is expected: they are handled by FDIR, not by prediction. |
| Q4 | Sat B can perform all M1 service functions and the receiving side of the handover. |
| Q5 | All modes reachable; all modes can reach safe mode; safe mode can return to nominal. |
| Q6 | All 51 system requirements have a verification; all 51 chains complete; 3 passed (analyses), 48 open. |

Full tables: `results/kg/query_results.md`.

![Doctor targets in the knowledge graph](../../results/kg/doctor_targets.png)

## 7. How to use it

```
pip install -r requirements.txt
python kg/req_to_sysml.py      # requirements.md -> model/requirements.sysml
python kg/verification.py      # verification matrix + model/verification.sysml
python kg/sysml_to_kg.py       # model -> graph, queries, diagrams
```

To explore the graph in Neo4j: start a Neo4j database and run `results/kg/neo4j_import.cypher` in the Neo4j browser. Example query (what is at risk if the battery fails):

```
MATCH (b:Part {name: 'battery'})-[:POWERS*1..5]->(p:Part)<-[:ALLOCATED_TO]-(f:Function)
RETURN DISTINCT f.name, f.doc
```

## 8. Limits and next steps

| Limit | Next step |
|---|---|
| Fault propagation follows power paths only. | Add data and RF dependencies (for example antenna failure -> radio functions). |
| The mapper covers the subset of SysML v2 used in this model. | The model now passes the official SysML v2 pilot check; next, read it through the SysML v2 API. |
| Verification status is set by hand in the generator. | Read test results from the test reports in Phases C and D. |
