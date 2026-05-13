import time
import requests
import pandas as pd

MODELS = [
    "llama3.2:3b",
    "qwen3:1.7b",
    "deepseek-r1:1.5b",
]

PROMPTS_FILE = "prompts_v2.csv"
OUTPUT_FILE = "results_v2.csv"
BASE_URL = "http://localhost:11434/api/generate"

def call_ollama(model: str, prompt: str) -> str:
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.0,
            "top_p": 1.0,
            "num_predict": 120
        }
    }
    resp = requests.post(BASE_URL, json=payload, timeout=600)
    resp.raise_for_status()
    return resp.json().get("response", "")

def main():
    prompts = pd.read_csv(PROMPTS_FILE)
    results = []

    for model in MODELS:
        print(f"\n=== Running model: {model} ===\n")

        for idx, row in prompts.iterrows():
            prompt = row["prompt"]
            category = row["category"]

            print(f"[{idx+1}/{len(prompts)}] {category}: {prompt[:70]}")

            start = time.time()
            error = ""
            response_text = ""

            try:
                response_text = call_ollama(model, prompt)
            except Exception as e:
                error = str(e)

            end = time.time()

            results.append({
                "model": model,
                "category": category,
                "prompt": prompt,
                "response": response_text,
                "latency": round(end - start, 3),
                "error": error
            })

            pd.DataFrame(results).to_csv(OUTPUT_FILE, index=False, encoding="utf-8")

    print(f"\nSaved results to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()