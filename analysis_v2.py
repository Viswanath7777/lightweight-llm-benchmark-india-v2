import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("scored_results_v2.csv")

metrics = ["accuracy", "language_quality", "helpfulness", "hallucination"]

for metric in metrics:
    avg = df.groupby("model")[metric].mean()
    plt.figure(figsize=(7, 4))
    avg.plot(kind="bar")
    plt.title(f"Average {metric.replace('_', ' ').title()} by Model")
    plt.ylabel("Score")
    plt.xlabel("Model")
    plt.tight_layout()
    plt.savefig(f"{metric}.png", dpi=300)
    plt.close()

lat = df.groupby("model")["latency"].mean()
plt.figure(figsize=(7, 4))
lat.plot(kind="bar")
plt.title("Average Latency by Model")
plt.ylabel("Seconds")
plt.xlabel("Model")
plt.tight_layout()
plt.savefig("latency.png", dpi=300)
plt.close()

cat_acc = df.pivot_table(values="accuracy", index="category", columns="model", aggfunc="mean")
plt.figure(figsize=(11, 5))
cat_acc.plot(kind="bar")
plt.title("Accuracy by Category")
plt.ylabel("Score")
plt.xlabel("Category")
plt.tight_layout()
plt.savefig("category_accuracy.png", dpi=300)
plt.close()

print("Graphs saved.")