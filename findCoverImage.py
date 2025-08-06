import re
import os
from typing import Optional

def findCoverImage(directory: str) -> Optional[str]:
    """
    Search for the cover image file (cover.jpg or cover.png) in the given directory using regex
    
    Args:
        directory (str): The directory path to search in
        
    Returns:
        Optional[str]: The full path to the cover image if found, None otherwise
    """
    
    # Regular expression pattern to match cover files ending with .jpg or .png
    coverExpression = re.compile(r'^cover\.(jpg|jpeg|png)$', re.IGNORECASE)
    
    for root, dirs, files in os.walk(directory):
        for file in files:
            if coverExpression.match(file):
                full_path = os.path.join(root, file)
                return full_path

    return None