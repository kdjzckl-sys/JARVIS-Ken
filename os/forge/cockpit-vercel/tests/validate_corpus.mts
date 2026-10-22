// Runs web/lib/validate.ts over a corpus file and prints one verdict per case.
//   node --experimental-strip-types tests/validate_corpus.mts <corpus.json>
// corpus: [{ "schema": "snapshot"|"heartbeat", "value": ... }, ...]
// stdout: JSON array of booleans (true = valid).

import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { Validator } from "../web/lib/validate.ts";

const here = dirname(fileURLToPath(import.meta.url));
const load = (n: string) => JSON.parse(readFileSync(join(here, "..", "web", "lib", "schema", n), "utf8"));
const v = { snapshot: new Validator(load("snapshot.schema.json")), heartbeat: new Validator(load("heartbeat.schema.json")) };

const corpus = JSON.parse(readFileSync(process.argv[2], "utf8")) as { schema: "snapshot" | "heartbeat"; value: unknown }[];
process.stdout.write(JSON.stringify(corpus.map((c) => v[c.schema].errors(c.value).length === 0)));
