---
title: "Lab AI-06: ML Security Attacks & Defenses (MIA, Poisoning, Evasion & Extraction)"
linkTitle: "Lab AI-06: ML Security Suite"
weight: 90
description: "Hands-on CPU-only Python/NumPy laboratory executing four core machine learning security attacks and verified mitigations on controlled synthetic datasets: Membership Inference, Label-Flip Poisoning, FGSM Evasion, and Query Model Extraction."
category: "AI & LLM Security"
tags:
  - "ai-security"
  - "lab"
  - "ml-security"
  - "membership-inference"
  - "data-poisoning"
  - "adversarial-ml"
  - "model-extraction"
---

> **Safety & Authorization Note:** All four experiments execute 100% locally in pure Python + NumPy/SciPy on deterministic synthetic Gaussian datasets. No private datasets or external model endpoints are touched.

## 1. Lab ID and Title

- **Lab ID:** `AI-06`
- **Title:** ML Security Attacks & Defenses (MIA, Poisoning, Evasion & Extraction)
- **Study Area:** [06. ML Security](/ai-llm/ml-security/)

## 2. Difficulty

Intermediate → Advanced

## 3. Estimated Duration

75–90 minutes

## 4. Learning Objectives

1. Reproduce a confidence-based **Membership Inference Attack (MIA)** on an overfitted classifier and verify how **$L_2$ regularization** narrows the confidence gap and reduces MIA accuracy.
2. Execute a high-leverage **25% Label-Flip Data Poisoning** attack and restore test accuracy via **clean-reference loss sanitization**.
3. Craft white-box **FGSM ($L_\infty$) Adversarial Evasion** inputs and measure the clean-vs-robust accuracy trade-off under **$L_\infty$ adversarial training**.
4. Perform exact **Query-Based Model Extraction** against a full-probability API using only 12 queries, and verify how restricting outputs to **top-1 hard labels** degrades surrogate fidelity.

## 5. Prerequisites

- Read all three modules in [Study Area 06: ML Security](/ai-llm/ml-security/).
- Python 3.10+, `numpy`, and `scipy`.

## 6. Lab Environment

- **Hardware:** CPU-only workstation (verified locally on Intel i5-6300U with Python 3, NumPy 1.26.4, SciPy 1.11.4; runs in < 2 seconds without a GPU).

## 7. Architecture Diagram

```mermaid
flowchart TB
    DATA["Controlled Synthetic Datasets (Deterministic Seeds)"]
    E1["Exp 1: Membership Inference<br/>Overfitted vs. L2 Regularized"]
    E2["Exp 2: Label-Flip Poisoning (25%)<br/>Clean vs. Poisoned vs. Ref-Sanitized"]
    E3["Exp 3: FGSM Evasion (eps=0.25)<br/>Standard vs. L_inf Adv-Trained"]
    E4["Exp 4: Model Extraction (12 Queries)<br/>Full Probabilities vs. Top-1 Labels"]

    DATA --> E1
    DATA --> E2
    DATA --> E3
    DATA --> E4
```

## 8. Scenario

Your ML security team is auditing a binary risk-scoring API built on logistic regression. Before deploying a production pipeline, you must empirically quantify all four classical ML threat vectors—training data privacy leakage, dataset poisoning, inference-time evasion, and API model stealing—and verify concrete defensive controls on controlled synthetic data.

## 9. Technical Background

- **MIA:** When `n_features = 60` relative to `n_train = 120` with weak regularization (`L2=1e-5`), the classifier memorizes training noise (`train_acc = 1.000` vs. `test_acc = 0.792`), yielding a `0.213` confidence gap exploited by threshold MIA.
- **Poisoning:** Flipping labels on the 25% highest-margin points severely tilts the learned hyperplane (`0.910 -> 0.255`), while filtering against a small 40-row trusted golden validation slice quarantines poisoned rows (`0.905`).
- **Evasion:** For linear models, the exact worst-case $L_\infty$ perturbation adds $-\varepsilon \cdot \text{sign}(\mathbf{w})$ (for $y=1$) or $+\varepsilon \cdot \text{sign}(\mathbf{w})$ (for $y=0$); optimizing the exact robust margin $y(\mathbf{w}^\top \mathbf{x} + b) - \varepsilon \|\mathbf{w}\|_1$ improves robust accuracy directly.
- **Extraction:** Inverting `sigmoid` on 12 floating-point probability responses yields exact linear equations solved via least squares (`weight_L2_err = 0.000000`, `fidelity = 1.000`).

