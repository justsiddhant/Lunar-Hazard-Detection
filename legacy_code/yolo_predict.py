import torch
import torchvision.transforms as transforms
from PIL import Image
import numpy as np
def perform_yolov5_prediction(image_path, model_path, conf_threshold=0.3, iou_threshold=0.4):
    # Load the YOLOv5 model
    model = torch.hub.load('ultralytics/yolov5', 'custom', path=model_path)

    # Load and preprocess the image
    image = Image.open(image_path).convert('RGB')
    transform = transforms.Compose([
        transforms.Resize((512, 512)),
        transforms.ToTensor()
    ])
    image = transform(image).unsqueeze(0)

    # Perform prediction
    results = model(image)

    # Get the predicted bounding boxes
    boxes = results.xyxy[0].cpu().numpy()

    # Filter boxes based on confidence threshold
    filtered_boxes = boxes[boxes[:, 4] >= conf_threshold]

    # Apply non-maximum suppression (NMS)
    nms_boxes = non_max_suppression(filtered_boxes, iou_threshold)

    # Print the predicted boxes
    for box in nms_boxes:
        x_min, y_min, x_max, y_max, _ = box  # Ignore the last value (confidence score)
        print(f"Box: ({x_min}, {y_min}) - ({x_max}, {y_max})")

def non_max_suppression(boxes, iou_threshold):
    if len(boxes) == 0:
        return []

    # Sort the boxes by their confidence scores
    sorted_boxes = boxes[(-boxes[:, 4]).argsort()]

    keep_boxes = []
    while len(sorted_boxes) > 0:
        # Keep the box with the highest confidence score
        keep_boxes.append(sorted_boxes[0])

        # Compute IoU with other boxes
        ious = calculate_iou(keep_boxes[-1], sorted_boxes[1:])

        # Remove boxes with IoU greater than the threshold
        sorted_boxes = sorted_boxes[1:][ious < iou_threshold]

    return keep_boxes

def calculate_iou(box1, boxes):
    # Calculate the intersection coordinates
    x_min = np.maximum(box1[0], boxes[:, 0])
    y_min = np.maximum(box1[1], boxes[:, 1])
    x_max = np.minimum(box1[2], boxes[:, 2])
    y_max = np.minimum(box1[3], boxes[:, 3])

    # Calculate the areas of intersection and union
    intersection = np.maximum(0, x_max - x_min) * np.maximum(0, y_max - y_min)
    union = ((box1[2] - box1[0]) * (box1[3] - box1[1])) + ((boxes[:, 2] - boxes[:, 0]) * (boxes[:, 3] - boxes[:, 1])) - intersection

    # Calculate the IoU
    iou = intersection / union

    return iou
# Specify the path to the image you want to perform predictions on
image_path = 'PATH_TO_BE_CONFIGURED'

# Specify the path to the saved YOLOv5 model
model_path = 'PATH_TO_BE_CONFIGURED'
conf_threshold = 0.3
iou_threshold = 0.4
# Perform prediction using the YOLOv5 model
perform_yolov5_prediction(image_path, model_path)
