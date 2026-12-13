// Checks model/*.sysml with the official SysML v2 pilot implementation (OMG Systems Modeling).
//
// Needs the pilot jar and the standard library from the "jupyter-sysml-kernel" package
// (conda-forge), for example version 0.64.0:
//   share/jupyter/kernels/sysml/jupyter-sysml-kernel-0.64.0-all.jar
//   share/jupyter/kernels/sysml/sysml.library
//
// Run (Java 17 or newer):
//   java -cp <path>/jupyter-sysml-kernel-0.64.0-all.jar kg/CheckSysml.java <path>/sysml.library \
//        model/requirements.sysml model/system.sysml model/verification.sysml
//
// Prints syntax errors, semantic errors and warnings for each file, and exits with 1 if any error is found.
import org.omg.sysml.interactive.SysMLInteractive;
import org.omg.sysml.interactive.SysMLInteractiveResult;

import java.nio.file.Files;
import java.nio.file.Path;

public class CheckSysml {
    public static void main(String[] args) throws Exception {
        if (args.length < 2) {
            System.err.println("usage: CheckSysml <sysml.library path> <file.sysml>...");
            System.exit(2);
        }
        SysMLInteractive sysml = SysMLInteractive.getInstance();
        sysml.loadLibrary(args[0]);
        int errors = 0;
        for (int i = 1; i < args.length; i++) {
            String text = Files.readString(Path.of(args[i]));
            SysMLInteractiveResult r = sysml.process(text);
            int syn = r.getSyntaxErrors().size();
            int sem = r.getSemanticErrors().size();
            int warn = r.getWarnings().size();
            System.out.printf("%s: %d syntax errors, %d semantic errors, %d warnings%n", args[i], syn, sem, warn);
            if (r.getException() != null) {
                System.out.println(r.formatException());
                errors++;
            }
            if (syn + sem + warn > 0) {
                System.out.println(r.formatIssues());
            }
            errors += syn + sem;
        }
        System.exit(errors > 0 ? 1 : 0);
    }
}
