import os
import cv2
import xml.etree.ElementTree as ET
import numpy as np
import tensorflow as tf

def parse_xml(xml_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()

    labels = []
    for obj in root.findall('object'):
        label = obj.find('name').text
        bbox = obj.find('bndbox')
        xmin = float(bbox.find('xmin').text)
        ymin = float(bbox.find('ymin').text)
        xmax = float(bbox.find('xmax').text)
        ymax = float(bbox.find('ymax').text)
        labels.append((label, xmin, ymin, xmax, ymax))
    
    return labels

def load_data(directory):
    images = []
    labels = []

    for file in os.listdir(directory):
        if file.endswith('.jpg'):
            image_path = os.path.join(directory, file)
            label_path = os.path.join(directory, file.replace('.jpg', '.xml'))

            if os.path.isfile(label_path):
                image = cv2.imread(image_path)
                image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
                image = cv2.resize(image, (224, 224))
                images.append(image)

                label = parse_xml(label_path)
                labels.append(label)

    return images, labels

def preprocess_data(images, labels):
    preprocessed_images = []
    preprocessed_labels = []

    for image, label_list in zip(images, labels):
        preprocessed_image = image / 255.0
        preprocessed_label = []

        for obj in label_list:
            label_name = obj[0]
            xmin = obj[1]
            ymin = obj[2]
            xmax = obj[3]
            ymax = obj[4]

            preprocessed_label.append([label_name, xmin, ymin, xmax, ymax])

        preprocessed_images.append(preprocessed_image)
        preprocessed_labels.append(preprocessed_label)

    return preprocessed_images, preprocessed_labels

def create_model():
    model = tf.keras.applications.ResNet50(
        include_top=True,
        weights=None,
        input_tensor=tf.keras.layers.Input(shape=(224, 224, 3)),
        classes=1,
    )
    return model

# Set the path to your data directory
data_directory = 'PATH_TO_BE_CONFIGURED'

# Load and preprocess the data
images, labels = load_data(data_directory)
preprocessed_images, preprocessed_labels = preprocess_data(images, labels)

# Convert labels to a binary classification format
binary_labels = [1 if len(obj) > 0 else 0 for obj in preprocessed_labels]

# Create the model
model = create_model()

# Compile and train the model
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model.fit(np.array(preprocessed_images), np.array(binary_labels), epochs=10, batch_size=32)

# Save the trained model
model.save('predict_3.h5')
