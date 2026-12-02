# Dataset and attribution

## Included dataset
- Name: `moon_1`
- Version: 1
- Export timestamp in README: 9 March 2024
- Image count stated in export README: 788
- Image size: 640×640
- Format: YOLO bounding-box annotations
- Classes: boulder, crater, shadow, slope
- License stated in export: Creative Commons Attribution 4.0 International (CC BY 4.0)

Dataset page: https://universe.roboflow.com/aditya-qenrs/moon_1/dataset/1

## Attribution
Dataset export provided by a Roboflow Universe user, workspace `aditya-qenrs`, project `moon_1`, version 1. Preserve the CC BY 4.0 attribution and license notice when redistributing the dataset.

## Export-documented preprocessing
The supplied Roboflow README states that images were auto-oriented and resized to 640×640 (stretch). It also documents augmentation used to create three versions of each source image, including horizontal/vertical flips, right-angle rotations, and brightness adjustments, with corresponding bounding-box transformations.

This describes the dataset export metadata; it does not establish that every separate script in `legacy_code/` was used to create the final export.

## Separate `testing.zip`
A separate archive named `testing.zip` was supplied during project review. It has a different class ordering and many images without label files. It is intentionally not merged into the included train/valid/test dataset. Do not treat it as the official held-out test split without a separate annotation audit and class-ID remapping.
