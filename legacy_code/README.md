# Archived exploratory code

These scripts were recovered from the supplied `codes.zip`. They are included for provenance and transparency, not as a supported, reproducible training pipeline.

Important caveats:
- Several scripts use hard-coded paths; those user-specific absolute paths were replaced with `PATH_TO_BE_CONFIGURED`.
- `pascal2yolo1.py` assigns class ID `0` to every object, so it must not be used for a multi-class conversion without correction.
- `augumentation.py` is exploratory and its original annotation handling should be audited before use.
- `predict_3.py` and `testing.py` are TensorFlow/ResNet50 experiments and do not implement the four-class YOLO bounding-box detector described in the main project.
- `yolo_predict.py` references an external YOLOv5 model path and includes custom post-processing; it is not guaranteed to run as-is.

Review and validate any script before execution. Do not treat these files as proof that each operation was part of the final model-training run.
