# Original experiment results

## Source
Values below are transcribed from the supplied original training-results screenshot, final row (epoch 30). The screenshot is stored at `../assets/training/original_training_results_epoch30.png`.

| Metric | Value |
|---|---:|
| Epoch | 30 |
| Precision (B) | 0.82417 |
| Recall (B) | 0.76836 |
| mAP@0.5 (B) | 0.81555 |
| mAP@0.5:0.95 (B) | 0.47186 |
| Train box loss | 1.0446 |
| Train cls loss | 0.6117 |
| Train DFL loss | 0.99166 |
| Validation box loss | 1.6433 |
| Validation cls loss | 0.96266 |
| Validation DFL loss | 1.2889 |

## Discrepancy with written report
The supplied academic report states mAP@0.5 = 81.25%. The original screenshot's epoch-30 value is 0.81555 (81.555%). This repository preserves both values with their source context and uses the screenshot value when quoting the final-row table. The discrepancy is not resolved because the underlying original `results.csv` / checkpoint was not available.

## Scope and interpretation
These are original-run validation metrics as represented by the screenshot. They are not metrics from the later Kaggle reproduction experiment. They do not establish held-out test performance or deployment readiness.