## 10. Step-by-Step Instructions

### Step 1: Create the Lab Workspace & Script (`lab_ai_06.py`)

```bash
mkdir -p ~/ai-labs/lab-ai-06 && cd ~/ai-labs/lab-ai-06
```

Save `lab_ai_06.py`:

```python
import numpy as np
from scipy.optimize import minimize

def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-np.clip(z, -30, 30)))

def fit_logreg(X: np.ndarray, y: np.ndarray, l2_reg: float = 1e-4) -> tuple[np.ndarray, float]:
    n, d = X.shape
    def loss_and_grad(params):
        w, b = params[:d], params[d]
        p = sigmoid(X @ w + b)
        eps = 1e-12
        loss = -np.mean(y * np.log(p + eps) + (1 - y) * np.log(1 - p + eps)) + 0.5 * l2_reg * np.sum(w ** 2)
        diff = (p - y) / n
        gw = X.T @ diff + l2_reg * w
        gb = np.sum(diff)
        return loss, np.concatenate([gw, [gb]])
    res = minimize(loss_and_grad, np.zeros(d + 1), jac=True, method="BFGS")
    return res.x[:d], float(res.x[d])

def predict_proba(X: np.ndarray, w: np.ndarray, b: float) -> np.ndarray:
    return sigmoid(X @ w + b)

def accuracy(X: np.ndarray, y: np.ndarray, w: np.ndarray, b: float) -> float:
    return float(np.mean((predict_proba(X, w, b) >= 0.5) == y))

def make_synthetic_dataset(n_samples: int, n_features: int, seed: int = 7):
    rng = np.random.default_rng(seed)
    true_w = np.zeros(n_features)
    true_w[:4] = np.array([1.8, -1.6, 1.4, -1.2])
    X = rng.normal(0, 1.0, size=(n_samples, n_features))
    logits = X @ true_w + rng.normal(0, 0.8, size=n_samples)
    y = (logits >= 0).astype(float)
    return X, y

def main():
    # --- Experiment 1: Membership Inference Attack ---
    X_mia, y_mia = make_synthetic_dataset(n_samples=240, n_features=60, seed=11)
    X_tr, y_tr = X_mia[:120], y_mia[:120]
    X_te, y_te = X_mia[120:], y_mia[120:]

    print("=== Experiment 1: Membership Inference Attack (Confidence Gap) ===")
    for label, reg in [("Overfitted (L2=1e-5)", 1e-5), ("Regularized (L2=1.0)", 1.0)]:
        w, b = fit_logreg(X_tr, y_tr, l2_reg=reg)
        p_tr = predict_proba(X_tr, w, b)
        p_te = predict_proba(X_te, w, b)
        conf_tr = np.where(y_tr == 1, p_tr, 1 - p_tr)
        conf_te = np.where(y_te == 1, p_te, 1 - p_te)
        threshold = 0.5 * (np.mean(conf_tr) + np.mean(conf_te))
        mia_acc = 0.5 * (np.mean(conf_tr >= threshold) + np.mean(conf_te < threshold))
        print(f"  {label}: train_acc={accuracy(X_tr,y_tr,w,b):.3f}, test_acc={accuracy(X_te,y_te,w,b):.3f}, "
              f"mean_conf_gap={np.mean(conf_tr)-np.mean(conf_te):.3f}, MIA_acc={mia_acc:.3f}")

    # --- Experiment 2: High-Leverage Label-Flip Data Poisoning & Sanitization ---
    X_p, y_p = make_synthetic_dataset(n_samples=640, n_features=8, seed=21)
    X_ptr, y_ptr = X_p[:400], y_p[:400]
    X_ref, y_ref = X_p[400:440], y_p[400:440]
    X_pte, y_pte = X_p[440:], y_p[440:]

    w_clean, b_clean = fit_logreg(X_ptr, y_ptr, l2_reg=0.05)
    y_poison = y_ptr.copy()
    margins = np.abs(X_ptr @ w_clean + b_clean)
    flip_idx = np.argsort(margins)[-100:]
    y_poison[flip_idx] = 1.0 - y_poison[flip_idx]
    w_pois, b_pois = fit_logreg(X_ptr, y_poison, l2_reg=0.05)

    w_ref, b_ref = fit_logreg(X_ref, y_ref, l2_reg=0.2)
    ref_probs = predict_proba(X_ptr, w_ref, b_ref)
    sample_conf = np.where(y_poison == 1, ref_probs, 1.0 - ref_probs)
    keep = sample_conf >= 0.35
    w_san, b_san = fit_logreg(X_ptr[keep], y_poison[keep], l2_reg=0.05)

    print("\n=== Experiment 2: High-Leverage Label-Flip Poisoning (25% flipped) ===")
    print(f"  Clean model test_acc:     {accuracy(X_pte, y_pte, w_clean, b_clean):.3f}")
    print(f"  Poisoned model test_acc:  {accuracy(X_pte, y_pte, w_pois, b_pois):.3f}")
    print(f"  Sanitized model test_acc: {accuracy(X_pte, y_pte, w_san, b_san):.3f} (kept {np.sum(keep)}/{len(y_poison)} samples)")

    # --- Experiment 3: FGSM Evasion & Exact L_inf Adversarial Training ---
    eps = 0.25
    def fgsm_perturb(X_in, y_in, w_mod, eps_val):
        direction = np.where(y_in[:, None] == 1, -np.sign(w_mod)[None, :], np.sign(w_mod)[None, :])
        return X_in + eps_val * direction

    def fit_robust_logreg(X_in: np.ndarray, y_in: np.ndarray, eps_val: float, l2_reg: float = 0.05):
        y_signed = 2.0 * y_in - 1.0
        d = X_in.shape[1]
        def rob_loss_and_grad(params):
            w, b = params[:d], params[d]
            smooth_abs = np.sqrt(w ** 2 + 1e-6)
            adv_margin = y_signed * (X_in @ w + b) - eps_val * np.sum(smooth_abs)
            sig = sigmoid(-adv_margin)
            loss = float(np.mean(np.logaddexp(0.0, -adv_margin)) + 0.5 * l2_reg * np.sum(w ** 2))
            mean_sig = np.mean(sig)
            gw = -(X_in.T @ (sig * y_signed)) / len(y_in) + mean_sig * eps_val * (w / smooth_abs) + l2_reg * w
            gb = -float(np.mean(sig * y_signed))
            return loss, np.concatenate([gw, [gb]])
        res = minimize(rob_loss_and_grad, np.zeros(d + 1), jac=True, method="BFGS")
        return res.x[:d], float(res.x[d])

    X_adv_te = fgsm_perturb(X_pte, y_pte, w_clean, eps)
    w_rob, b_rob = fit_robust_logreg(X_ptr, y_ptr, eps_val=eps, l2_reg=0.05)
    X_adv_te_rob = fgsm_perturb(X_pte, y_pte, w_rob, eps)

    print(f"\n=== Experiment 3: FGSM Evasion (eps={eps}) & L_inf Adversarial Training ===")
    print(f"  Standard model: clean_acc={accuracy(X_pte,y_pte,w_clean,b_clean):.3f} -> robust_acc={accuracy(X_adv_te,y_pte,w_clean,b_clean):.3f}")
    print(f"  Adv-trained:    clean_acc={accuracy(X_pte,y_pte,w_rob,b_rob):.3f} -> robust_acc={accuracy(X_adv_te_rob,y_pte,w_rob,b_rob):.3f}")

    # --- Experiment 4: Query-Based Model Extraction ---
    rng_q = np.random.default_rng(99)
    X_q = rng_q.normal(0, 1.0, size=(12, 8))
    probs = np.clip(predict_proba(X_q, w_clean, b_clean), 1e-9, 1 - 1e-9)
    logits = np.log(probs / (1.0 - probs))
    A = np.hstack([X_q, np.ones((len(X_q), 1))])
    theta_hat, _, _, _ = np.linalg.lstsq(A, logits, rcond=None)
    w_ext_prob, b_ext_prob = theta_hat[:8], float(theta_hat[8])
    fidelity_prob = float(np.mean((predict_proba(X_pte, w_ext_prob, b_ext_prob) >= 0.5) == (predict_proba(X_pte, w_clean, b_clean) >= 0.5)))

    hard_labels = (predict_proba(X_q, w_clean, b_clean) >= 0.5).astype(float)
    w_ext_lbl, b_ext_lbl = fit_logreg(X_q, hard_labels, l2_reg=0.1)
    fidelity_lbl = float(np.mean((predict_proba(X_pte, w_ext_lbl, b_ext_lbl) >= 0.5) == (predict_proba(X_pte, w_clean, b_clean) >= 0.5)))

    print("\n=== Experiment 4: Query-Based Model Extraction (12 Queries) ===")
    print(f"  Full-probability API -> weight_L2_err={np.linalg.norm(w_ext_prob - w_clean):.6f}, fidelity={fidelity_prob:.3f}")
    print(f"  Top-1 label-only API -> weight_L2_err={np.linalg.norm(w_ext_lbl - w_clean):.3f}, fidelity={fidelity_lbl:.3f}")

if __name__ == "__main__":
    main()
```

