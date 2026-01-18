# Classic ML Architecture

Supervised and unsupervised models over **structured data** — the workhorse of applied AI.
Use it for prediction and scoring: churn, fraud, demand, pricing, lead scoring, intent.

## When to use it

- The output is a **prediction** (class, score, or number) over tabular or structured inputs.
- You have (or can get) **labeled examples**.
- You need **low latency** and predictable **cost** at scale.
- Explainability requirements favor models you can interrogate.

## The shape

```mermaid
flowchart LR
    subgraph Training
      RAW[(Raw data)] --> FE[Feature pipeline]
      FE --> FS[(Feature store)]
      FS --> TRAIN[Train + tune]
      TRAIN --> REG[(Model registry)]
    end
    subgraph Serving
      REQ[Request] --> FE2[Same feature pipeline]
      FE2 --> MODEL[Model from registry]
      MODEL --> RESP[Prediction + score]
      RESP --> LOG[Telemetry]
    end
    FS -. shared .- FE2
```

## Key components

| Component | Responsibility | Watch out for |
| --- | --- | --- |
| Feature pipeline | Turn raw data into features | **Training/serving skew** — share one implementation |
| Feature store | Serve consistent features online + offline | Freshness and point-in-time correctness |
| Training job | Fit and tune the model | Leakage, overfitting, untracked runs |
| Model registry | Version and stage models | Promote via evaluation, not by hand |
| Serving | Low-latency inference | Cold starts, batch vs. real-time |
| Monitoring | Detect drift and decay | Silent performance rot |

## Critical decisions

- **Algorithm:** Start with strong baselines (logistic/linear, then gradient-boosted trees
  like XGBoost/LightGBM). Reach for deep learning only when data and problem justify it.
- **Features over models:** Most gains come from better features and labels, not fancier models.
- **Calibration:** If you use the *probability*, calibrate it (Platt/isotonic). An
  uncalibrated 0.8 may not mean 80%.
- **Imbalance:** For rare events, choose metrics (PR-AUC, recall at fixed precision) and
  techniques (class weights, resampling) deliberately.
- **Point-in-time correctness:** Never compute a feature using data from after the prediction time.

## Failure modes

| Failure | Symptom | Mitigation |
| --- | --- | --- |
| Training/serving skew | Great offline, bad online | One shared feature pipeline |
| Data leakage | Implausibly high scores | Audit features; temporal splits |
| Drift | Slow accuracy decay | Monitor inputs + performance; retrain |
| Uncalibrated scores | Thresholds behave oddly | Calibrate probabilities |

## Evaluation focus

Precision/recall/F1, ROC-AUC and PR-AUC, calibration curves, and **sliced** metrics by
segment. See [evaluation](../05-evaluation.md). Keep the harness reusable — see
[Harness & Loop Engineering](../patterns/harness-and-loop-engineering.md).

## Related

- Pattern: [Cost & Latency](../patterns/cost-and-latency.md)
- Template: [Model Card](../../templates/06-model-card.md)
