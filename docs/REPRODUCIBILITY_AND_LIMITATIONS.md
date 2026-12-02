# Reproducibility and limitations

## Missing original artifacts
At the time this repository was assembled, the original trained checkpoint (`best.pt` / `last.pt`), original complete training script, exact dependency lockfile, and original raw results CSV were not available. The original report and results screenshot are preserved as evidence, but the original experiment cannot be exactly rerun from the materials currently included.

## Framework/version uncertainty
The original report describes YOLOv5. However, the screenshot uses metric names such as `metrics/precision(B)`, `metrics/mAP50(B)`, and `train/dfl_loss`, which resemble newer Ultralytics output conventions. The exact original training framework/version is therefore not independently verified. Do not state a precise version unless additional original files confirm it.

## Separate reproduction attempt
A later Kaggle reproduction attempt used YOLOv5 v7.0, `yolov5s.pt`, 640-pixel images, 30 epochs, batch size 16, and a Tesla T4 GPU. It produced lower validation metrics and compatibility issues around PyTorch checkpoint loading. That run is not presented as the original experiment and is not used for the headline metrics in this repository.

## Safety and scientific limitations
- The project is a research prototype, not a flight-qualified system.
- The available screenshots are qualitative examples and may include false positives or overlapping detections.
- The included dataset is class-imbalanced, particularly for shadow annotations.
- No independent landing-safety validation is provided.
- A detection box alone does not establish whether a region is safe or unsafe to land on.
