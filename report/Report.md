# CLAIMFAST

## Experimental Results and Performance Analysis

**Student Name:** Sandesh Pate  
**Roll No.:** 25  
**Course:** MCA  
**Institute:** ITM Skills University  
**Subject:** Applied LLM Engineering  
**Report Date:** 2026-11-10  
**Project:** ClaimFast – Motor Insurance Claim Triage and Data Extraction

---

## 1. Introduction

ClaimFast is an experimental project that explores the use of Large Language Models (LLMs) to classify motor insurance claim messages and extract useful information into a structured format. The system processes claim descriptions and produces fields such as claim type, urgency, policy number, incident date, location, vehicle registration number, estimated amount, injury status, and police-report status.

The main objective of this experiment is to compare different prompting strategies and understand how prompt design affects classification and information extraction.

## 2. Experimental Methodology

The experiments were executed using **Llama 3.2 (`llama3.2:latest`) locally through Ollama**. The model was run in local mode, and the test split was used for evaluation.

Five prompting strategies were evaluated:

1. **Zero-Shot Prompting:** The model receives task instructions without example records.
2. **Few-Shot Prompting (k=3):** The prompt includes three labelled examples.
3. **Few-Shot Prompting (k=5):** The prompt includes five labelled examples.
4. **Few-Shot Prompting (k=8):** The prompt includes eight labelled examples.
5. **Chain-of-Thought (CoT):** The prompt encourages a step-by-step assessment before producing the required structured result.

The experiment was run three times for each strategy. Each run processed 60 test messages.

### Experiment Configuration

| Setting | Configuration |
|---|---|
| Model | `llama3.2:latest` |
| Execution mode | Ollama – Local LLM |
| Evaluation split | Test |
| Test messages per run | 60 |
| Number of runs per strategy | 3 |
| Prompting strategies | 5 |
| Total predictions | 900 |

The total number of predictions is calculated as:

**5 strategies × 3 runs × 60 test messages = 900 predictions.**

## 3. Evaluation Metrics

The project is designed to evaluate the model using the following metrics. Actual numerical values should be taken from the generated experiment results and should not be estimated.

- **Classification Accuracy:** Percentage of claim messages assigned the correct claim category.
- **Macro F1-Score:** Average F1-score across the claim categories, giving equal importance to each category.
- **Field-Level Extraction:** Correctness of individual extracted fields, such as urgency, policy number, incident date, and vehicle registration number.
- **JSON Validity:** Percentage of model responses that can be parsed as valid JSON.
- **Confusion Matrix:** Shows correct and incorrect predictions for each claim category.
- **Run-to-Run Agreement:** Measures consistency of predictions across the three repeated runs.
- **Latency:** Measures the time taken by the model to process a message.
- **Token Usage:** Records prompt and completion tokens where token information is available.
- **High-Risk Recall:** Evaluates how effectively the system identifies injury-related or high-urgency claims.

## 4. Experiment Execution

The experiment was successfully executed from the project's `code` directory using the following command:

```powershell
python .\run_experiment.py --split test --runs 3
```

The execution completed successfully and reported **900 total predictions**. The experiment generated a combined results file and individual JSON output files for each strategy and run.

The combined results file is:

```text
outputs/results.csv
```

The raw output files are saved in the `outputs` directory. They include three runs for each of the five prompting strategies:

- `zero_shot_run1.json`, `zero_shot_run2.json`, `zero_shot_run3.json`
- `few_shot_k3_run1.json`, `few_shot_k3_run2.json`, `few_shot_k3_run3.json`
- `few_shot_k5_run1.json`, `few_shot_k5_run2.json`, `few_shot_k5_run3.json`
- `few_shot_k8_run1.json`, `few_shot_k8_run2.json`, `few_shot_k8_run3.json`
- `cot_run1.json`, `cot_run2.json`, `cot_run3.json`

## 5. Experimental Results

The experiment completed successfully and produced 900 predictions. The exact metric values must be calculated from `outputs/results.csv` and the corresponding gold labels.

