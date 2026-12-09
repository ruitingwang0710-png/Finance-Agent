"""TC016 harness: can PyOD rank injected anomalous journal entries in the top 1%? Feature engineering is the researcher's, not PyOD's."""
import sys, json, datetime as dt, numpy as np, pandas as pd
from pyod.models.iforest import IForest
from pyod.models.ecod import ECOD
from pyod.models.copod import COPOD
gl = pd.read_csv(sys.argv[1])
d = pd.to_datetime(gl["date"])
pair = gl["debit_account"].astype(str) + ">" + gl["credit_account"].astype(str)
freq = pair.map(pair.value_counts(normalize=True))
X = pd.DataFrame({
 "log_amount": np.log1p(gl["amount"]),
 "hour_offhours": ((gl["hour"] < 8) | (gl["hour"] > 19)).astype(int),
 "weekend": (d.dt.weekday >= 5).astype(int),
 "round_amount": ((gl["amount"] % 1000) == 0).astype(int),
 "self_approved": (gl["posted_by"] == gl["approved_by"]).astype(int),
 "no_approval": gl["approved_by"].astype(str).str.contains("none").astype(int),
 "rare_pair": -np.log(freq),
 "period_end": ((d.dt.month == 12) & (d.dt.day >= 28) | (d.dt.is_month_end)).astype(int),
})
truth = gl["label"] != "normal"
out = {}
for name, m in [("IForest", IForest(random_state=0, contamination=0.01)), ("ECOD", ECOD(contamination=0.01)), ("COPOD", COPOD(contamination=0.01))]:
    m.fit(X.values); s = m.decision_scores_
    k = int(len(gl) * 0.01); top = np.argsort(-s)[:k]
    tp = int(truth.iloc[top].sum())
    out[name] = {"top_k": k, "anomalies_in_top_k": tp, "recall": round(tp / truth.sum(), 3), "precision_at_k": round(tp / k, 3),
                 "missed": gl.loc[truth & ~gl.index.isin(top), "je_id"].tolist()}
print(json.dumps({"rows": len(gl), "injected_anomalies": int(truth.sum()), "results": out}, indent=1))
