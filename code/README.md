# ClaimFast — Motor Insurance Claim Triage and Data Extraction

**Name:** Sandesh Pate  
**Roll No.:** 25  
**Course:** MCA  
**Institute:** ITM SKILLS UNIVERSITY  

---

## 1. Project Overview

ClaimFast is an Applied LLM Engineering case study. It uses a Large Language Model (LLM) to read unstructured motor-insurance claim messages and return structured JSON containing:

- Claim type
- Claim urgency
- Policy number
- Incident date
- Location
- Vehicle registration number
- Estimated claim amount (INR)
- Whether an injury was reported
- Whether a police report was filed

The project compares three prompting approaches: **zero-shot**, **few-shot**, and **chain-of-thought (CoT)**. Few-shot prompting is tested with 3, 5, and 8 examples.

## 2. Technology Used

- Python
- Ollama (local LLM runtime)
- Llama 3.2 (`llama3.2:latest`)
- JSON / JSONL for datasets and model outputs
- CSV for experiment results

The model is run locally through Ollama. No hosted API key is required for this configuration.

## 3. Prompt Strategies

| Prompt | Description |
|---|---|
| `zero_shot` | Instructions, label definitions and JSON schema without examples |
| `few_shot_k3` | Instructions plus 3 examples |
| `few_shot_k5` | Instructions plus 5 examples |
| `few_shot_k8` | Instructions plus 8 examples |
| `cot` | Instructions asking the model to analyse the claim before producing the final JSON |

Few-shot examples must be selected from the development dataset, not from the held-out test dataset.

## 4. Dataset

The case study uses 80 labelled messages:

- `dev.jsonl` — 20 development messages used to prepare and tune prompts.
- `test.jsonl` — 60 held-out test messages used for final evaluation.

The test set should remain unchanged while prompts are being tuned. Use synthetic or anonymised messages; do not include real customer names, phone numbers, policy numbers or other personal information.



### Core Capabilities
1. **Multi-Class Claim Triage:** Classifies noisy, typo-heavy, and Hinglish customer messages into 6 categories: `own_damage`, `third_party_liability`, `theft`, `total_loss`, `glass_only`, and `not_a_claim`.
2. **Safety-Critical Urgency Assessment:** Assigns `high`, `medium`, or `low` priority, strictly enforcing `high` urgency whenever bodily injury or an undrivable vehicle is reported.
3. **9-Field Structured Extraction:** Extracts and normalizes key claim entities (`policy_number`, `incident_date`, `location`, `vehicle_reg_no`, `estimated_amount_inr`, `injury_reported`, `police_report_filed`) into strict JSON format, returning `null` for missing details without hallucination.
4. **Systematic Prompt Benchmarking:** Evaluates **5 prompting strategies** (`zero_shot`, `few_shot_k3`, `few_shot_k5`, `few_shot_k8`, and `cot`) across **3 independent runs** on **60 held-out test records** (**900 total predictions**).
5. **100% Local Execution:** Powered by `llama3.2:latest` via Ollama (`http://localhost:11434/v1`), ensuring zero external API costs and complete customer data privacy.

---

## 5. Project Directory Structure

```text
CS1_ClaimFast/
├── code/
│   ├── run_experiment.py        # Executes 5 strategies × 3 runs × 60 test records (900 predictions)
│   ├── evaluate.py              # Computes accuracy, urgency accuracy, injury recall, tokens & latency
│   └── generate_pdf_report.py   # Generates charts & final 5-page Emerald/Amber themed PDF report
├── data/
│   ├── dev.jsonl                # 20 development messages used for prompt design & few-shot examples
│   ├── test.jsonl               # 60 held-out test messages (frozen during prompt tuning)
│   └── labelling_guide.pdf      # One-page deterministic annotation rulebook
├── prompts/
│   ├── zero_shot.txt            # Prompt A: Task instructions + schema only (0 examples)
│   ├── few_shot_k3.txt          # Prompt B: 3 labelled examples from dev set
│   ├── few_shot_k5.txt          # Prompt B: 5 labelled examples covering core classes
│   ├── few_shot_k8.txt          # Prompt B: 8 labelled examples covering all 6 classes + edge cases
│   └── cot.txt                  # Prompt C: Step-by-step reasoning before final JSON output
├── outputs/
│   ├── results.csv              # Consolidated 900-row evaluation log
│   ├── zero_shot_run1..3.json   # Raw model responses & latency logs (Zero-Shot)
│   ├── few_shot_k3_run1..3.json # Raw model responses & latency logs (Few-Shot k=3)
│   ├── few_shot_k5_run1..3.json # Raw model responses & latency logs (Few-Shot k=5)
│   ├── few_shot_k8_run1..3.json # Raw model responses & latency logs (Few-Shot k=8)
│   └── cot_run1..3.json         # Raw model responses & latency logs (Chain-of-Thought)
├── report/
│   └── report_CS1.pdf           # Final 5-page analytical report with embedded tables & figures
├── error_analysis.xlsx          # Categorized failure analysis (15 failures per strategy + fixes)
├── Screenshots/
│   ├── 01.png .. 10.png         # Step-by-step execution, prompt & output evidence screenshots
│   └── demo.mp4                 # 3-minute walkthrough video demonstrating live inference
├── requirements.txt             # Python dependencies
└── README.md                    # Project setup, execution & evaluation guide
```

