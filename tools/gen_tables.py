"""Generate LaTeX result tables for every report directly from each task's results.json.
Run from the repository root:  python gen_tables.py   (writes <task>/report/source/tables/*.tex)
"""
import json, os, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
f3 = lambda x: f"{x:.3f}"
f4 = lambda x: f"{x:.4f}"


def bold_best(vals, fmt, higher=True):
    best = max(vals) if higher else min(vals)
    return [("\\textbf{" + fmt(v) + "}") if fmt(v) == fmt(best) else fmt(v) for v in vals]


def write(task, name, body):
    d = os.path.join(ROOT, task, "report", "source", "tables")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, name), "w").write(body)


def a2():
    t = "A2_Concrete_Strength"
    r = json.load(open(os.path.join(ROOT, t, "results.json")))
    models = ["Linear Regression", "Poly + Ridge", "Random Forest", "Gradient Boosting", "MLP"]
    short = {"Linear Regression": "Linear (base)", "Poly + Ridge": "Poly+Ridge", "Random Forest": "Rand.\\ Forest",
             "Gradient Boosting": "Grad.\\ Boost", "MLP": "MLP"}
    rows = []
    keys = [f"{m} | {fs}" for fs in ["raw", "engineered"] for m in models]
    mae = bold_best([r["test"][k]["MAE"] for k in keys], lambda x: f"{x:.2f}", False)
    rmse = bold_best([r["test"][k]["RMSE"] for k in keys], lambda x: f"{x:.2f}", False)
    r2 = bold_best([r["test"][k]["R2"] for k in keys], f3, True)
    cvm = bold_best([r["test"][k]["CV_RMSE"] for k in keys], lambda x: f"{x:.2f}", False)
    for i, k in enumerate(keys):
        m, fs = k.split(" | ")
        if i == len(models):
            rows.append("\\midrule\n\\multicolumn{5}{@{}l}{\\emph{with engineered features (w/c ratio, log age)}}\\\\")
        if i == 0:
            rows.append("\\multicolumn{5}{@{}l}{\\emph{raw 8 inputs}}\\\\")
        rows.append(f"{short[m]} & {mae[i]} & {rmse[i]} & {r2[i]} & {cvm[i]}$\\pm${r['test'][k]['CV_RMSE_std']:.2f}\\\\")
    write(t, "results.tex", "\\begin{tabular}{@{}lcccc@{}}\n\\toprule\nModel & MAE & RMSE & $R^2$ & CV RMSE\\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")


def a3():
    t = "A3_Dry_Bean"
    r = json.load(open(os.path.join(ROOT, t, "results.json")))
    ms = list(r["test"])
    acc = bold_best([r["test"][m]["accuracy"] for m in ms], f4)
    mf = bold_best([r["test"][m]["macro_f1"] for m in ms], f4)
    wf = bold_best([r["test"][m]["weighted_f1"] for m in ms], f4)
    vf = bold_best([r["test"][m]["val_macro_f1"] for m in ms], f4)
    rows = [f"{m.replace('Logistic Regression', 'LogReg (multinom.)').replace('Random Forest', 'Random Forest')} & {acc[i]} & {mf[i]} & {wf[i]} & {vf[i]}\\\\" for i, m in enumerate(ms)]
    write(t, "results.tex", "\\begin{tabular}{@{}lcccc@{}}\n\\toprule\nModel & Acc & Macro-F1 & W-F1 & Val M-F1\\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")
    pc = r["per_class"]
    rows = [f"{c.capitalize()} & {pc[c]['precision']:.3f} & {pc[c]['recall']:.3f} & {pc[c]['f1']:.3f} & {int(pc[c]['support'])}\\\\" for c in r["classes"]]
    write(t, "perclass.tex", "\\begin{tabular}{@{}lcccc@{}}\n\\toprule\nClass & Prec & Rec & F1 & $n$\\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")
    cw = r["class_weight"]
    rows = []
    for k, v in cw.items():
        m, w = k.split(" | ")
        rows.append(f"{m.replace('Logistic Regression', 'LogReg').replace('Random Forest', 'RF')} & {'balanced' if w == 'balanced' else 'None'} & {v['val_macro_f1']:.4f} & {v['test_macro_f1']:.4f} & {v['test_acc']:.4f} & {v['test_recall_sira']:.3f}\\\\")
    write(t, "classweight.tex", "\\begin{tabular}{@{}llcccc@{}}\n\\toprule\nModel & weight & Val M-F1 & Test M-F1 & Test Acc & Rec.\\ Sira\\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")


