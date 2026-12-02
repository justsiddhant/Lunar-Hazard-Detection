from PIL import Image

# Open the original image
original_image = Image.open('PATH_TO_BE_CONFIGURED')

# Define the size of each cropped image
crop_size = (512, 512)  # Specify the width and height of the cropped image

# Loop through the original image and create cropped images
for i in range(0, original_image.width, crop_size[0]):
    for j in range(0, original_image.height, crop_size[1]):
        # Define the region to crop
        left = i
        upper = j
        right = i + crop_size[0]
        lower = j + crop_size[1]

        # Crop the image
        cropped_image = original_image.crop((left, upper, right, lower))

        # Save the cropped image with a unique name
        cropped_image.save('PATH_TO_BE_CONFIGURED'.format(i, j))