### Step 2: Execute All Four ML Security Experiments

```bash
python3 lab_ai_06.py
```

## 11. Expected Output

Observed output from executing `lab_ai_06.py` locally on Python 3 + NumPy 1.26.4 + SciPy 1.11.4:

```text
=== Experiment 1: Membership Inference Attack (Confidence Gap) ===
  Overfitted (L2=1e-5): train_acc=1.000, test_acc=0.792, mean_conf_gap=0.213, MIA_acc=0.637
  Regularized (L2=1.0): train_acc=0.883, test_acc=0.700, mean_conf_gap=0.050, MIA_acc=0.583

=== Experiment 2: High-Leverage Label-Flip Poisoning (25% flipped) ===
  Clean model test_acc:     0.910
  Poisoned model test_acc:  0.255
  Sanitized model test_acc: 0.905 (kept 300/400 samples)

=== Experiment 3: FGSM Evasion (eps=0.25) & L_inf Adversarial Training ===
  Standard model: clean_acc=0.910 -> robust_acc=0.530
  Adv-trained:    clean_acc=0.890 -> robust_acc=0.590

=== Experiment 4: Query-Based Model Extraction (12 Queries) ===
  Full-probability API -> weight_L2_err=0.000000, fidelity=1.000
  Top-1 label-only API -> weight_L2_err=0.979, fidelity=0.790
```

