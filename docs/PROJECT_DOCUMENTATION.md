# Project documentation

## Title
Autonomous Lunar Hazard Zone Detection for Safe Spacecraft Landing Using Deep Learning

## Abstract
This academic project explores deep-learning-based object detection on lunar surface imagery to identify terrain features that may be relevant to landing-site assessment. The four target classes in the supplied dataset are boulder, crater, shadow, and slope. The original report describes the use of YOLO-based object detection and lunar imagery associated with Chandrayaan-2.

## Problem context
A landing-site assessment system may need to identify terrain characteristics such as rocks, craters, shadows, and slopes. This project investigates whether object-detection methods can localize such features in image patches.

## Data and annotations
The supplied Roboflow export contains 788 images at 640×640 resolution and YOLO-format bounding-box annotations. The class order is boulder, crater, shadow, slope. See `DATASET_AND_ATTRIBUTION.md`.

## Method outline
1. Obtain lunar surface imagery and prepare image patches.
2. Annotate relevant terrain features with bounding boxes.
3. Use a YOLO object-detection workflow to learn class-specific detections.
4. Inspect validation metrics and qualitative predictions.
5. Discuss model limitations and further validation needs.

The original report describes 512×512 crops, while the recovered Roboflow export is 640×640. These are retained as separate historical descriptions; this repository uses the actual supplied export dimensions when describing the included dataset.

## Original reported outcome
The original training-results screenshot records epoch-30 precision 0.82417, recall 0.76836, mAP@0.5 0.81555, and mAP@0.5:0.95 0.47186. See `EXPERIMENT_RESULTS.md`.

## Scope
This is an academic prototype demonstrating image-based object detection. It is not a spacecraft guidance system, landing controller, or safety-certified hazard assessment system.
