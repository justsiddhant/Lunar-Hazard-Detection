import os
import shutil

def copy_jpg_files(source_folder, destination_folder):
    # Create the destination folder if it doesn't exist
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    # Get a list of all files in the source folder
    file_list = os.listdir(source_folder)

    for file in file_list:
        if file.endswith('.jpg'):
            source_file = os.path.join(source_folder, file)
            destination_file = os.path.join(destination_folder, file)
            shutil.copy(source_file, destination_file)

    print('File copy complete!')

# Provide the source folder containing the .jpg files
source_folder = 'PATH_TO_BE_CONFIGURED'

# Provide the destination folder to copy the .jpg files
destination_folder = 'PATH_TO_BE_CONFIGURED'

# Copy the .jpg files from the source folder to the destination folder
copy_jpg_files(source_folder, destination_folder)
