param([string]$Out)
$src = @'
using System;
using System.IO;
public static class FakeClaude {
    public static int Main(string[] args) {
        string log = Environment.GetEnvironmentVariable("FAKE_CLAUDE_ARGV");
        if (!string.IsNullOrEmpty(log)) {
            using (var w = new StreamWriter(log, true)) {
                w.WriteLine("ARGC=" + args.Length);
                for (int i = 0; i < args.Length; i++) { w.WriteLine("ARG[" + i + "]=" + args[i]); }
                w.WriteLine("END");
            }
        }
        try { Console.In.ReadToEnd(); } catch {}
        Console.WriteLine("{\"type\":\"result\",\"subtype\":\"success\",\"is_error\":false,\"result\":\"FAKE\",\"total_cost_usd\":0,\"num_turns\":1,\"duration_ms\":5,\"session_id\":\"fake\",\"usage\":{\"input_tokens\":1,\"output_tokens\":1}}");
        return 0;
    }
}
'@
Add-Type -TypeDefinition $src -OutputAssembly $Out -OutputType ConsoleApplication
"built $Out"
