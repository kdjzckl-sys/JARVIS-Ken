// Closed-schema validator: the same keyword subset, with the same semantics, as
// exporter/validate.py. tests/test_validators_agree.py runs both over one
// corpus. An unknown keyword throws: a validator that skips what it does not
// understand can be walked around.
//
// Erasable TypeScript only, so `node --experimental-strip-types` can run it.

type Schema = { [k: string]: unknown };

const KNOWN = new Set([
  "$schema", "$id", "title", "description", "$defs",
  "type", "enum", "const", "properties", "required", "additionalProperties",
  "items", "minItems", "maxItems", "minimum", "maximum", "pattern", "oneOf", "$ref",
]);

export class SchemaError extends Error {}

function isObj(v: unknown): v is Record<string, unknown> {
  return typeof v === "object" && v !== null && !Array.isArray(v);
}

function typeOk(t: string, v: unknown): boolean {
  switch (t) {
    case "object": return isObj(v);
    case "array": return Array.isArray(v);
    case "string": return typeof v === "string";
    case "boolean": return typeof v === "boolean";
    case "null": return v === null;
    case "integer": return typeof v === "number" && Number.isInteger(v);
    case "number": return typeof v === "number" && Number.isFinite(v);
    default: throw new SchemaError(`unknown type ${t}`);
  }
}

function same(a: unknown, b: unknown): boolean {
  const prim = (x: unknown) => x === null || ["number", "string", "boolean"].includes(typeof x);
  return prim(a) && prim(b) && typeof a === typeof b && a === b;
}

export class Validator {
  private root: Schema;
  private rx = new Map<string, RegExp>();

  constructor(schema: Schema) {
    this.root = schema;
  }

  private resolve(ref: string): Schema {
    if (!ref.startsWith("#/$defs/")) throw new SchemaError(`unsupported $ref ${ref}`);
    const defs = this.root["$defs"] as Record<string, Schema> | undefined;
    const name = ref.slice("#/$defs/".length);
    if (!defs || !Object.prototype.hasOwnProperty.call(defs, name)) throw new SchemaError(`unresolved $ref ${ref}`);
    return defs[name];
  }

  errors(value: unknown): string[] {
    const out: string[] = [];
    this.check(this.root, value, "$", out);
    return out;
  }

  private check(s: Schema, v: unknown, path: string, out: string[]): void {
    for (const k of Object.keys(s)) if (!KNOWN.has(k)) throw new SchemaError(`${path}: unsupported keyword ${k}`);
    if (typeof s["$ref"] === "string") {
      this.check(this.resolve(s["$ref"]), v, path, out);
      return;
    }
    if (Array.isArray(s["oneOf"])) {
      let passing = 0;
      for (const branch of s["oneOf"] as Schema[]) {
        const sub: string[] = [];
        this.check(branch, v, path, sub);
        if (sub.length === 0) passing += 1;
      }
      if (passing !== 1) out.push(`${path}: matches ${passing} oneOf branches, need exactly 1`);
      return;
    }
    if ("const" in s && !same(s["const"], v)) {
      out.push(`${path}: not the constant`);
      return;
    }
    if (Array.isArray(s["enum"])) {
      if (!(s["enum"] as unknown[]).some((e) => same(e, v))) out.push(`${path}: not in enum`);
      return;
    }
    if (typeof s["type"] === "string" && !typeOk(s["type"], v)) {
      out.push(`${path}: expected ${s["type"]}`);
      return;
    }
    if (typeof v === "string" && typeof s["pattern"] === "string") {
      let rx = this.rx.get(s["pattern"]);
      if (!rx) {
        rx = new RegExp(s["pattern"], "u");
        this.rx.set(s["pattern"], rx);
      }
      if (!rx.test(v)) out.push(`${path}: does not match pattern`);
    }
    if (typeof v === "number" && Number.isFinite(v)) {
      if (typeof s["minimum"] === "number" && v < s["minimum"]) out.push(`${path}: below minimum`);
      if (typeof s["maximum"] === "number" && v > s["maximum"]) out.push(`${path}: above maximum`);
    }
    if (isObj(v)) {
      if (s["additionalProperties"] !== false) {
        throw new SchemaError(`${path}: every object must set additionalProperties: false`);
      }
      const props = (s["properties"] ?? {}) as Record<string, Schema>;
      for (const k of (s["required"] ?? []) as string[]) if (!(k in v)) out.push(`${path}: missing ${k}`);
      for (const [k, sub] of Object.entries(v)) {
        if (!Object.prototype.hasOwnProperty.call(props, k)) {
          out.push(`${path}: unexpected key`);
          continue;
        }
        this.check(props[k], sub, `${path}.${k}`, out);
      }
    }
    if (Array.isArray(v)) {
      if (typeof s["minItems"] === "number" && v.length < s["minItems"]) out.push(`${path}: too few items`);
      if (typeof s["maxItems"] === "number" && v.length > s["maxItems"]) out.push(`${path}: too many items`);
      if (isObj(s["items"])) v.forEach((item, i) => this.check(s["items"] as Schema, item, `${path}[${i}]`, out));
    }
  }
}
