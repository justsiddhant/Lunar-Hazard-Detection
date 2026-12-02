# import os
# import cv2
# import xml.etree.ElementTree as ET
# import imgaug as ia
# from imgaug import augmenters as iaa

# # Set the paths to your original images, annotations, and the directory to save augmented data

# original_images_path = "PATH_TO_BE_CONFIGURED"
# original_annotations_path = "PATH_TO_BE_CONFIGURED"
# augmented_images_path = "PATH_TO_BE_CONFIGURED"
# augmented_annotations_path = "PATH_TO_BE_CONFIGURED"

# # Create augmentation sequence
# augmentation_seq = iaa.Sequential([
#     iaa.Fliplr(0.5),  # Horizontal flipping with a 50% chance
#     iaa.Affine(rotate=(-10, 10)),  # Rotation between -10 and 10 degrees
#     iaa.Multiply((0.8, 1.2))  # Random brightness multiplication factor between 0.8 and 1.2
# ])

# # Function to load an image from file
# def load_image(image_path):
#     image = cv2.imread(image_path)
#     return image

# # Function to save an image to file
# def save_image(image, save_path):
#     cv2.imwrite(save_path, image)

# # Function to load XML annotations
# def load_annotations(xml_path):
#     tree = ET.parse(xml_path)
#     root = tree.getroot()
#     annotations = []
#     for obj in root.findall("object"):
#         xmin = int(obj.find("bndbox/xmin").text)
#         ymin = int(obj.find("bndbox/ymin").text)
#         xmax = int(obj.find("bndbox/xmax").text)
#         ymax = int(obj.find("bndbox/ymax").text)
#         annotations.append(ia.BoundingBox(x1=xmin, y1=ymin, x2=xmax, y2=ymax))
#     return annotations

# # Function to save XML annotations
# def save_annotations(annotations, save_path,augmented_image_filename):
#     root = ET.Element("annotation")
    
#     folder_elem = ET.SubElement(root, "folder")
#     folder_elem.text = "a_img"
    
#     filename_elem = ET.SubElement(root, "filename")
#     image_filename=augmented_image_filename
#     filename_elem.text = image_filename
    
#     path_elem = ET.SubElement(root, "path")
#     path_elem.text = f"PATH_TO_BE_CONFIGURED"
    
#     source_elem = ET.SubElement(root, "source")
#     database_elem = ET.SubElement(source_elem, "database")
#     database_elem.text = "Unknown"
    
#     size_elem = ET.SubElement(root, "size")
#     width_elem = ET.SubElement(size_elem, "width")
#     width_elem.text = "512"
#     height_elem = ET.SubElement(size_elem, "height")
#     height_elem.text = "512"
#     depth_elem = ET.SubElement(size_elem, "depth")
#     depth_elem.text = "1"
    
#     segmented_elem = ET.SubElement(root, "segmented")
#     segmented_elem.text = "0"
#     for bbox in annotations:
#         obj = ET.SubElement(root, "object")
        
#         name_elem = ET.SubElement(obj, "name")
#         name_elem.text = "Crater"
        
#         pose_elem = ET.SubElement(obj, "pose")
#         pose_elem.text = "Unspecified"
        
#         truncated_elem = ET.SubElement(obj, "truncated")
#         truncated_elem.text = "0"
        
#         difficult_elem = ET.SubElement(obj, "difficult")
#         difficult_elem.text = "0"
        
#         bbox_elem = ET.SubElement(obj, "bndbox")
#         ET.SubElement(bbox_elem, "xmin").text = str(bbox.x1)
#         ET.SubElement(bbox_elem, "ymin").text = str(bbox.y1)
#         ET.SubElement(bbox_elem, "xmax").text = str(bbox.x2)
#         ET.SubElement(bbox_elem, "ymax").text = str(bbox.y2)
#     tree = ET.ElementTree(root)
#     tree.write(save_path)

# # Iterate over the original images and annotations
# for filename in os.listdir(original_images_path):
#     if filename.endswith(".jpg") or filename.endswith(".png"):  # Modify the extensions as per your image format
#         image_path = os.path.join(original_images_path, filename)
#         annotation_path = os.path.join(original_annotations_path, os.path.splitext(filename)[0] + ".xml")

#         image = load_image(image_path)
#         annotations = load_annotations(annotation_path)

