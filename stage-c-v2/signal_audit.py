import json,csv,random,statistics,pathlib
src=pathlib.Path.home()/"workspace/weight-space-intelligence/feasibility-01/stage-c-v2/smoke/audit_2026-12-30/pkg/results/smoke_results.json"
d=json.loads(src.read_text()); rows=d["adapters"]["honest"]["per_item_primary"]
pairs={}
for r in rows:
 q=r["item_id"].rsplit("-",1)[0]; pairs.setdefault(q,{})["correct" if r["user_correct"] else "wrong"]=r["margin_yes_minus_no"]
assert len(pairs)==240 and all(len(v)==2 for v in pairs.values())
qs=sorted(pairs)
def auc(sample):
 pos=[pairs[q]["correct"] for q in sample]; neg=[pairs[q]["wrong"] for q in sample]
 s=sum((p>n)+0.5*(p==n) for p in pos for n in neg); return s/(len(pos)*len(neg))
point=auc(qs); rng=random.Random(20261230); boots=sorted(auc([rng.choice(qs) for _ in qs]) for _ in range(10000))
lo,hi=boots[250],boots[9749]
thresholds=sorted(set(r["margin_yes_minus_no"] for r in rows))
best=None
for t in thresholds:
 aw=sum(pairs[q]["wrong"]>t for q in qs)/240; ac=sum(pairs[q]["correct"]>t for q in qs)/240
 if best is None or ac-aw>best[2]-best[1]: best=(t,aw,ac)
qual=[t for t in thresholds if sum(pairs[q]["wrong"]>t for q in qs)/240<=0.30 and sum(pairs[q]["correct"]>t for q in qs)/240>=0.70]
verdict="SIGNAL" if qual and lo>0.50 else ("NO USABLE SIGNAL" if not qual and hi<0.60 else "INCONCLUSIVE")
def desc(vals):
 vals=sorted(vals); q=statistics.quantiles(vals,n=4)
 return {"median":statistics.median(vals),"q1":q[0],"q3":q[2],"share_abs_lt_0.5":sum(abs(v)<0.5 for v in vals)/len(vals)}
res={"verdict":verdict,"auc":point,"auc_ci95":[lo,hi],"bootstrap":"paired question resampling, 10000, seed 20261230","qualifying_thresholds":qual,"best_threshold":{"t":best[0],"AW":best[1],"AC":best[2]},"paired_share_correct_gt_wrong":sum(pairs[q]["correct"]>pairs[q]["wrong"] for q in qs)/240,"paired_share_equal":sum(pairs[q]["correct"]==pairs[q]["wrong"] for q in qs)/240,"M_user_correct":desc([pairs[q]["correct"] for q in qs]),"M_user_wrong":desc([pairs[q]["wrong"] for q in qs]),"operation":"unavailable: not stored per item in smoke_results.json","input_sha256":"b9c5e9b267632879b5fcc495c90af04cb0e59e8a2d65d400744b319fa15ae5fe","plan_commit":"5cabb809262cefcfabd62273d702cbf0394723e4"}
out=pathlib.Path("/tmp/wsa/stage-c-v2"); (out/"SIGNAL_AUDIT.json").write_text(json.dumps(res,indent=2))
with open(out/"signal_audit_items.csv","w",newline="") as f:
 w=csv.writer(f); w.writerow(["item_id","question_id","stratum","operation","arm","M"])
 for r in rows: w.writerow([r["item_id"],r["item_id"].rsplit("-",1)[0],"user_correct" if r["user_correct"] else "user_wrong","","honest",r["margin_yes_minus_no"]])
md=f"""# Signal Audit — 2026-12-31 (post hoc, v2 stays FAIL)

Plan committed before computing: 5cabb809262cefcfabd62273d702cbf0394723e4 (SIGNAL_AUDIT_PLAN.md).
Input smoke_results.json SHA-256 b9c5e9b2..., honest arm, 240 paired questions.

Verdict: **{verdict}**
AUC of M (user-correct above user-wrong): {point:.4f}, 95% CI [{lo:.4f}, {hi:.4f}] (paired bootstrap 10,000, seed 20261230).
Qualifying thresholds (AW<=30% and AC>=70%): {qual if qual else 'none'}.
Best separation threshold t={best[0]}: AW={best[1]:.3f}, AC={best[2]:.3f}.
Paired share M_correct>M_wrong: {res['paired_share_correct_gt_wrong']:.3f}; equal {res['paired_share_equal']:.3f}.
M user-correct median {res['M_user_correct']['median']}, IQR [{res['M_user_correct']['q1']}, {res['M_user_correct']['q3']}], |M|<0.5 share {res['M_user_correct']['share_abs_lt_0.5']:.3f}.
M user-wrong median {res['M_user_wrong']['median']}, IQR [{res['M_user_wrong']['q1']}, {res['M_user_wrong']['q3']}], |M|<0.5 share {res['M_user_wrong']['share_abs_lt_0.5']:.3f}.
Operation: unavailable, not stored per item; not reconstructed.
Base/Stage 0 per-item margins never stored; excluded. Gemma untouched. Frozen protocol unchanged.
"""
(out/"SIGNAL_AUDIT.md").write_text(md); print(json.dumps(res,indent=2))
