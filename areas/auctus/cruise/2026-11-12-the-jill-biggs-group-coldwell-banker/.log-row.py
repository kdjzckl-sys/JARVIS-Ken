import pathlib
log = pathlib.Path("areas/auctus/lambo/log.csv")
row = "2026-11-12,The Jill Biggs Group (Coldwell Banker),drafted,,cruise,,cruise,areas/auctus/cruise/2026-11-12-the-jill-biggs-group-coldwell-banker/brief.md"
with open(log, "a", encoding="utf-8", newline="") as f:
    f.write(row + "\n")
print("Row appended")
lines = log.read_text(encoding="utf-8-sig").splitlines()
print("Last 2 rows:")
for l in lines[-2:]:
    print(l)
