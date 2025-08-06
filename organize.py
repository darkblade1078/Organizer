import sys
import os
from organizer import organize
from findCoverImage import findCoverImage


def main() -> None:
    """
    Main function to handle command line arguments and organize files
    
    Returns:
        None
    """

    if(len(sys.argv) < 2):
        print("Usage: python main.py <path to folder>")
        sys.exit(1)

    folderPath = sys.argv[1]

    if not os.path.exists(folderPath):
        print(f"Error: The folder '{folderPath}' does not exist.")
        sys.exit(1)

    coverImage = findCoverImage(folderPath)

    if not coverImage:
        print("Cover image not found in the specified directory.")
        sys.exit(1)

    print(f"Found cover image at: {coverImage}")
    
    # Organize the images
    success = organize(folderPath)
    if success:
        print("Organization completed successfully!")
    else:
        print("Organization failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()
    sys.exit(0)