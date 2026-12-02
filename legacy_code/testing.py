import os
import cv2
import numpy as np
import tensorflow as tf

def preprocess_image(image):
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    image = cv2.resize(image, (224, 224))
    image = image / 255.0
    return image

def load_model(model_path):
    model = tf.keras.models.load_model(model_path)
    return model

def predict_bounding_boxes(model, image_directory, threshold=0.5):
    images = []
    image_paths = []

    # Load images from the directory
    for file in os.listdir(image_directory):
        if file.endswith('.jpg'):
            image_path = os.path.join(image_directory, file)
            image = cv2.imread(image_path)
            images.append(image)
            image_paths.append(image_path)

    # Preprocess the images
    preprocessed_images = [preprocess_image(image) for image in images]

    # Make predictions
    predictions = model.predict(np.array(preprocessed_images))

    # Post-process the predictions
    for i, prediction in enumerate(predictions):
        if prediction > threshold:
            image_path = image_paths[i]
            image = images[i]

            # Display or process the image with bounding box as desired
            # Draw bounding box on the image
            cv2.rectangle(image, (0, 0), (image.shape[1], image.shape[0]), (0, 255, 0), 2)

            # Show the image with the bounding box
            cv2.imshow('Image with Bounding Box', image)
            cv2.waitKey(0)

# Set the path to your data directory and model
data_directory = 'PATH_TO_BE_CONFIGURED'
model_path = 'PATH_TO_BE_CONFIGURED'

# Load the model
model = load_model(model_path)

# Predict bounding boxes on unlabeled images in the data directory
predict_bounding_boxes(model, data_directory)
