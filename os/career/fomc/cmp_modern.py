"""Head-to-head on the window where REAL futures data exists (2023-03-30 onward).

Not part of the shipped engine -- a one-shot comparison harness. Trains on the
full prior history either way; only the scored window is narrowed, which is the
only test that asks "does real futures data beat the proxy where it exists".
"""
import json
import backtest as B
r = B.run(start="2023-03-30", verbose=False)
r.pop("preds", None)
print(json.dumps(r))
