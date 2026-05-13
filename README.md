# Benchmarking Lightweight Open Language Models for Multilingual Indian Tasks on Low-End Consumer Hardware v2

## Overview

This project benchmarks lightweight open-source large language models (LLMs) on multilingual Indian-language tasks using low-end consumer hardware.

The goal of this research was to evaluate how well modern lightweight language models perform in realistic Indian deployment conditions involving:
- low-resource hardware
- CPU-only inference
- multilingual prompts
- code-switching
- local offline deployment

Unlike many benchmark studies that rely on expensive GPUs and English-only evaluation, this project focuses on practical usability for average users in multilingual environments such as India.

---

## Models Evaluated

The following models were tested locally using Ollama:

| Model | Parameters | Main Strength |
|---|---|---|
| DeepSeek-R1 | 1.5B | Speed and reasoning |
| Llama 3.2 | 3B | Overall multilingual performance |
| Qwen 3 | 1.7B | Lightweight multilingual deployment |

---

## Hardware Used

All benchmarks were performed on:

- Intel i3 11th Generation CPU
- Integrated Intel Graphics
- 8GB RAM
- No dedicated GPU
- CPU-only inference
- Windows environment
- Ollama local inference

---

## Benchmark Categories

The benchmark consisted of prompts across the following categories:

- English Reasoning
- Hindi
- Tamil
- Malayalam
- Code-Switching
- Basic Arithmetic

The prompts were designed to simulate realistic Indian multilingual interactions.

---

## Evaluation Metrics

Each response was manually scored using the following metrics:

- Accuracy
- Language Quality
- Helpfulness
- Hallucination Severity
- Latency

Scores were assigned on a scale of 1–5.

---

## Key Findings

### Llama 3.2
- Best overall model across most benchmark categories
- Strong English reasoning and arithmetic performance
- Best multilingual performance among tested models
- Reliable Hindi performance
- Moderate latency

### DeepSeek-R1
- Fastest model overall
- Good English reasoning
- Inconsistent multilingual performance
- Weak Tamil and Malayalam handling

### Qwen 3
- Weakest overall benchmark performance
- Frequent blank responses during testing
- Poor multilingual reliability
- Highest hallucination severity

---

## Important Findings

- English reasoning performance was substantially stronger than regional language performance across all models.
- Tamil and Malayalam were consistently the weakest categories.
- Code-switching remained difficult for most lightweight models.
- Llama 3.2 demonstrated the strongest real-world usability under low-resource deployment conditions.

---

## Repository Structure

```text
.
├── benchmark.py
├── analysis.py
├── prompts.csv
├── results.csv
├── scored_results.csv
├── graphs/
├── paper.pdf
└── README.md
