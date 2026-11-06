import json
T = chr(9)
rows = [("2026-02-27","North","Widget",10,25.00),("2026-02-28","South","Gadget",4,60.00),("2026-03-02","North","Widget",12,25.00),("2026-03-03","East","Gadget",6,60.00),("2026-03-05","North","Cable",40,4.5),("2026-03-06","West","Widget",8,25.00),("2026-03-09","North","Gadget",5,60.00),("2026-03-10","South","Cable",30,4.5),("2026-03-12","North","Widget",20,25.00),("2026-03-13","East","Widget",9,25.00),("2026-03-16","North","Cable",25,4.5),("2026-03-17","North ","Gadget",3,60.00),("2026-03-18","West","Gadget",7,60.00),("2026-03-19","North","Widget",15,25.00),("2026-03-23","South","Widget",11,25.00),("2026-03-24","North","Cable",50,4.5),("2026-03-25","East","Cable",35,4.5),("2026-03-26","North","Gadget",6,60.00),("2026-03-27","West","Cable",20,4.5),("2026-03-30","North","Widget",8,25.00),("2026-03-31","North","Cable",60,4.5),("2026-04-01","North","Widget",14,25.00),("2026-04-02","South","Gadget",5,60.00),("2026-04-03","North","Gadget",4,60.00)]
assert len(rows) == 24
lines = [T.join(["Date","Region","Product","Units","Unit Price","Revenue"])]
tot = 0; n = 0; plain = 0; pn = 0
out = []
for i, (d, r, p, u, pr) in enumerate(rows, start=2):
    rev = u * pr
    lines.append(T.join([d, r, p, str(u), "%.2f" % pr, "%.2f" % rev]))
    if d.startswith("2026-03") and r.strip() == "North":
        tot += rev; n += 1
    if d.startswith("2026-03") and r == "North" and i != 15:
        plain += rev; pn += 1
    out.append((i, d, r, p, u, pr, rev))
table = "\n".join(lines)
print("key", tot, n, "plain", plain, pn, "var key", tot - 3200, (tot - 3200) / 3200 * 100, "var plain", plain - 3200, (plain - 3200) / 3200 * 100, "gap", tot - plain)
p1 = ("I have a sales sheet in Excel. The data is in A1:F25, with headers in row 1. Columns: A Date, B Region, C Product, D Units, E Unit Price, F Revenue.\n\n"
      + table + "\n\nWrite one Excel formula that returns the total Revenue for Region North in March 2026. Explain what each part does.")
open("p1.txt", "w", newline="\n").write(p1)
open("p2.txt", "w", newline="\n").write("The budget for North in March 2026 is 3200. My North March total is in H1 and the budget is in H2. Give me formulas for the variance in dollars and the variance as a percent of budget.")
open("p3.txt", "w", newline="\n").write("Your formula returns 2447.50. I counted 11 North rows in March by hand totaling 3002.50, and COUNTIFS with the same criteria returns 9. Find which rows the formula skips and why, then give me a formula that includes them.")
json.dump(out, open("rows.json", "w"))
# running totals for hand tally
run = 0
seq = []
for (i, d, r, p, u, pr, rev) in out:
    if d.startswith("2026-03") and r.strip() == "North":
        run += rev; seq.append((i, rev, run))
print(seq)