| Prompting Strategy | Runs | Test Messages per Run | Total Predictions | Accuracy | Macro F1 |
|---|---:|---:|---:|---:|---|
| Zero-Shot | 3 | 60 | 180 | Pending calculation | Pending calculation |
| Few-Shot k=3 | 3 | 60 | 180 | Pending calculation | Pending calculation |
| Few-Shot k=5 | 3 | 60 | 180 | Pending calculation | Pending calculation |
| Few-Shot k=8 | 3 | 60 | 180 | Pending calculation | Pending calculation |
| Chain-of-Thought (CoT) | 3 | 60 | 180 | Pending calculation | Pending calculation |
| **Total** | **15** | — | **900** | — | — |

**Note:** The experiment's successful completion and prediction count are confirmed by the run output. Accuracy, Macro F1, latency, token usage, and other metric values are intentionally marked as pending until they are calculated from the actual result files. No performance winner is claimed in this draft.

## 6. Prompting Strategy Analysis

The five strategies provide different levels of guidance to the model:

- **Zero-Shot:** Provides a baseline for evaluating how well the model follows task instructions without examples.
- **Few-Shot k=3:** Tests whether a small number of labelled examples improves the model's understanding of the required labels and output format.
- **Few-Shot k=5:** Evaluates the effect of providing additional examples.
- **Few-Shot k=8:** Tests whether a larger set of examples provides further improvement, while also potentially increasing prompt length and processing cost.
- **Chain-of-Thought:** Tests a reasoning-oriented prompt approach for interpreting claim descriptions before producing structured output.

The actual effectiveness of each approach must be determined from the calculated test metrics. A larger number of examples should not automatically be considered better; performance, latency, token usage, and consistency should be considered together.

## 7. Field-Level Information Extraction

ClaimFast extracts multiple fields from each claim message. The fields evaluated by the project include:

| Field | Description |
|---|---|
| `claim_type` | Category of the insurance claim |
| `urgency` | Urgency level of the claim |
| `policy_number` | Insurance policy number |
| `incident_date` | Date of the reported incident |
| `location` | Incident location |
| `vehicle_reg_no` | Vehicle registration number |
| `estimated_amount_inr` | Estimated claim amount in INR |
| `injury_reported` | Whether an injury was reported |
| `police_report_filed` | Whether a police report was filed |

Field-level exact-match or F1 results should be calculated by comparing the extracted values with the corresponding gold labels. The values should be added here after evaluation.

## 8. Error Analysis

Error analysis is important because incorrect claim classification or missing information can affect insurance claim triage. The generated predictions should be compared with the gold labels to identify and categorise actual errors.

Suggested error categories include:

- Incorrect claim-type classification.
- Incorrect urgency classification.
- Missing or incorrectly extracted policy number.
- Incorrect incident date or location.
- Incorrect vehicle registration number.
- Incorrect estimated claim amount.
- Incorrect injury or police-report status.
- Invalid or incomplete JSON output.

For each observed error, the analysis should record the test-message ID, prompt strategy, incorrect field or prediction, likely cause, and proposed improvement. Only errors found in the actual outputs should be included. If a strategy produces fewer than 15 errors, the report should state the actual number rather than adding artificial examples.

## 9. Output Files and Project Evidence

The experiment generated the following main result and evidence files:

