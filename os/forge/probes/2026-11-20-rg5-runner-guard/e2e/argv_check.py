import json, sys
lines = open(sys.argv[1], encoding="utf-8", errors="replace").read().splitlines()
args = [l.split("]=", 1)[1] for l in lines if l.startswith("ARG[")]
print("argc", len(args))
print("flags", [a for a in args if a.startswith("--")])
i = args.index("--settings")
s = json.loads(args[i + 1])
cmd = s["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
print("matcher", s["hooks"]["PreToolUse"][0]["matcher"])
print("command", cmd)
print("deny", s["permissions"]["deny"])
dis = args[args.index("--disallowedTools") + 1].split(",")
print("deny == --disallowedTools:", s["permissions"]["deny"] == dis)
print("skip-permissions present:", "--dangerously-skip-permissions" in args)
