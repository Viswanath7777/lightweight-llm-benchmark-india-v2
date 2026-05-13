import pandas as pd

df = pd.read_csv("results_v2.csv")

for col in ["accuracy", "language_quality", "helpfulness", "hallucination", "notes"]:
    if col not in df.columns:
        df[col] = ""

df.to_csv("scored_results_v2.csv", index=False, encoding="utf-8")
print("Created scored_results_v2.csv")