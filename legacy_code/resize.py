from PIL import Image

def resize_image(input_path, output_path, new_width, new_height):
    # Open the image
    image = Image.open(input_path)

    # Resize the image
    resized_image = image.resize((new_width, new_height))

    # Save the resized image
    resized_image.save(output_path)

    print('Image resized and saved successfully!')

# Specify the input image path
input_path = 'PATH_TO_BE_CONFIGURED'

# Specify the output image path
output_path = 'PATH_TO_BE_CONFIGURED'

# Specify the desired width and height for the resized image
new_width = 2800
new_height = 2800

# Resize the image
resize_image(input_path, output_path, new_width, new_height)