#         # Apply augmentation to both image and annotations
#         augmented_image, augmented_bboxes = augmentation_seq(image=image, bounding_boxes=annotations)

#         # Generate new filenames for augmented image and annotation
#         new_filename = os.path.splitext(filename)[0] + "_augmented" + os.path.splitext(filename)[1]
#         augmented_image_path = os.path.join(augmented_images_path, new_filename)
#         augmented_annotation_path = os.path.join(augmented_annotations_path, os.path.splitext(filename)[0] + "_augmented.xml")

#         # Save augmented image
#         save_image(augmented_image, augmented_image_path)

#         # Update augmented bounding box coordinates
#         augmented_bboxes = [ia.BoundingBox(x1=bbox.x1, y1=bbox.y1, x2=bbox.x2, y2=bbox.y2) for bbox in augmented_bboxes]
#         augmented_image_filename = os.path.basename(augmented_image_path)
#         # Convert augmented bounding boxes to XML format with additional elements
#         augmented_annotations = []
#         for bbox in augmented_bboxes:
#             bbox_dict = {
#                 "xmin": bbox.x1,
#                 "ymin": bbox.y1,
#                 "xmax": bbox.x2,
#                 "ymax": bbox.y2,
#             }
#             augmented_annotations.append(bbox_dict)
#         # Save augmented annotations
#         save_annotations(augmented_bboxes, augmented_annotation_path,augmented_image_filename)
import os
import cv2
import xml.etree.ElementTree as ET
import imgaug as ia
from imgaug import augmenters as iaa
from imgaug.augmentables.bbs import BoundingBox, BoundingBoxesOnImage

# Set the paths to your original images, annotations, and the directory to save augmented data
original_images_path = "PATH_TO_BE_CONFIGURED"
original_annotations_path = "PATH_TO_BE_CONFIGURED"
augmented_images_path = "PATH_TO_BE_CONFIGURED"
augmented_annotations_path = "PATH_TO_BE_CONFIGURED"

# Create augmentation sequences for different types of annotations
augmentation_seqs = {
    "type1": iaa.Sequential([
        iaa.Fliplr(0.5),  # Horizontal flipping with a 50% chance
        iaa.Affine(rotate=(-10, 10))  # Rotation between -10 and 10 degrees
    ]),
    "type2": iaa.Sequential([
        iaa.GaussianBlur(sigma=(0, 1.0))  # Gaussian blur with sigma between 0 and 1.0
    ]),
    "type3": iaa.Sequential([
        iaa.Multiply((0.8, 1.2))  # Random brightness multiplication factor between 0.8 and 1.2
    ]),
    "type4": iaa.Sequential([
        iaa.ContrastNormalization(alpha=(0.8, 1.2))  # Random contrast normalization
    ]),
     "type5": iaa.Sequential([
        iaa.GaussianBlur(sigma=(0, 1.0)),  # Gaussian blur with sigma between 0 and 1.0
        iaa.ContrastNormalization(alpha=(0.8, 1.2))
    ]),
     "type6": iaa.Sequential([
        iaa.GaussianBlur(sigma=(0, 1.0)),iaa.Affine(rotate=(-10, 10))  # Gaussian blur with sigma between 0 and 1.0
    ]),
     "type7": iaa.Sequential([
        iaa.GaussianBlur(sigma=(0, 1.0)) ,iaa.Multiply((0.8, 1.2))  # Gaussian blur with sigma between 0 and 1.0
    ]),
     "type8": iaa.Sequential([
        iaa.GaussianBlur(sigma=(0, 1.0)) ,iaa.Flipud(0.3), # Gaussian blur with sigma between 0 and 1.0
    ]),
     "type9": iaa.Sequential([
        iaa.Flipud(0.3) # Gaussian blur with sigma between 0 and 1.0
    ]),
     "type10": iaa.Sequential([
        iaa.Fliplr(0),iaa.Multiply((0.8, 1.2)) # Gaussian blur with sigma between 0 and 1.0
    ]),
     "type11": iaa.Sequential([
        iaa.Fliplr(0) # Gaussian blur with sigma between 0 and 1.0
    ])

}

# Function to load an image from file
def load_image(image_path):
    image = cv2.imread(image_path)
    return image

# Function to save an image to file
def save_image(image, save_path):
    cv2.imwrite(save_path, image)