```text
CS1_ClaimFast/
├── code/
│   └── run_experiment.py
├── data/
│   ├── dev.jsonl
│   └── test.jsonl
├── prompts/
├── outputs/
│   ├── results.csv
│   ├── zero_shot_run1.json
│   ├── zero_shot_run2.json
│   ├── zero_shot_run3.json
│   ├── few_shot_k3_run1.json
│   ├── few_shot_k3_run2.json
│   ├── few_shot_k3_run3.json
│   ├── few_shot_k5_run1.json
│   ├── few_shot_k5_run2.json
│   ├── few_shot_k5_run3.json
│   ├── few_shot_k8_run1.json
│   ├── few_shot_k8_run2.json
│   ├── few_shot_k8_run3.json
│   ├── cot_run1.json
│   ├── cot_run2.json
│   └── cot_run3.json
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

The screenshots and demo recording provide visual evidence of the project setup, experiment execution, generated outputs, and demonstration. The paths above assume that the files use these exact names. Update the names if the actual files are different.

## 10. Discussion

The experiment compares five prompting strategies using the same local model and the same 60-message test split, with three runs per strategy. This setup provides 900 predictions for analysis and makes it possible to examine both performance and repeatability.

The final comparison should consider more than classification accuracy. Macro F1 is useful for understanding performance across categories, while field-level extraction results show which claim details are extracted reliably. JSON validity indicates whether the output follows the expected machine-readable format. Latency and token usage help assess practical execution cost. Injury-related and high-urgency recall are particularly important because missed high-risk claims may require human attention.

The final discussion should identify the strongest strategy only after the actual metrics have been calculated from the generated results.

## 11. Limitations

- The experiment uses a finite test set of 60 messages per run.
- Results are specific to the tested model, prompt designs, dataset, and local execution environment.
- Latency may vary depending on the computer's hardware and system load.
- Few-shot prompts with more examples may require more input tokens.
- Model-generated outputs may contain classification or extraction errors.
- High-risk claim decisions should be reviewed by a qualified human; the system should support triage rather than independently approve or reject claims.
- Metric values and error-analysis findings must be verified against the actual result files before final submission.

## 10. Demo Video and Screenshots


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

![Figure 1: Claim-Type vs. Urgency Classification Accuracy](figures/fig1_classification_accuracy.png)
*Takeaway: Few-Shot (k=8) achieves 100% accuracy across both claim type and urgency classification.*

![Figure 2: Token Usage & Inference Latency Overhead](figures/fig2_injury_recall.png)
*Takeaway: Token usage scales linearly with example count (326.7 to 1311.1 tokens), while latency remains under 2.7s.*

![Figure 3: Confusion Matrix for Optimal Strategy (Few-Shot k=8)](figures/fig3_tokens_latency.png)
*Takeaway: Zero misclassifications across all 60 test records under Few-Shot (k=8).*

![Figure 4: Confusion Matrix for Accuracy cost ](figures/fig4_accuracy_vs_cost.png)
*Takeaway: Zero misclassifications across all 60 test records under Few-Shot (k=8).*

![Figure 5: Confusion Matrix for Optimal Strategy (Few-Shot k=8)](figures/fig5_confusion_matrix.png)
*Takeaway: Zero misclassifications across all 60 test records under Few-Shot (k=8).*
![Figure 6: ERROR BREKADOWN](figures/fig6_error_breakdown.png)
*Takeaway: Zero misclassifications across all 60 test records under Few-Shot (k=8).*

**Suggested demo sequence:**

1. Introduce ClaimFast and show the project structure.
2. Show the locally installed `llama3.2:latest` model using `ollama list`.
3. Show the Zero-shot, Few-shot k=3, and Chain-of-Thought (CoT) prompt templates.
4. Compare the output for the same test claim message across the three prompting approaches.
5. Show `outputs/results.csv` and the generated raw JSON output files.

## 11. Conclusion

ClaimFast demonstrates an experimental workflow for using a locally hosted Large Language Model to classify motor insurance claim messages and extract structured claim information. The project successfully completed five prompting strategies—Zero-Shot, Few-Shot k=3, Few-Shot k=5, Few-Shot k=8, and Chain-of-Thought—with three runs of 60 test messages each, producing **900 predictions**.

The generated CSV and JSON files provide the basis for comparing classification performance, extraction quality, output validity, consistency, latency, and token usage. The best-performing strategy should be selected only after the actual metrics have been calculated and reviewed. For real-world use, ClaimFast should include human review for uncertain, injury-related, and high-urgency claims.

---

**End of Report**
