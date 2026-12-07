
import os
import json
import csv
import time
import argparse
import re
from pathlib import Path
from openai import OpenAI

ROOT = Path(__file__).resolve().parents[1]

FIELDS = [
    "claim_type",
    "urgency",
    "policy_number",
    "incident_date",
    "location",
    "vehicle_reg_no",
    "estimated_amount_inr",
    "injury_reported",
    "police_report_filed",
]

PROMPTS = {
    "zero_shot": "zero_shot.txt",
    "few_shot_k3": "few_shot_k3.txt",
    "few_shot_k5": "few_shot_k5.txt",
    "few_shot_k8": "few_shot_k8.txt",
    "cot": "cot.txt",
}

# Connect to local Ollama server
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

MODEL = "llama3.2:latest"


def predict(msg, prompt_name):
    prompt_path = ROOT / "prompts" / PROMPTS[prompt_name]

    prompt = prompt_path.read_text(encoding="utf-8")
    prompt = prompt.replace("{{message}}", msg)

    # Request structured JSON output
    prompt += """

Return ONLY one valid JSON object.
Do not include Markdown or explanations.
Use exactly these keys:
claim_type, urgency, policy_number, incident_date,
location, vehicle_reg_no, estimated_amount_inr,
injury_reported, police_report_filed.

Use null for unavailable values.
"""

    response = client.chat.completions.create(
        model=MODEL,
        temperature=0,
        messages=[
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"}
    )

    raw = response.choices[0].message.content or ""

    # Extract JSON from model response
    match = re.search(r"\{.*\}", raw, re.DOTALL)

    if not match:
        raise ValueError(f"Model did not return valid JSON: {raw}")

    prediction = json.loads(match.group(0))

    if not isinstance(prediction, dict):
        raise ValueError("Model output is not a JSON object")

    tokens = (
        response.usage.total_tokens
        if response.usage
        else len(prompt.split()) + len(raw.split())
    )

    return prediction, raw, tokens


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--split",
        choices=["dev", "test"],
        default="test"
    )

    parser.add_argument(
        "--runs",
        type=int,
        default=1
    )

    args = parser.parse_args()

    data_path = ROOT / "data" / f"{args.split}.jsonl"

    data = [
        json.loads(line)
        for line in data_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    outdir = ROOT / "outputs"
    outdir.mkdir(exist_ok=True)

    rows = []

    print(f"Model: {MODEL}")
    print("Mode: OLLAMA - LOCAL LLM")
    print(f"Dataset: {args.split}")
    print("Starting experiment...\n")

    for name in PROMPTS:
        print(f"Running prompt: {name}")

        for run in range(1, args.runs + 1):
            rawlist = []

            for index, rec in enumerate(data, start=1):
                start_time = time.perf_counter()

                pred, raw, tokens = predict(
                    rec["message"],
                    name
                )

                latency = (
                    time.perf_counter() - start_time
                ) * 1000

                rawlist.append({
                    "id": rec["id"],
                    "raw": raw,
                    "prediction": pred,
                    "tokens": tokens,
                    "latency_ms": round(latency, 2)
                })

                gold = rec["gold"]

                rows.append({
                    "prompt": name,
                    "run": run,
                    "id": rec["id"],
                    "claim_type_correct":
                        pred.get("claim_type") == gold["claim_type"],
                    "urgency_correct":
                        pred.get("urgency") == gold["urgency"],
                    "json_valid": isinstance(pred, dict),
                    "injury_gold":
                        gold["injury_reported"] is True,
                    "injury_recalled":
                        pred.get("injury_reported") is True,
                    "tokens": tokens,
                    "latency_ms": round(latency, 2)
                })

                if index % 10 == 0:
                    print(
                        f"  Run {run}: {index}/{len(data)} completed"
                    )

            output_file = outdir / f"{name}_run{run}.json"

            output_file.write_text(
                json.dumps(rawlist, indent=2),
                encoding="utf-8"
            )

    if rows:
        with (outdir / "results.csv").open(
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=rows[0].keys()
            )
            writer.writeheader()
            writer.writerows(rows)

    print("\nExperiment completed successfully!")
    print(f"Total predictions: {len(rows)}")
    print("Mode: OLLAMA - LOCAL LLM")
    print("See outputs/results.csv and raw JSON files.")


if __name__ == "__main__":
    main()
