# Autonomous Lunar Hazard Zone Detection for Safe Spacecraft Landing

A computer-vision project exploring the detection of lunar surface features that may be relevant to spacecraft landing-site assessment. The project focuses on four annotated object classes: **boulder, crater, shadow, and slope**.

> **Research / academic prototype only.** This repository does not establish flight readiness, autonomous landing capability, or safety certification. Object detections are visual predictions and must not be interpreted as a validated landing decision.

## Project overview

Lunar terrain contains surface features that can complicate landing operations. This project uses object-detection methods to identify selected terrain features in Chandrayaan-2 lunar imagery. The original project report describes a YOLO-based approach and reports a 30-epoch training run.

The repository preserves the available project materials, original training evidence, dataset export, prediction examples, and archived exploratory scripts. Some original training assets (especially the trained checkpoint and complete original environment/configuration) are not currently available, so the original experiment is **not fully reproducible from this repository alone**.

## Hazard classes

| Class ID | Class | Intended visual target |
|---:|---|---|
| 0 | boulder | Rock-like objects / boulder features |
| 1 | crater | Crater-like depressions |
| 2 | shadow | Shadow regions |
| 3 | slope | Sloped terrain features |

Class order is taken from the supplied Roboflow dataset `data.yaml`.

## Dataset

The included dataset is the Roboflow Universe export **moon_1, version 1**, exported on 9 March 2024. The export documentation states that it contains 788 images, resized to 640×640, with train/valid/test splits and YOLO-format labels.

- Dataset page: https://universe.roboflow.com/aditya-qenrs/moon_1/dataset/1
- Dataset license: **CC BY 4.0** (as stated in the supplied dataset export).
- Attribution: Roboflow Universe contributor / workspace `aditya-qenrs`, project `moon_1`, version 1.
- Dataset files are under [`data/moon_final_data/`](data/moon_final_data/).

The dataset export README describes preprocessing and augmentation already applied during dataset preparation. This repository does not claim that every exploratory augmentation script in `legacy_code/` was successfully used in the final training pipeline.

## Original reported training results

The original training-results screenshot supplied with the project shows the following values at epoch 30:

| Metric | Epoch 30 |
|---|---:|
| Precision (B) | 0.82417 |
| Recall (B) | 0.76836 |
| mAP@0.5 (B) | 0.81555 |
| mAP@0.5:0.95 (B) | 0.47186 |

These are transcribed from the original results screenshot in [`assets/training/original_training_results_epoch30.png`](assets/training/original_training_results_epoch30.png). The original written report separately states mAP@0.5 = 81.25%; the screenshot records 81.555%. Both are preserved as distinct historical records rather than silently reconciled.

The screenshot's metric naming includes `(B)` and `dfl_loss` columns. The written report describes YOLOv5, while the exact original code version/environment is not present. Therefore this repository reports the original project as a YOLO-based object-detection project and does not assert a precisely verified original framework version beyond what the report states.

## Visual examples

The [`assets/predictions/`](assets/predictions/) directory contains prediction screenshots supplied from the original project. These are qualitative examples, not a substitute for a held-out test evaluation. Some images show repeated detections or crowded/overlapping boxes; interpret them as illustrative outputs.

### Multi-class examples

![Multi-class lunar terrain detections](assets/predictions/prediction_multiclass.png)

![Additional lunar terrain detections](assets/predictions/prediction_multiclass_photo.jpg)

### Boulder / shadow examples

![Boulder and shadow prediction example](assets/predictions/prediction_boulder_shadow_1.png)

### Hazard / non-hazard comparison from the original presentation

![Hazard and non-hazard comparison](assets/predictions/hazard_vs_nonhazard_comparison.jpg)

The comparison is included as an illustration from the project material; it should not be interpreted as a validated safe/unsafe landing classifier.

## Repository structure

```text
.
├── README.md
├── data/
│   └── moon_final_data/
│       ├── data.yaml
│       ├── train/
│       ├── valid/
│       ├── test/
│       ├── README.dataset.txt
│       └── README.roboflow.txt
├── docs/
│   ├── PROJECT_DOCUMENTATION.md
│   ├── DATASET_AND_ATTRIBUTION.md
│   ├── EXPERIMENT_RESULTS.md
│   └── REPRODUCIBILITY_AND_LIMITATIONS.md
├── assets/
│   ├── predictions/
│   └── training/
├── legacy_code/
│   └── archived exploratory scripts
└── scripts/
    └── audit_yolo_dataset.py
```

## Code status

- `legacy_code/` contains scripts recovered from the supplied `codes.zip`. They are preserved as historical/exploratory material, not represented as a clean, end-to-end runnable pipeline.
- Some archived scripts contain incomplete logic, hard-coded assumptions, or experimental TensorFlow code unrelated to the final four-class YOLO detection workflow. Their original machine-specific paths have been replaced with `PATH_TO_BE_CONFIGURED`.
- `scripts/audit_yolo_dataset.py` is a small helper for inspecting numeric YOLO label files. It does not train a model.

## Quick start: inspect the dataset

Requires Python 3.9+ (standard library only for the audit script).

```bash
python scripts/audit_yolo_dataset.py data/moon_final_data
```

The supplied `data.yaml` uses paths relative to the dataset root. For training, install and use the specific YOLO implementation/version appropriate to your environment and verify its compatibility with your PyTorch version. The original trained checkpoint and exact original training command are not included.

## Limitations and future work

- Recover and archive the original trained checkpoint and exact training environment if available.
- Verify the original training framework/version and configuration.
- Audit all annotations and class balance, especially the shadow class.
- Evaluate using a clearly documented held-out test split and report per-class metrics.
- Review false positives, missed detections, and overlapping boxes.
- Validate any hazard-zone interpretation independently before making safety claims.

## Acknowledgements

- Chandrayaan-2 lunar imagery source as described in the original academic project report.
- Roboflow Universe dataset export: `aditya-qenrs/moon_1`, version 1, CC BY 4.0.
