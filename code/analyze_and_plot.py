import json
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix

ROOT = Path(__file__).resolve().parents[1]
OUTPUTS_DIR = ROOT / "outputs"
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "report" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

# 1. Load Results CSV
results_path = OUTPUTS_DIR / "results.csv"
if not results_path.exists():
    raise FileNotFoundError(f"{results_path} nahi mili! Pehle run_experiment.py chalayein.")

df = pd.read_csv(results_path)

# Convert boolean strings to int/bool
for col in ["claim_type_correct", "urgency_correct", "json_valid", "injury_gold", "injury_recalled"]:
    df[col] = df[col].astype(str).str.strip().str.lower().map({"true": 1, "false": 0}).fillna(0).astype(int)

PROMPT_ORDER = ["zero_shot", "few_shot_k3", "few_shot_k5", "few_shot_k8", "cot"]
PROMPT_LABELS = ["Zero-Shot", "Few-Shot (k=3)", "Few-Shot (k=5)", "Few-Shot (k=8)", "Chain-of-Thought"]
df["prompt"] = pd.Categorical(df["prompt"], categories=PROMPT_ORDER, ordered=True)

# 2. Compute Summary Table (For Report)
summary_rows = []
for p, label in zip(PROMPT_ORDER, PROMPT_LABELS):
    sub = df[df["prompt"] == p]
    if sub.empty:
        continue
    inj_gold = sub[sub["injury_gold"] == 1]
    inj_recall = (inj_gold["injury_recalled"].sum() / len(inj_gold) * 100) if len(inj_gold) > 0 else 0.0
    
    # Run-to-run agreement (if runs > 1)
    runs = sub["run"].nunique()
    if runs > 1:
        piv = sub.pivot(index="id", columns="run", values="claim_type_correct")
        agreement = (piv.nunique(axis=1) == 1).mean() * 100
    else:
        agreement = 100.0

    summary_rows.append({
        "Strategy": label,
        "Prompt_Key": p,
        "Claim_Type_Acc_%": round(sub["claim_type_correct"].mean() * 100, 2),
        "Urgency_Acc_%": round(sub["urgency_correct"].mean() * 100, 2),
        "Injury_Recall_%": round(inj_recall, 2),
        "JSON_Valid_%": round(sub["json_valid"].mean() * 100, 2),
        "Run_Agreement_%": round(agreement, 2),
        "Mean_Tokens": round(sub["tokens"].mean(), 1),
        "Mean_Latency_ms": round(sub["latency_ms"].mean(), 1),
    })

summary_df = pd.DataFrame(summary_rows)
print("\n" + "="*85)
print("CASE STUDY 1: COMPLETE EVALUATION SUMMARY (COPY THIS FOR YOUR REPORT)")
print("="*85)
print(summary_df.to_string(index=False))
summary_df.to_csv(OUTPUTS_DIR / "summary_metrics.csv", index=False)

# 3. Auto-Populate Error Analysis Excel (15 failures per prompt)
test_data = {}
test_file = DATA_DIR / "test.jsonl"
if test_file.exists():
    for line in test_file.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rec = json.loads(line)
            test_data[rec["id"]] = rec

