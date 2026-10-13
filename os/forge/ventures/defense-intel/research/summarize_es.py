"""Print a compact table from event_study_results.json (research only). Run: py -I summarize_es.py"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "event_study_results.json")))
W = ["pre[-5,-1]", "AR[0]", "AR[+1]", "CAR[0,+1]", "CAR[+2,+20]", "CAR[0,+62]", "CAR[+63,+83]", "CAR[+63,+125]"]


def row(name, res):
    print("\n==", name, "n_events", res.get("n_events"), "| by ticker:", res.get("by_ticker_n"),
          "| spearman relsize~CAR01:", res.get("spearman_relsize_vs_CAR01"))
    print("%-14s %5s %8s %8s %6s %6s %7s %8s %8s" % ("window", "n", "mean_bp", "med_bp", "%pos", "t", "t_clu", "plac_p", "plac_mu"))
    for w in W:
        x = res.get(w, {})
        if "mean_bp" not in x:
            print("%-14s %5s" % (w, x.get("n")))
            continue
        print("%-14s %5d %8.1f %8.1f %6.1f %6.2f %7.2f %8s %8s" % (
            w, x["n"], x["mean_bp"], x["median_bp"], x["pct_pos"], x["t"], x["t_date_clustered"],
            x.get("placebo_p_two_sided", ""), x.get("placebo_mean_bp", "")))
    rob = res.get("robustness")
    if rob:
        for m, d in rob.items():
            s = "  robust %-8s" % m
            for w, x in d.items():
                if "mean_bp" in x:
                    s += " | %s %.1fbp t=%.2f" % (w, x["mean_bp"], x["t"])
            print(s)


print("run", R["run"], "prices", R["price_span"])
la = R["leg_a"]
print("ext rows", la.get("ext_actions_rows"), "tickers", la.get("ext_tickers_present"))
for samp in ("A1_prototype_window", "A2_extended_2022_2026"):
    s = la[samp]
    print("\n#####", samp, "ticker_days", s.get("ticker_days"))
    for k, v in s.items():
        if isinstance(v, dict) and "n_events" in v:
            row(samp + " / " + k, v)
lb = R["leg_b"]
print("\n##### LEG B", lb.get("note"))
for k in ("b0_same_quarter", "b1_next_quarter_from_qend", "b2_63d_after_63d_lag"):
    x = lb[k]
    print(k, "quarters", x["quarters"], "mean_IC", x["mean_IC"], "t", x["t"], "%pos", x["pct_quarters_IC_pos"])
