// The false-green trap: a stale *.tsbuildinfo can make `tsc --noEmit` exit 0 on code that does not
// typecheck. tsconfig sets incremental: false, and this deletes any leftover before each typecheck.
import fs from "node:fs";

const gone = fs.readdirSync(".").filter((f) => f.endsWith(".tsbuildinfo"));
for (const f of gone) fs.rmSync(f);
console.log(gone.length ? `removed ${gone.join(", ")}` : "no .tsbuildinfo present");
