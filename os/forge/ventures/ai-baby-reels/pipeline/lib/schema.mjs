// Minimal JSON-Schema (draft-07 subset) validator. Zero dependencies.
// Covers every keyword used by contracts/reel-spec.schema.json:
// type, enum, const, required, properties, additionalProperties, propertyNames, items,
// minItems, maxItems, uniqueItems, contains, minLength, maxLength, pattern, minimum,
// maximum, minProperties, not, anyOf, allOf, if/then, $ref (#/definitions/..), format(date-time).
// Returns a list of "path: message" strings; empty = valid.

const isObj = (v) => v !== null && typeof v === "object" && !Array.isArray(v);

function typeOk(t, v) {
  switch (t) {
    case "string": return typeof v === "string";
    case "number": return typeof v === "number" && Number.isFinite(v);
    case "integer": return Number.isInteger(v);
    case "boolean": return typeof v === "boolean";
    case "null": return v === null;
    case "array": return Array.isArray(v);
    case "object": return isObj(v);
    default: return true;
  }
}

const deepEq = (a, b) => JSON.stringify(a) === JSON.stringify(b);

export function validate(schema, data) {
  const root = schema;
  const errors = [];

  function resolve(ref) {
    if (!ref.startsWith("#/")) throw new Error(`unsupported $ref ${ref}`);
    return ref.slice(2).split("/").reduce((o, k) => o?.[k], root);
  }

  // returns true if valid (pushes to errs when given)
  function check(s, v, p, errs) {
    if (s === true || s === undefined) return true;
    if (s.$ref) return check(resolve(s.$ref), v, p, errs);
    let ok = true;
    const fail = (m) => { ok = false; errs.push(`${p || "/"}: ${m}`); };

    if (s.type) {
      const ts = Array.isArray(s.type) ? s.type : [s.type];
      if (!ts.some((t) => typeOk(t, v))) { fail(`expected ${ts.join("|")}`); return false; }
    }
    if ("const" in s && !deepEq(s.const, v)) fail(`must equal ${JSON.stringify(s.const)}`);
    if (s.enum && !s.enum.some((e) => deepEq(e, v))) fail(`must be one of ${JSON.stringify(s.enum)}`);

    if (typeof v === "string") {
      if (s.minLength != null && v.length < s.minLength) fail(`shorter than ${s.minLength}`);
      if (s.maxLength != null && v.length > s.maxLength) fail(`longer than ${s.maxLength}`);
      if (s.pattern && !new RegExp(s.pattern).test(v)) fail(`does not match ${s.pattern}`);
      if (s.format === "date-time" && !/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})$/.test(v)) fail("not an RFC3339 date-time");
    }
    if (typeof v === "number") {
      if (s.minimum != null && v < s.minimum) fail(`< ${s.minimum}`);
      if (s.maximum != null && v > s.maximum) fail(`> ${s.maximum}`);
    }
    if (Array.isArray(v)) {
      if (s.minItems != null && v.length < s.minItems) fail(`fewer than ${s.minItems} items`);
      if (s.maxItems != null && v.length > s.maxItems) fail(`more than ${s.maxItems} items`);
      if (s.uniqueItems && new Set(v.map((x) => JSON.stringify(x))).size !== v.length) fail("items not unique");
      if (s.items) v.forEach((x, i) => check(s.items, x, `${p}/${i}`, errs) || (ok = false));
      if (s.contains && !v.some((x) => check(s.contains, x, p, []))) fail("no item matches `contains`");
    }
    if (isObj(v)) {
      if (s.minProperties != null && Object.keys(v).length < s.minProperties) fail(`fewer than ${s.minProperties} properties`);
      for (const r of s.required || []) if (!(r in v)) fail(`missing required "${r}"`);
      if (s.propertyNames) for (const k of Object.keys(v)) if (!check(s.propertyNames, k, `${p}/${k}`, [])) fail(`invalid property name "${k}"`);
      for (const [k, val] of Object.entries(v)) {
        if (s.properties && k in s.properties) check(s.properties[k], val, `${p}/${k}`, errs) || (ok = false);
        else if (s.additionalProperties === false) fail(`unexpected property "${k}"`);
        else if (isObj(s.additionalProperties)) check(s.additionalProperties, val, `${p}/${k}`, errs) || (ok = false);
      }
    }
    if (s.not && check(s.not, v, p, [])) fail("matches a forbidden `not` schema");
    if (s.anyOf && !s.anyOf.some((x) => check(x, v, p, []))) fail("matches none of anyOf");
    for (const sub of s.allOf || []) check(sub, v, p, errs) || (ok = false);
    if (s.if) {
      if (check(s.if, v, p, [])) { if (s.then) check(s.then, v, p, errs) || (ok = false); }
      else if (s.else) check(s.else, v, p, errs) || (ok = false);
    }
    return ok;
  }

  check(schema, data, "", errors);
  return errors;
}