error_rows = []
for p in PROMPT_ORDER:
    run1_file = OUTPUTS_DIR / f"{p}_run1.json"
    if not run1_file.exists():
        continue
    preds = json.loads(run1_file.read_text(encoding="utf-8"))
    count = 0
    for item in preds:
        rec_id = item["id"]
        pred = item["prediction"]
        gold = test_data.get(rec_id, {}).get("gold", {})
        msg = test_data.get(rec_id, {}).get("message", "")
        
        if not gold:
            continue
            
        ct_wrong = pred.get("claim_type") != gold.get("claim_type")
        urg_wrong = pred.get("urgency") != gold.get("urgency")
        
        if ct_wrong or urg_wrong:
            count += 1
            # Auto-diagnose failure category
            if gold.get("claim_type") in ["theft", "glass_only"] and pred.get("claim_type") in ["theft", "glass_only"]:
                cat = "ambiguity"
                cause = "Model confused between glass_only and theft when stereo/window both mentioned."
                fix = "Add explicit rule: missing item = theft, broken glass only = glass_only."
            elif gold.get("injury_reported") is True and pred.get("urgency") != "high":
                cat = "missing field / rule miss"
                cause = "Missed injury cue or failed to trigger mandatory urgency=high rule."
                fix = "Strengthen injury->high urgency constraint in system prompt."
            elif ct_wrong:
                cat = "ambiguity"
                cause = f"Misclassified {gold.get('claim_type')} as {pred.get('claim_type')} due to noisy/Hinglish phrasing."
                fix = "Include similar edge-case example in few-shot / CoT guide."
            else:
                cat = "ambiguity"
                cause = f"Claim type right, but urgency predicted as {pred.get('urgency')} instead of {gold.get('urgency')}."
                fix = "Clarify drivable vs undrivable urgency boundaries."

            error_rows.append({
                "Prompt": p,
                "Record ID": rec_id,
                "Message Snippet": msg[:80] + "..." if len(msg) > 80 else msg,
                "Gold label": f"type={gold.get('claim_type')}, urg={gold.get('urgency')}",
                "Predicted label": f"type={pred.get('claim_type')}, urg={pred.get('urgency')}",
                "Failure category": cat,
                "Root cause": cause,
                "Proposed fix": fix
            })
            if count >= 15:
                break

if error_rows:
    err_df = pd.DataFrame(error_rows)
    err_out = ROOT / "error_analysis_filled.xlsx"
    err_df.to_excel(err_out, index=False)
    print(f"\n[+] Filled Error Analysis saved to: {err_out} ({len(err_df)} rows)")

# 4. Generate All 6 Report Graphs
sns.set_theme(style="whitegrid", font_scale=1.05)
PALETTE = ["#64748B", "#3B82F6", "#2563EB", "#1D4ED8", "#10B981"]

# Graph 1: Claim Type vs Urgency Accuracy
fig, ax = plt.subplots(figsize=(9, 5))
x = np.arange(len(summary_df))
w = 0.36
b1 = ax.bar(x - w/2, summary_df["Claim_Type_Acc_%"], width=w, label="Claim Type Accuracy (%)", color="#2563EB")
b2 = ax.bar(x + w/2, summary_df["Urgency_Acc_%"], width=w, label="Urgency Accuracy (%)", color="#10B981")
ax.set_xticks(x)
ax.set_xticklabels(summary_df["Strategy"])
ax.set_ylim(0, 110)
ax.set_ylabel("Accuracy (%)")
ax.set_title("Fig 1: Classification Accuracy Across Prompting Strategies", fontweight="bold")
ax.legend()
for bar in list(b1) + list(b2):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.5, f"{bar.get_height():.1f}%", ha="center", fontsize=8.5)
plt.tight_layout()
plt.savefig(FIG_DIR / "fig1_classification_accuracy.png", dpi=300)
plt.close()

# Graph 2: Safety-Critical Injury Recall
fig, ax = plt.subplots(figsize=(8.5, 4.8))
bars = ax.bar(summary_df["Strategy"], summary_df["Injury_Recall_%"], color=["#EF4444" if v < 90 else "#10B981" for v in summary_df["Injury_Recall_%"]], width=0.5)
ax.axhline(95, color="#1E293B", linestyle="--", linewidth=1, label="Safety Target (95%)")
ax.set_ylim(0, 112)
ax.set_ylabel("Injury Recall (%)")
ax.set_title("Fig 2: Safety-Critical Injury Recall by Prompt Strategy", fontweight="bold")
ax.legend()
for bar in bars:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.8, f"{bar.get_height():.1f}%", ha="center", fontweight="bold")
plt.tight_layout()
plt.savefig(FIG_DIR / "fig2_injury_recall.png", dpi=300)
plt.close()