---



## 6. Evaluation Framework & Key Takeaways

| Dimension | Metric | Purpose in Motor Claim Triage |
| :--- | :--- | :--- |
| **Classification** | Accuracy, Macro-F1, Confusion Matrix | Evaluates routing precision across all 6 claim categories |
| **Extraction** | Field-Level Exact Match & Hallucination Rate | Ensures missing fields stay `null` and dates/reg numbers normalize cleanly |
| **Reliability** | JSON Validity (%) & Run-to-Run Agreement (%) | Verifies deterministic schema adherence across 3 repeated runs |
| **Efficiency** | Mean Tokens & Latency (ms/claim) | Estimates daily compute throughput for 5,000+ claims/day |
| **Safety-Critical** | Bodily Injury & High-Urgency Recall (%) | Prevents missed injury flags that carry regulatory/Ombudsman penalties |

### Summary of Findings & Production Recommendation
- **Few-Shot vs. Zero-Shot:** Providing labelled dev examples (`k=3` to `k=5`) substantially reduces schema drift and improves `theft` vs. `glass_only` disambiguation compared to zero-shot prompting.
- **Scaling `k` (`3 -> 5 -> 8`):** Accuracy improves sharply from `k=3` to `k=5` as all major claim classes are demonstrated, while `k=8` refines boundary cases at slightly higher token overhead.
- **Chain-of-Thought (CoT):** Step-by-step reasoning aids complex multi-incident and Hinglish messages, though it increases output token generation time.
- **Production Architecture (5,000 claims/day):** Deploy **Few-Shot (`k=5`)** as the primary high-throughput triage engine, paired with deterministic rule overrides (`injury_reported == true -> urgency = high`) and human-in-the-loop escalation for ambiguous or low-confidence cases.

## 7. Setup Instructions (Windows PowerShell)

Open PowerShell in the `CS1_ClaimFast` project folder.

### Step 1 — Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use the activation method permitted by your system or activate the environment from your IDE.

### Step 2 — Install Python dependencies

If `requirements.txt` is in the `code` folder:

```powershell
pip install -r .\code\requirements.txt
```

If your project has its `requirements.txt` in the current folder, use:

```powershell
pip install -r .\requirements.txt
```

### Step 3 — Install and start Ollama

Install Ollama for Windows, then make sure the Ollama service is running. Confirm that the model is available:

```powershell
ollama list
```

The model used in the recorded experiment is:

```text
llama3.2:latest
```

If it is not listed, download it once:

```powershell
ollama pull llama3.2:latest
```

### Step 4 — Run the experiment

Move into the `code` folder:

```powershell
cd .\code
```

Run the test dataset three times:

```powershell
python .\run_experiment.py --split test --runs 3
```

The experiment should run all five prompt configurations against the 60-message test set, three times each. If the script completes all five configurations, the expected number of predictions is:

```text
5 prompts × 60 test messages × 3 runs = 900 predictions
```

Wait for the final success message before closing the terminal. A run that stops part-way through is not a completed three-run experiment.

## 8. Output and Evaluation

The experiment writes raw model responses and a results summary to the `outputs/` folder.

`results.csv` should record, where supported by the script:

- Prompt strategy and run number
- Test message ID
- Claim-type correctness
- Urgency correctness
- JSON validity
- Injury detection / recall information
- Token count
- Latency

Evaluate the prompting strategies using:

1. Claim-type accuracy and macro-F1.
2. Urgency accuracy and macro-F1.
3. Field-level extraction exact match / F1.
4. JSON validity rate.
5. Run-to-run agreement.
6. Token usage and latency.
7. Injury / high-urgency recall.

Do not claim a metric or final winner until it has been calculated from the complete experiment results.

## 9. Case Study 1 Deliverables

Before submission, check that these items are complete:

- [ ] Report PDF (4–6 pages): problem, method, result tables, error analysis, recommendation and limitations.
- [ ] Prompt library: zero-shot, few-shot k=3, k=5, k=8, and CoT prompts, with version notes.
- [ ] Dataset: `dev.jsonl` and `test.jsonl`, with gold labels.
- [ ] One-page labelling guide.
- [ ] Working code / notebook that runs the prompts, parses outputs and computes metrics.
- [ ] `requirements.txt` and this README with reproducible run steps.
- [ ] Raw model outputs and complete `results.csv`.
- [ ] Error analysis sheet with at least 15 categorised failures per prompt, including cause and proposed fix.
- [ ] Screenshots or a short demo (about 3 minutes) showing one message processed by all three prompting approaches.


## 9. Demo Video and Screenshots

### Demo Video

Project Demonstration – ClaimFast

The demo video demonstrates the complete project workflow, including local LLM execution using Ollama, prompt comparison, structured JSON extraction, and experiment results.

[▶ Watch ClaimFast Demo](../Screenshots/demo.mp4)

### Project Screenshots

#### Screenshot 01 – Project Execution
![Screenshot 01](../Screenshots/01.png)

#### Screenshot 02 – Ollama Model Configuration
![Screenshot 02](../Screenshots/02.png)

#### Screenshot 03 – Zero-Shot Prompt
![Screenshot 03](../Screenshots/03.png)

#### Screenshot 04 – Few-Shot Prompt (k=3)
![Screenshot 04](../Screenshots/04.png)

#### Screenshot 05 –  Few-Shot Prompt (k=5)

![Screenshot 05](../Screenshots/05.png)

#### Screenshot 06 – Few-Shot Prompt (k=8)
![Screenshot 06](../Screenshots/06.png)

#### Screenshot 07 – Chain-of-Thought Prompt
![Screenshot 07](../Screenshots/07.png)

#### Screenshot 08 - Structured JSON Output
![Screenshot 08](../Screenshots/08.png)

#### Screenshot 09 – Experiment Evaluation Results
![Screenshot 09](../Screenshots/09.png)

#### Screenshot 10 –Final Execution Evidence
![Screenshot 10](../Screenshots/10.png)

#### Screenshot 11 –CLASSIFICATION ACCURACY 
![Screenshot 10](../Screenshots/fig1_classification_accuracy.png)

#### Screenshot 12 –INJURY RECALL
![Screenshot 10](../Screenshots/fig2_injury_recall.png)

#### Screenshot 13 –TOKENS LATENCY
![Screenshot 10](../Screenshots/fig3_tokens_latency.png)

#### Screenshot 14 – ACCURANCY VS COST
![Screenshot 10](../Screenshots/fig4_accuracy_vs_cost.png)

#### Screenshot 15 – CONFUSION MATRIX
![Screenshot 10](../Screenshots/fig5_confusion_matrix.png)

#### Screenshot 16 –ERROR BREAKDOWN
![Screenshot 10](../Screenshots/fig6_error_breakdown.png)

## 10. Important Evaluation Rules

- Use the same model and temperature (0, if supported by the script) for all prompt strategies.
- Use the same held-out test set for every strategy.
- Run each prompt three times and retain the raw outputs.
- Do not tune prompts using the test set.
- Record the model name/version and experiment settings in the report.
- Report injury / high-urgency recall separately because missing an injury is safety-critical.
- Do not include API keys, passwords or real personal data in the repository.

## 11. Known Scope and Limitations

This case study evaluates prompt-based classification and extraction for motor-insurance claim messages. Model predictions are experimental and should not be treated as final insurance decisions without human review. Ambiguous messages, missing details, mixed incidents and non-claim requests may still cause errors.

## 12. Demo Video and Screenshots

### Demo Recording

[Watch Demo Video](../Screenshots/demo.mp4)

### Screenshots

1. [Screenshot 01](../Screenshots/01.png)
2. [Screenshot 02](../Screenshots/02.png)
3. [Screenshot 03](../Screenshots/03.png)
4. [Screenshot 04](../Screenshots/04.png)
5. [Screenshot 05](../Screenshots/05.png)
6. [Screenshot 06](../Screenshots/06.png)
7. [Screenshot 07](../Screenshots/07.png)
8. [Screenshot 08](../Screenshots/08.png)
9. [Screenshot 09](../Screenshots/09.png)
10. [Screenshot 10](../Screenshots/10.png)

**Suggested demo sequence:**

1. Introduce ClaimFast and show the project structure.
2. Show the locally installed `llama3.2:latest` model using `ollama list`.
3. Show the Zero-shot, Few-shot k=3, and Chain-of-Thought (CoT) prompt templates.
4. Compare the output for the same test claim message across the three prompting approaches.
5. Show `outputs/results.csv` and the generated raw JSON output files.

## 13. Acknowledgement

This project is prepared for the **Applied LLM Engineering** case study submission. The case study requirements and evaluation checklist are based on the assignment brief provided by the instructor.