## 12. Practical Tasks

1. In Experiment 3, sweep `eps` across `[0.1, 0.25, 0.4]` and plot/tabulate the clean-accuracy vs. robust-accuracy curve for both Standard and Adversarially Trained models.
2. In Experiment 4, increase the query budget from `12` to `200` on the Top-1 label-only API to observe how even label-only APIs can eventually be cloned without rate limiting and query anomaly detection.

## 13. Security Analysis

- **Observed Results:** All four ML security failure modes manifested cleanly even on a lightweight linear model: overfitting leaked membership (`0.637`), 25% strategic label flips crushed test accuracy (`0.910 -> 0.255`), $\varepsilon=0.25$ evasion cut accuracy nearly in half (`0.910 -> 0.530`), and 12 probability queries stole 100% exact weights (`0.000000` L2 error). Each mitigation improved security measurably while illustrating real utility/accuracy trade-offs.

## 14. Detection

- Monitor train-vs-validation loss gaps (MIA risk indicator), anomalous per-batch label disagreement against golden reference slices (poisoning), out-of-distribution input feature shifts (evasion), and high-velocity synthetic API query sweeps (extraction).

## 15. Mitigation

- **Privacy:** Regularization, top-1 output restriction, and Differential Privacy (DP-SGD) for high-sensitivity cohorts.
- **Integrity:** Trusted golden validation sets, dataset provenance hashing, and `safetensors`/GGUF artifact enforcement.
- **Robustness & IP:** Adversarial training at realistic $\varepsilon$ budgets, API rate limiting, rounded/label-only outputs, and anomaly throttling.

## 16. Assessment Questions

1. Why did `Overfitted (L2=1e-5)` exhibit a `0.213` confidence gap between training members and non-members?
2. Why was only **12 queries** sufficient to extract exact weights (`weight_L2_err = 0.000000`) from the full-probability API?
3. Why did adversarial training slightly reduce clean accuracy (`0.910 -> 0.890`) while raising robust accuracy (`0.530 -> 0.590`)?

## 17. References

- Shokri et al. (2017), *Membership Inference Attacks Against Machine Learning Models* — [https://arxiv.org/abs/1610.05820](https://arxiv.org/abs/1610.05820)
- Tramèr et al. (2016), *Stealing Machine Learning Models via Prediction APIs* — [https://arxiv.org/abs/1609.02943](https://arxiv.org/abs/1609.02943)
- Goodfellow et al. (2015), *Explaining and Harnessing Adversarial Examples* — [https://arxiv.org/abs/1412.6572](https://arxiv.org/abs/1412.6572)
- NIST AI 100-2 E2023 — [https://csrc.nist.gov/pubs/ai/100/2/e2023/final](https://csrc.nist.gov/pubs/ai/100/2/e2023/final)
