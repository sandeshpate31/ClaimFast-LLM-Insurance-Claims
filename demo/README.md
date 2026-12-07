# ClaimFast – Motor Insurance Claim Triage and Data Extraction

## Student Information

- **Name:** Sandesh Pate
- **Roll Number:** 25
- **Course:** MCA
- **Institute:** ITM Skills University
- **Subject:** Applied LLM Engineering

---

## 1. Project Overview

ClaimFast is a prompt-engineering case study for triaging motor-insurance claim messages and extracting structured information from unstructured customer messages. The experiment compares five prompting strategies using a locally hosted Llama 3.2 model through Ollama.

The system is intended as an experimental decision-support prototype. It does **not** make final insurance decisions; safety-critical or ambiguous cases require human review.

## 2. Objectives

- Classify incoming claim messages by claim type and urgency.
- Extract explicitly stated claim details into a structured JSON response.
- Compare zero-shot, few-shot, and Chain-of-Thought (CoT) prompting.
- Evaluate repeatability across three runs on the same held-out test set.
- Review accuracy, extraction quality, JSON validity, latency, token usage, and safety-critical recall where the available evaluation script supports them.

## 3. Technology Stack

| Component | Used |
|---|---|
| Programming language | Python |
| Local model runtime | Ollama |
| Language model | `llama3.2:latest` |
| Output format | JSON |
| Experiment summary | CSV (`outputs/results.csv`) |
| Raw predictions | JSON files in `outputs/` |

## 4. Prompting Strategies

The experiment uses five strategies:

1. **Zero-shot:** task instructions and output schema without demonstrations.
2. **Few-shot k=3:** instructions plus three labelled examples.
3. **Few-shot k=5:** instructions plus five labelled examples.
4. **Few-shot k=8:** instructions plus eight labelled examples.
5. **Chain-of-Thought (CoT):** a prompt that asks the model to consider the classification rules and then return the structured answer. For reporting, evaluate the final answer and any concise explanation exposed by the implementation; do not publish private/internal reasoning traces.

All strategies should use the same model, test split, and generation settings (temperature 0 if supported), so that the comparison is as fair as possible.

## 5. Dataset and Evaluation Design

The assignment brief describes an 80-message dataset split into 20 development messages and 60 held-out test messages. The experiment run shown in the terminal used the `test` split with 60 messages.

Each of the five strategies was run three times:

| Item | Count |
|---|---:|
| Prompt strategies | 5 |
| Test messages per run | 60 |
| Runs per strategy | 3 |
| Predictions per strategy | 180 |
| **Total predictions** | **900** |

The test set should remain held out and must not be used for prompt tuning. The assignment also asks for a second-person check of at least 20 gold-labelled messages; document this only if it was actually completed.

## 6. Project Structure

The following is the expected submission layout. Keep the actual filenames in the repository consistent with the files in your project.

```text
CS1_ClaimFast/
├── code/
│   ├── run_experiment.py
│   └── requirements.txt
├── data/
│   ├── dev.jsonl
│   └── test.jsonl
├── prompts/
│   ├── zero_shot.txt
│   ├── few_shot_k3.txt
│   ├── few_shot_k5.txt
│   ├── few_shot_k8.txt
│   └── cot.txt
├── outputs/
│   ├── zero_shot_run1.json
│   ├── zero_shot_run2.json
│   ├── zero_shot_run3.json
│   ├── few_shot_k3_run1.json
│   ├── ... (remaining strategy/run files)
│   └── results.csv
├── Screenshots/
│   ├── Screenshot 2026-11-10 010124.png
│   └── (other three evidence screenshots)
├── report/
│   ├── ClaimFast_CS1_Report.pdf
│   └── error_analysis.xlsx
├── demo/
│   └── ClaimFast_Demo.mp4
└── README.md
```

This is a suggested structure. If your project stores the video directly inside `Screenshots/`, update the tree to match the real folder.

