
import os
import shutil
import re
from typing import List

def organize(folderPath: str) -> bool:
    """
    Organize files in the directory by renaming images sequentially and moving them to a new folder

    Args:
        folderPath (str): The path to the folder to organize

    Returns:
        bool: True if organization is successful, False otherwise
    """
    print(f"Organizing files in folder: {folderPath}")

    try:
        # Create the output folder named "pages"
        output_folder = os.path.join(folderPath, "pages")
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)
            print(f"Created output folder: {output_folder}")

        # Get all subdirectories and sort them (ch1, ch2, etc.)
        subdirs = []
        for item in os.listdir(folderPath):
            item_path = os.path.join(folderPath, item)
            if os.path.isdir(item_path) and item != "pages":
                subdirs.append(item)
        
        # Sort subdirectories naturally (ch1, ch2, ch10, etc.)
        subdirs.sort(key=lambda x: [int(text) if text.isdigit() else text.lower() for text in re.split('([0-9]+)', x)])
        print(f"Found subdirectories: {subdirs}")

        current_page = 1
        
        for subdir in subdirs:
            subdir_path = os.path.join(folderPath, subdir)
            print(f"\nProcessing folder: {subdir}")
            
            # Get all image files in the subdirectory
            image_files = []
            for file in os.listdir(subdir_path):
                if file.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')):
                    image_files.append(file)
            
            # Sort image files naturally
            image_files.sort(key=lambda x: [int(text) if text.isdigit() else text.lower() for text in re.split('([0-9]+)', x)])
            print(f"Found {len(image_files)} images in {subdir}")
            
            # Process each image file
            for image_file in image_files:
                old_path = os.path.join(subdir_path, image_file)
                
                # Get file extension
                _, ext = os.path.splitext(image_file)
                
                # Create new filename with current page number
                new_filename = f"{current_page}{ext}"
                new_path = os.path.join(output_folder, new_filename)
                
                # Move and rename the file
                shutil.move(old_path, new_path)
                print(f"Moved {image_file} -> {new_filename}")
                
                current_page += 1
            
            # Delete the now-empty subfolder
            try:
                shutil.rmtree(subdir_path)
                print(f"Deleted empty folder: {subdir}")
            except OSError as e:
                print(f"Warning: Could not delete folder {subdir}: {str(e)}")
        
        return True
        
    except Exception as e:
        print(f"Error during organization: {str(e)}")
        return False