# Function to load XML annotations
def load_annotations(xml_path):
    tree = ET.parse(xml_path)
    root = tree.getroot()
    annotations = []
    for obj in root.findall("object"):
        xmin = int(float(obj.find("bndbox/xmin").text))
        ymin = int(float(obj.find("bndbox/ymin").text))
        xmax = int(float(obj.find("bndbox/xmax").text))
        ymax = int(float(obj.find("bndbox/ymax").text))
        annotations.append(BoundingBox(x1=xmin, y1=ymin, x2=xmax, y2=ymax))
    return annotations

# Function to save XML annotations
def save_annotations(annotations, save_path, augmented_image_filename):
    root = ET.Element("annotation")
    
    folder_elem = ET.SubElement(root, "folder")
    folder_elem.text = "a_img"
    
    filename_elem = ET.SubElement(root, "filename")
    filename_elem.text = augmented_image_filename
    
    path_elem = ET.SubElement(root, "path")
    path_elem.text = f"PATH_TO_BE_CONFIGURED"
    
    source_elem = ET.SubElement(root, "source")
    database_elem = ET.SubElement(source_elem, "database")
    database_elem.text = "Unknown"
    
    size_elem = ET.SubElement(root, "size")
    width_elem = ET.SubElement(size_elem, "width")
    width_elem.text = "512"
    height_elem = ET.SubElement(size_elem, "height")
    height_elem.text = "512"
    depth_elem = ET.SubElement(size_elem, "depth")
    depth_elem.text = "1"
    
    segmented_elem = ET.SubElement(root, "segmented")
    segmented_elem.text = "0"
    
    for bbox in annotations:
        obj = ET.SubElement(root, "object")
        
        name_elem = ET.SubElement(obj, "name")
        name_elem.text = "Crater"
        
        pose_elem = ET.SubElement(obj, "pose")
        pose_elem.text = "Unspecified"
        
        truncated_elem = ET.SubElement(obj, "truncated")
        truncated_elem.text = "0"
        
        difficult_elem = ET.SubElement(obj, "difficult")
        difficult_elem.text = "0"
        
        bbox_elem = ET.SubElement(obj, "bndbox")
        ET.SubElement(bbox_elem, "xmin").text = str(bbox.x1)
        ET.SubElement(bbox_elem, "ymin").text = str(bbox.y1)
        ET.SubElement(bbox_elem, "xmax").text = str(bbox.x2)
        ET.SubElement(bbox_elem, "ymax").text = str(bbox.y2)
    
    tree = ET.ElementTree(root)
    tree.write(save_path)

# Iterate over the original images and annotations
for filename in os.listdir(original_images_path):
    if filename.endswith(".jpg") or filename.endswith(".png"):
        image_path = os.path.join(original_images_path, filename)
        annotation_path = os.path.join(original_annotations_path, os.path.splitext(filename)[0] + ".xml")

        image = load_image(image_path)
        annotations = load_annotations(annotation_path)

        for annotation_type, augmentation_seq in augmentation_seqs.items():
            augmented_image = image.copy()
            augmented_annotations = annotations.copy()

            bboxes_on_image = BoundingBoxesOnImage(augmented_annotations, shape=augmented_image.shape)

            # Apply augmentation to image and annotations of the specific type
            augmented_image, augmented_bboxes_on_image = augmentation_seq(image=augmented_image, bounding_boxes=bboxes_on_image)

            # Generate new filenames for augmented image and annotation
            new_filename = os.path.splitext(filename)[0] + f"_augmented_{annotation_type}" + os.path.splitext(filename)[1]
            augmented_image_path = os.path.join(augmented_images_path, new_filename)
            augmented_annotation_path = os.path.join(augmented_annotations_path, os.path.splitext(filename)[0] + f"_augmented_{annotation_type}.xml")

            # Save augmented image
            save_image(augmented_image, augmented_image_path)

            # Convert augmented bounding boxes to XML format with additional elements
            augmented_bboxes = augmented_bboxes_on_image.remove_out_of_image().clip_out_of_image().bounding_boxes
            augmented_annotations = [BoundingBox(x1=bbox.x1, y1=bbox.y1, x2=bbox.x2, y2=bbox.y2) for bbox in augmented_bboxes]

            # Save augmented annotations
            save_annotations(augmented_annotations, augmented_annotation_path, new_filename)
