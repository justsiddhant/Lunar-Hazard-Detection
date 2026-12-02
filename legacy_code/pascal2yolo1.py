import os
import xml.etree.ElementTree as ET

def convert_pascal_voc_to_yolo(xml_file, image_width, image_height):
    tree = ET.parse(xml_file)
    root = tree.getroot()

    yolo_annotations = []

    for obj in root.findall('object'):
        class_name = obj.find('name').text
        bbox = obj.find('bndbox')
        xmin = float(bbox.find('xmin').text)
        ymin = float(bbox.find('ymin').text)
        xmax = float(bbox.find('xmax').text)
        ymax = float(bbox.find('ymax').text)

        # Calculate YOLO coordinates
        x = str((xmin + xmax) / (2 * image_width))
        y = str((ymin + ymax) / (2 * image_height))
        w = str((xmax - xmin) / image_width)
        h = str((ymax - ymin) / image_height)

        yolo_annotation = f"0 {x} {y} {w} {h}"
        yolo_annotations.append(yolo_annotation)

    return yolo_annotations


def pascal_voc_to_yolo(input_dir, output_dir, image_width, image_height):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    xml_files = [f for f in os.listdir(input_dir) if f.endswith('.xml')]

    for xml_file in xml_files:
        xml_path = os.path.join(input_dir, xml_file)
        txt_file = os.path.splitext(xml_file)[0] + '.txt'
        txt_path = os.path.join(output_dir, txt_file)

        annotations = convert_pascal_voc_to_yolo(xml_path, image_width, image_height)

        with open(txt_path, 'w') as f:
            for annotation in annotations:
                f.write(annotation + '\n')

    print('Conversion complete!')


# Provide the input directory containing Pascal VOC annotations
input_dir = 'PATH_TO_BE_CONFIGURED'

# Provide the output directory where YOLO annotations will be saved
output_dir = 'PATH_TO_BE_CONFIGURED'

# Specify the width and height of the images
image_width = 512
image_height = 512

# Convert Pascal VOC annotations to YOLO annotations
pascal_voc_to_yolo(input_dir, output_dir, image_width, image_height)