def b1():
    t = "B1_Fake_Job_Postings"
    r = json.load(open(os.path.join(ROOT, t, "results.json")))
    ms = list(r["test"])
    cols = ["precision", "recall", "f1", "pr_auc", "roc_auc"]
    b = {c: bold_best([r["test"][m][c] for m in ms], f3) for c in cols}
    rows = [f"{m} & " + " & ".join(b[c][i] for c in cols) + f" & {r['val'][m]['threshold']:.2f}\\\\" for i, m in enumerate(ms)]
    write(t, "results.tex", "\\begin{tabular}{@{}lcccccc@{}}\n\\toprule\nModel & P & R & F1 & PR-AUC & ROC & thr\\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")
    a = r["ablation"]
    rows = [f"{k.capitalize()} & {v['precision']:.3f} & {v['recall']:.3f} & {v['f1']:.3f} & {v['pr_auc']:.3f} & {v['roc_auc']:.3f}\\\\" for k, v in a.items()]
    write(t, "ablation.tex", "\\begin{tabular}{@{}lccccc@{}}\n\\toprule\nFeatures & P & R & F1 & PR-AUC & ROC-AUC\\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")


def b3():
    t = "B3_Clothing_Reviews"
    r = json.load(open(os.path.join(ROOT, t, "results.json")))
    ms = list(r["test"])
    cols = ["accuracy", "macro_f1", "weighted_f1", "ordinal_mae"]
    b = {c: bold_best([r["test"][m][c] for m in ms], f3, c != "ordinal_mae") for c in cols}
    nm = lambda m: m.replace("Logistic Regression", "LogReg").replace(" | None", "").replace(" | balanced", " (bal.)")
    rows = [f"{nm(m)} & " + " & ".join(b[c][i] for c in cols) + "\\\\" for i, m in enumerate(ms)]
    write(t, "results.tex", "\\begin{tabular}{@{}lcccc@{}}\n\\toprule\nModel & Acc & Macro-F1 & W-F1 & Ord.\\ MAE\\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")
    a = r["ablation"]
    rows = [f"{k.capitalize()} & {v['accuracy']:.3f} & {v['macro_f1']:.3f} & {v['weighted_f1']:.3f} & {v['ordinal_mae']:.3f}\\\\" for k, v in a.items()]
    write(t, "ablation.tex", "\\begin{tabular}{@{}lcccc@{}}\n\\toprule\nFeatures & Acc & Macro-F1 & W-F1 & Ord.\\ MAE\\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")


def c3():
    t = "C3_Image_Captioning"
    r = json.load(open(os.path.join(ROOT, t, "results.json")))
    ks = list(r["decode"])
    cols = ["BLEU-1", "BLEU-2", "BLEU-3", "BLEU-4"]
    b = {c: bold_best([r["decode"][k][c] for k in ks], f3) for c in cols}
    rows = []
    for i, k in enumerate(ks):
        m, d = k.split(" | ")
        rows.append(f"{m.split(' ', 1)[1]} & {d} & " + " & ".join(b[c][i] for c in cols) + f" & {r['decode'][k]['distinct_words']}\\\\")
    write(t, "results.tex", "\\begin{tabular}{@{}llccccc@{}}\n\\toprule\nEncoder & Decoding & B-1 & B-2 & B-3 & B-4 & Words\\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")