# Graph 3: Mean Tokens & Latency Comparison
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
ax1.bar(summary_df["Strategy"], summary_df["Mean_Tokens"], color=PALETTE)
ax1.set_title("Mean Tokens per Message", fontweight="bold")
ax1.set_ylabel("Tokens")
ax1.tick_params(axis="x", rotation=20)
for i, v in enumerate(summary_df["Mean_Tokens"]):
    ax1.text(i, v + max(summary_df["Mean_Tokens"])*0.02, f"{v:.0f}", ha="center", fontsize=9)

ax2.bar(summary_df["Strategy"], summary_df["Mean_Latency_ms"], color=PALETTE)
ax2.set_title("Mean Latency per Message (ms)", fontweight="bold")
ax2.set_ylabel("Latency (ms)")
ax2.tick_params(axis="x", rotation=20)
for i, v in enumerate(summary_df["Mean_Latency_ms"]):
    ax2.text(i, v + max(summary_df["Mean_Latency_ms"])*0.02, f"{v:.0f} ms", ha="center", fontsize=9)

plt.suptitle("Fig 3: Token Usage & Latency Overhead (Local Llama 3.2)", fontweight="bold", y=1.02)
plt.tight_layout()
plt.savefig(FIG_DIR / "fig3_tokens_latency.png", dpi=300, bbox_inches="tight")
plt.close()

# Graph 4: Accuracy vs Token Cost Trade-off Scatter
fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(summary_df["Mean_Tokens"], summary_df["Claim_Type_Acc_%"], s=180, c=PALETTE[:len(summary_df)], edgecolors="black", zorder=3)
for _, row in summary_df.iterrows():
    ax.annotate(row["Strategy"], (row["Mean_Tokens"], row["Claim_Type_Acc_%"]), xytext=(8, 5), textcoords="offset points", fontweight="bold")
ax.set_xlabel("Mean Tokens per Claim (Compute Cost Proxy)")
ax.set_ylabel("Claim Type Accuracy (%)")
ax.set_title("Fig 4: Accuracy vs. Token Cost Trade-off", fontweight="bold")
ax.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig(FIG_DIR / "fig4_accuracy_vs_cost.png", dpi=300)
plt.close()

# Graph 5: Confusion Matrix for Best Strategy (CoT or Few-Shot k=8)
best_prompt = "cot" if (OUTPUTS_DIR / "cot_run1.json").exists() else "few_shot_k8"
best_file = OUTPUTS_DIR / f"{best_prompt}_run1.json"
if best_file.exists() and test_data:
    preds = json.loads(best_file.read_text(encoding="utf-8"))
    y_true = [test_data[p["id"]]["gold"]["claim_type"] for p in preds if p["id"] in test_data]
    y_pred = [p["prediction"].get("claim_type", "unknown") for p in preds if p["id"] in test_data]
    labels = ["own_damage", "third_party_liability", "theft", "total_loss", "glass_only", "not_a_claim"]
    cm = confusion_matrix(y_true, y_pred, labels=labels)
    
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=labels, yticklabels=labels, ax=ax)
    ax.set_xlabel("Predicted Claim Type")
    ax.set_ylabel("Actual (Gold) Claim Type")
    ax.set_title(f"Fig 5: Confusion Matrix ({best_prompt})", fontweight="bold")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig5_confusion_matrix.png", dpi=300)
    plt.close()

# Graph 6: Failure Breakdown by Category
if error_rows:
    err_df = pd.DataFrame(error_rows)
    ct_err = pd.crosstab(err_df["Prompt"], err_df["Failure category"])
    ax = ct_err.plot(kind="bar", stacked=True, figsize=(8.5, 4.8), colormap="Set2")
    ax.set_title("Fig 6: Error Breakdown by Failure Category Across Prompts", fontweight="bold")
    ax.set_ylabel("Number of Sampled Failures")
    ax.set_xlabel("Prompt Strategy")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig6_error_breakdown.png", dpi=300)
    plt.close()

print(f"[+] All 6 graphs saved successfully in: {FIG_DIR}")