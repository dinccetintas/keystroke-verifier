# Senior Data Scientist Take-Home: Keystroke Biometrics

Build a keystroke-dynamics verifier end to end: acquire public keystroke data, learn an embedding, train a one-class or two-class classifier, report AUC, FPR at 95% TPR and FNR at 99% TNR, and outline a path to production. Plan for about 8 hours of active work; training jobs can run in the background, and a laptop CPU is enough. Submit within 14 days of receiving this brief.

## The problem

We verify people by how they type: given a few enrolled attempts from a user, decide whether a new attempt came from them or from someone else. In production the model meets users it never saw in training, so what we care about is a representation that generalises to **new people**, not one that memorises the training set.

Two error types matter and they trade off against each other:

- **False rejects** (a genuine user is blocked): friction, support calls, lost customers.
- **False accepts** (an impostor gets through): fraud.

We want to see how you get from raw key events to a verifier, and how you reason about that trade-off.

## Data

Use the public **CMU Keystroke Dynamics Benchmark** ([dataset page](https://www.cs.cmu.edu/~keystroke/), file `DSL-StrongPasswordData.csv`). 51 subjects typed the password `.tie5Roanl` followed by Return, 50 times per session over 8 sessions: 400 repetitions each.

Each row is one repetition: `subject`, `sessionIndex` (1–8), `rep` (1–50), then 31 timings in seconds:

- `H.<key>`: hold (dwell) time of a key, 11 columns
- `DD.<key1>.<key2>`: keydown-to-keydown time, 10 columns
- `UD.<key1>.<key2>`: keyup-to-keydown time, 10 columns; negative when keys overlap

**Fixed subject split (mandatory, so results are comparable).** Sort the 51 subject IDs ascending as strings and number them from 0. Subjects at positions where `position % 3 == 2` form the **evaluation set** (17 subjects); the other 34 are the **development set**. Evaluation subjects are unseen people: nothing about them may be used to train or tune the embedding.

The public data you acquire in Part 1 may be used to train the embedding. Report results with and without it. A negative result is fine; we care how you tested it.

## Part 1 — Acquire public keystroke data

CMU has only 51 people. Show that you can bring in more keystroke data from the public domain and turn raw events into features yourself.

1. **Find and fetch.** Collect public keystroke datasets that contain **raw key events** (key, press time, release time), not just precomputed features. Start with the Aalto 136M Keystrokes dataset (transcribed sentences, about 168k participants): it downloads by script, and its licence allows non-commercial research use with attribution, which we consider this unpaid exercise to be. We won't use your code, models or derived data. Then look for more, for example with Google Dataset Search, and tell us what you found and what you used. Not every dataset qualifies: KeyRecs has only precomputed features, and Buffalo and Clarkson II are available only on request by email, which can take days.
2. **Reproducible download.** A script that fetches the data and records file checksums, so we can rebuild your dataset from scratch. Don't commit the raw data itself.
3. **Parser.** Code that turns the raw events into one per-keystroke representation, e.g. a sequence of `(key, hold time, flight time)` records. CMU rows must convert into the same representation, so one encoder can read all sources.
4. **Data card.** One page per dataset you use: number of users and attempts per user, devices, how the text was produced (fixed password, transcribed sentences or free text), clock resolution, what you filtered out and why, and how it differs from CMU.

Raw public data is messy. Your parser must handle these cases, and your README must say what it does with each:

- Overlapping keys: a key goes down before the previous one comes up (negative flight time).
- Modifiers such as Shift: CMU counts Shift as part of the `R` keystroke, not as its own key.
- A press without a release, or a release without a press.
- Auto-repeat when a key is held down, and implausible timings (e.g. pauses of minutes).
- Missing key labels: some datasets record which key was pressed and others don't, or only for some users or rows. Decide whether to recover the keys (e.g. from keycodes) or work without them.

## Part 2 — Embedding

Train an encoder `f(attempt) -> R^d` on the **development subjects only**, such that attempts by the same person land close together and attempts by different people land far apart. You choose the architecture, loss and dimension `d`. Metric learning (triplet, contrastive, ArcFace-style) is the natural fit, but any approach you can defend is fine.

Things we expect you to deal with, and to explain how:

- **Few identities.** The development set has only 34 subjects (the 51 CMU subjects minus the 17 held out for evaluation), which is a small number for learning a general embedding. Augmentation, synthetic users, external data and regularisation are all on the table. Tell us what helped, what didn't, and how you know.
- **Robustness.** Part 1 data has missing and noisy timings, and production data will too. Show how your verifier degrades when timings are missing or noisy (for example, drop or perturb a fraction of the evaluation timings), and explain the result.
- **Model selection without leakage.** Tune on held-out *development* subjects, never on evaluation subjects.

Show some evidence that the embedding is doing its job beyond the final metrics, for example a plot of genuine vs impostor distances on held-out development subjects.

## Part 3 — Classifier

For each evaluation subject, build a verifier from their enrolment attempts that outputs a score (higher = more likely genuine). Pick one approach and justify it; doing both is a bonus.

- **One-class:** model only the subject's enrolment embeddings, e.g. distance to centroid, k-NN distance, one-class SVM, Gaussian density.
- **Two-class:** enrolment embeddings are positives, and negatives come from **development subjects or your Part 1 data** (a fixed background set). Using other evaluation subjects as negatives is leakage.

**Baseline (required).** Implement the scaled Manhattan detector on the raw 31 features: score = − sum over features of |x − mean| / mean absolute deviation, both computed from the subject's enrolment attempts. Killourhy & Maxion (DSN 2009) report about 9.6% EER for it under their protocol. Our protocol differs, so your number will too. It sets the bar your embedding has to beat.

## Part 4 — Evaluation

Everyone uses the same protocol and scorer so results are comparable, but we don't rank submissions by their numbers: we assess how well you understand and explain them. Run it twice: once with 200 enrolment attempts, once with only 10.

| Set | Whose attempts | Which attempts | Label |
| --- | --- | --- | --- |
| Enrolment, k = 200 | The evaluation subject | Sessions 1–4, all reps | used to build the template |
| Enrolment, k = 10 | The evaluation subject | Session 1, reps 1–10 | used to build the template |
| Genuine test | The same subject | Sessions 5–8, all 200 reps | 1 |
| Impostor test | The other 16 evaluation subjects | Sessions 5–8, reps 1–10 of each session: 40 each, 640 in total | 0 |

That makes 840 scores per subject and enrolment size, and 28,560 rows overall. Testing only on later sessions is deliberate: people's typing drifts over time, and random splits hide that.

**Metrics.** The positive class is *genuine*, and a higher score means more likely genuine. A threshold t accepts every attempt scoring at or above t.

```latex
\mathrm{TPR}(t) = \frac{\#\,\text{genuine accepted}}{\#\,\text{genuine}}, \quad \mathrm{FPR}(t) = \frac{\#\,\text{impostors accepted}}{\#\,\text{impostors}}, \quad \mathrm{TNR} = 1 - \mathrm{FPR}, \quad \mathrm{FNR} = 1 - \mathrm{TPR}
```

```latex
\mathrm{FPR@TPR95} = \min_t \ \mathrm{FPR}(t) \ \text{ s.t. } \ \mathrm{TPR}(t) \ge 0.95 \qquad \mathrm{FNR@TNR99} = \min_t \ \mathrm{FNR}(t) \ \text{ s.t. } \ \mathrm{TNR}(t) \ge 0.99
```

- **AUC:** ranking quality across all thresholds.
- **FPR @ TPR = 95%:** how many impostors get in when we commit to accepting 95% of real users. This is the usability-first operating point.
- **FNR @ TNR = 99%:** how many real users we block when we commit to stopping 99% of impostors. This is the security-first operating point.
- **EER:** reported for comparison with the literature only.

We compute each metric **pooled**, with one global threshold across all subjects as production would use; this is the primary number. We also compute it per subject, as the mean and the worst subject.

**Submit `scores.csv`** with one row per test attempt:

```csv
subject,enroll_k,attempt_subject,sessionIndex,rep,label,score
s004,200,s004,5,1,1,-3.21
s004,200,s008,5,1,0,-9.87
```

**Reference scorer.** We will run exactly this on your file; run it yourself before submitting (`python evaluate.py scores.csv`).

```python
import sys

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score, roc_curve

TPR_TARGET = 0.95  # usability budget: accept >= 95% of genuine attempts
TNR_TARGET = 0.99  # security budget: reject >= 99% of impostor attempts


def operating_points(y, s):
    fpr, tpr, _ = roc_curve(y, s)
    # FPR @ TPR: lowest FPR among thresholds that reach TPR >= target
    fpr_at_tpr = fpr[np.argmax(tpr >= TPR_TARGET)]
    # FNR @ TNR: lowest FNR among thresholds that keep TNR >= target
    fnr_at_tnr = 1 - tpr[fpr <= 1 - TNR_TARGET].max()
    # EER: point where FPR and FNR cross
    i = np.argmin(np.abs(fpr - (1 - tpr)))
    eer = (fpr[i] + 1 - tpr[i]) / 2
    return {"auc": roc_auc_score(y, s), "fpr@tpr0.95": fpr_at_tpr,
            "fnr@tnr0.99": fnr_at_tnr, "eer": eer}


def evaluate(df):
    rows = []
    for k, g in df.groupby("enroll_k"):
        pooled = operating_points(g.label.values, g.score.values)
        if pooled["auc"] < 0.5:
            print(f"WARNING k={k}: AUC {pooled['auc']:.3f} < 0.5 - is the score sign inverted? "
                  "Higher must mean more likely genuine.")
        per_subject = pd.DataFrame(
            [operating_points(h.label.values, h.score.values) for _, h in g.groupby("subject")])
        rows.append({"enroll_k": k, "view": "pooled (one global threshold)", **pooled})
        rows.append({"enroll_k": k, "view": "per-subject mean", **per_subject.mean().to_dict()})
        rows.append({"enroll_k": k, "view": "per-subject worst", **{
            c: (per_subject[c].min() if c == "auc" else per_subject[c].max()) for c in per_subject}})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    out = evaluate(pd.read_csv(sys.argv[1]))
    print(out.to_string(index=False, float_format=lambda v: f"{v:.4f}"))
```

**What to report.** For both the baseline and your model:

1. **The scorer's table**, with a 95% confidence interval for each pooled metric.
2. **Confidence intervals by bootstrapping subjects.** Resample the 17 evaluation subjects with replacement (17 out of 17; development subjects have no scores), many times (e.g. 1,000). Each drawn subject brings all 840 rows scored against their template: their 200 genuine attempts and the 640 impostor attempts. An impostor's attempts stay in even if that impostor isn't drawn as a subject.
3. **Per-subject results**, such as each evaluation subject's AUC or EER. Tell us what the hardest subjects have in common, and how that explains the width of your intervals.

## Part 5 — Path to production (written, no code)

In at most one page of your report, tell us how you would put your verifier into production. We don't need a model artefact or a service, just the plan and its trade-offs. Cover what you think matters most, for example:

- **Enrolment and templates:** how many attempts before a user is scored, what you store per user, and whether templates update over time.
- **Thresholds and calibration:** how you would choose the operating point with the fraud team, and keep scores comparable across users.
- **Serving:** where the model runs (browser, edge or backend), latency, and what happens when timings are missing.
- **Monitoring and retraining:** which signals tell you the model is drifting, and what triggers a retrain.
- **Risks:** replay and bot attacks, and handling keystroke timings as biometric personal data.

## Deliverables, rules and how we assess

**Send us a git repository (or zip) containing:**

- [ ] The download script, the parser with tests for its edge cases, and the data card
- [ ] Training and scoring code that reproduces your results with one command from a clean checkout (state Python version and runtime)
- [ ] `scores.csv` for the baseline and for your best model
- [ ] Results with and without the Part 1 data in training
- [ ] A report of at most 4 pages: approach, results table, what you tried that didn't work, what you would do with another two weeks, and your Part 5 production plan

**Rules**

- An evaluation subject's data may be used only to build that subject's own template, from their enrolment attempts. Nothing else about evaluation subjects may influence training, tuning, score normalisation or the choice of threshold; normalisation cohorts and background sets must come from development subjects or your Part 1 data. If you are unsure whether something counts, it probably does: say what you did.
- Any open-source library is fine. AI coding assistants are fine too; tell us where you used them, and be ready to explain every line in the follow-up interview.
- Don't spend much more than 8 hours of active work, and tell us roughly how long you spent. A clear, honest analysis of a simple model beats an over-tuned one. If you run out of time, tell us what is missing.

**How we assess**

| Area | Weight | What good looks like |
| --- | --- | --- |
| Evaluation rigour | 30% | Clean protocol, no leakage, confidence intervals, honest comparison with the baseline |
| Embedding and classifier | 25% | Choices that are justified and tested with ablations; a sensible argument for one-class vs two-class |
| Data acquisition and parsing | 20% | A well-chosen datasets fetched reproducibly; edge cases handled deliberately and tested |
| Communication | 20% | A report that makes clear what works, what doesn't, the error trade-off, and a credible path to production |
| Code quality | 5% | Reproducible, readable, appropriately tested |

You'll present your work to us in a 60-minute follow-up: 20 minutes on your approach, then questions. Questions about the brief: reply to the email that sent it.