## 7. Setup and Execution

Run these commands from the `CS1_ClaimFast` project root in Windows PowerShell:

```powershell
# Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies (adjust the path if requirements.txt is elsewhere)
pip install -r .\code\requirements.txt

# Confirm Ollama and the model are available
ollama list
ollama pull llama3.2:latest

# Run the held-out test experiment (five strategies x three runs)
cd .\code
python .\run_experiment.py --split test --runs 3
```

Expected completion message from the completed run:

```text
Experiment completed successfully!
Total predictions: 900
Mode: OLLAMA - LOCAL LLM
See outputs/results.csv and raw JSON files.
```

If the project is already configured, do not repeat the experiment merely to create the demo. The generated outputs can be inspected directly.

## 8. Inspecting Results

From the `code` directory:

```powershell
# Preview the CSV summary
Import-Csv ..\outputs\results.csv | Select-Object -First 15 | Format-Table -AutoSize

# Count the CSV records
(Import-Csv ..\outputs\results.csv).Count

# List raw prediction files
Get-ChildItem ..\outputs\*.json | Select-Object Name, Length
```

The final report should calculate and present the actual metrics from `results.csv` and the raw predictions. Do not infer accuracy, macro-F1, best strategy, or injury/high-urgency recall from the prediction count alone.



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

**Suggested demo sequence:**

1. Introduce ClaimFast and show the project structure.
2. Show the locally installed `llama3.2:latest` model using `ollama list`.
3. Show the Zero-shot, Few-shot k=3, and Chain-of-Thought (CoT) prompt templates.
4. Compare the output for the same test claim message across the three prompting approaches.
5. Show `outputs/results.csv` and the generated raw JSON output files.

**Evidence folder structure:**

```
CS1_ClaimFast/
│
├── README.md
│
├── code/
├── data/
├── prompts/
├── outputs/
│
├── demo/
│   └── README.md
│
└── Screenshots/
    ├── 01.png
    ├── 02.png
    ├── 03.png
    ├── 04.png
    ├── 05.png
    ├── 06.png
    ├── 07.png
    ├── 08.png
    ├── 09.png
    ├── 10.png
    └── demo.mp4
```

Keep the video and all ten screenshot files in the `Screenshots` folder when submitting the project. The paths above are relative to the `CS1_ClaimFast` project directory. Make sure the actual filenames match this list exactly.

## 10. Required Submission Checklist

- [ ] 4–6 page report PDF with actual result tables, error analysis, recommendation, and limitations.
- [ ] Five prompt templates with version notes.
- [ ] `dev.jsonl` and `test.jsonl` with gold labels.
- [ ] One-page labelling guide.
- [ ] Working Python code and `requirements.txt`.
- [ ] Raw model outputs and complete `results.csv`.
- [ ] Error analysis sheet with at least 15 categorised failures per prompt, cause, and proposed fix. Do not fabricate failures; explain if a strategy has fewer than 15 observed failures.
- [ ] Approximately three-minute demo video or screenshots showing one message through all three demo approaches.
- [ ] Record model version and generation settings; document second-person label verification only if completed.

## 11. Limitations and Responsible Use

- Performance depends on the quality and coverage of the labelled dataset and prompt examples.
- Ambiguous, incomplete, mixed-incident, or unusual claim messages may be misclassified.
- A missed injury or high-urgency case is safety-critical and should be routed for human review.
- Extracted values must not be invented when absent from the source message.
- The model output is a prototype and must not be used as an autonomous claims decision.

## 12. Reproducibility Note

The completed terminal run reports 900 predictions using `llama3.2:latest` through local Ollama, on the 60-message test split, with five strategies and three runs per strategy. The numerical performance results and winning strategy must be taken from the submitted `results.csv`; they are intentionally not asserted here until that file has been inspected.

---
**Prepared by:** Sandesh Pate  
**Case Study:** CS1 – ClaimFast  
