# Verify every number in a report

Input: the report file I name.

1. List every number in it: counts, dollars, minutes, percentages and dates used in arithmetic.
2. For each one, find where it comes from: the file, the column, the rows or filter. Then recompute it with a script you write and run.
3. Output a table: number as written | recomputed | source | MATCH / MISMATCH / NO SOURCE.
4. For any MISMATCH or NO SOURCE, propose the corrected line. Don't edit the report until I say "apply".

A number with no source is wrong until proven otherwise, even if it looks plausible.