def b2():
    t = "B2_Wine_Reviews"
    r = json.load(open(os.path.join(ROOT, t, "results.json")))
    rows = []
    ms = list(r["test"])
    mae = bold_best([r["test"][m]["MAE"] for m in ms], f3, False); rmse = bold_best([r["test"][m]["RMSE"] for m in ms], f3, False); r2 = [x.replace("-0.000", "0.000") for x in bold_best([r["test"][m]["R2"] for m in ms], f3)]
    for i, m in enumerate(ms):
        rows.append(f"{m} & {mae[i]} & {rmse[i]} & {r2[i]} & {r['val'][m]['val_MAE']:.3f}\\\\")
    rows.append("\\midrule")
    for k, v in r["ablation"].items():
        m, kind = k.split(" | ")
        if kind == "combined": continue
        rows.append(f"{m}, {kind} only & {v['MAE']:.3f} & {v['RMSE']:.3f} & {v['R2']:.3f} & --\\\\")
    write(t, "results.tex", "\\begin{tabular}{@{}lcccc@{}}\n\\toprule\nModel & MAE & RMSE & $R^2$ & Val MAE\\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")


def c1():
    t = "C1_English_Urdu_Translation"
    r = json.load(open(os.path.join(ROOT, t, "results.json")))
    ms = list(r["results"]); short = {"Model 1 greedy": "M1 greedy", "Model 1 beam-4": "M1 beam-4", "Model 2 MarianMT beam-4": "MarianMT"}
    f1 = lambda x: f"{x:.1f}"
    b = bold_best([r["results"][m]["BLEU"] for m in ms], f1); c = bold_best([r["results"][m]["chrF"] for m in ms], f1)
    bk = list(r["len_bucket_counts"])
    rows = [f"{short[m]} & {b[i]} & {c[i]} & {r['results'][m]['avg_len_words']:.1f} & " + " & ".join(f1(r["bleu_by_len"][m][k]) for k in bk) + "\\\\" for i, m in enumerate(ms)]
    head = "Model & BLEU & chrF & Len & " + " & ".join(f"{k.replace('-+', '+').replace('-', '--')}" for k in bk) + "\\\\"
    write(t, "results.tex", "\\begin{tabular}{@{}lccccccc@{}}\n\\toprule\n" + head + "\n\\midrule\n" + "\n".join(rows) + f"\n\\midrule\nReference & -- & -- & {r['ref_avg_len_words']:.1f} & \\multicolumn{{4}}{{c}}{{}}\\\\\n\\bottomrule\n\\end{{tabular}}\n")


def c2():
    t = "C2_News_Summarisation"
    r = json.load(open(os.path.join(ROOT, t, "results.json")))
    ms = list(r["results"]); short = {"Lead-1": "Lead-1", "Model 1 (BiLSTM+attn)": "M1 BiLSTM+attn", "Model 2 (t5-small FT)": "M2 t5-small FT"}
    f1 = lambda x: f"{x:.1f}"
    cols = ["rouge1", "rouge2", "rougeL"]
    b = {c: bold_best([r["results"][m][c] for m in ms], f1) for c in cols}
    rows = [f"{short[m]} & " + " & ".join(b[c][i] for c in cols) + f" & {r['results'][m]['avg_len_words']:.1f} & {100 * r['results'][m]['repeated_trigram_rate']:.1f}\\\\" for i, m in enumerate(ms)]
    rows.append(f"Reference & -- & -- & -- & {r['ref_avg_len_words']:.1f} & --\\\\")
    write(t, "results.tex", "\\begin{tabular}{@{}lccccc@{}}\n\\toprule\nSystem & R-1 & R-2 & R-L & Len & Rep.\\%\\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")
    bk = ["<=250", "251-400", "401-800", ">800"]
    rows = [f"{short[m]} & " + " & ".join(f1(r["rouge2_by_doc_len"][m][k]) for k in bk) + "\\\\" for m in ms]
    head = "System & " + " & ".join(f"{k.replace('<=', '$\\leq$').replace('>', '$>$').replace('-', '--')}" for k in bk) + "\\\\"
    write(t, "bylen.tex", "\\begin{tabular}{@{}lcccc@{}}\n\\toprule\n" + head + "\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")


if __name__ == "__main__":
    for fn in [a2, a3, b1, b2, b3, c1, c2, c3]:
        try:
            fn(); print("ok", fn.__name__)
        except FileNotFoundError as e:
            print("skip", fn.__name__, "(no results.json yet)")
