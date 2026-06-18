import os
import shutil
from pathlib import Path

# =====================================================================
# CONFIGURATION LAYER: MAP EXTENSIONS TO TARGET FOLDERS
# =====================================================================

# A dictionary mapping file extensions to their designated directory names
TRACKED_EXTENSIONS = {
    # Documents
    '.pdf': 'Documents',
    '.docx': 'Documents',
    '.doc': 'Documents',
    '.txt': 'Documents',
    '.xlsx': 'Documents',
    '.pptx': 'Documents',
    
    # Images
    '.jpg': 'Images',
    '.jpeg': 'Images',
    '.png': 'Images',
    '.gif': 'Images',
    
    # Audio/Video
    '.mp4': 'Media',
    '.mp3': 'Media',
    '.mkv': 'Media',
    
    # Archives / Installers
    '.zip': 'Archives',
    '.tar': 'Archives',
    '.exe': 'Installers',
    '.msi': 'Installers'
}

# =====================================================================
# BUSINESS LOGIC LAYER: CORE SORTING ENGINE
# =====================================================================

def organize_folder(target_directory_path):
    """
    Scans the specified directory and automatically sorts files into
    subfolders based on their extensions.
    """
    # Convert the string path into a robust Path object
    directory = Path(target_directory_path)
    
    # Guard clause: Ensure the path provided actually exists and is a directory
    if not directory.exists() or not directory.is_dir():
        print(f"[ERROR] The path '{target_directory_path}' is invalid or does not exist.")
        return

    print(f"\nScanning directory: {directory.resolve()}")
    print("-" * 50)

    # Tracking counters for our final execution summary report
    moved_count = 0
    skipped_count = 0

    # Iterate through every item sitting directly inside the directory
    for item in directory.iterdir():
        
        # Defensive programming: Skip if the item is a folder itself
        if item.is_dir():
            continue

        # Extract the file extension in lowercase (e.g., '.PDF' becomes '.pdf')
        file_extension = item.suffix.lower()

        # Determine the target folder name using our mapping dictionary
        if file_extension in TRACKED_EXTENSIONS:
            folder_name = TRACKED_EXTENSIONS[file_extension]
        else:
            folder_name = 'Others'  # Fallback folder for unmapped file types

        # Define the absolute path for the destination folder
        destination_folder = directory / folder_name

        try:
            # 1. Create the destination folder if it doesn't already exist
            if not destination_folder.exists():
                destination_folder.mkdir()
                print(f"[CREATED] New directory: /{folder_name}")

            # 2. Define the exact path where the file will land
            destination_file_path = destination_folder / item.name

            # 3. Handle naming conflicts: If a file with the same name already exists
            if destination_file_path.exists():
                print(f"[SKIPPED] Naming conflict: '{item.name}' already exists in /{folder_name}")
                skipped_count += 1
                continue

            # 4. Safely move the file from source to destination
            shutil.move(str(item), str(destination_folder))
            print(f"[MOVED] {item.name} -> /{folder_name}")
            moved_count += 1

        except PermissionError:
            print(f"[PERMISSION DENIED] Cannot move '{item.name}'. Is it open in another program?")
            skipped_count += 1
        except Exception as error:
            print(f"[UNEXPECTED ERROR] Failed to move '{item.name}': {error}")
            skipped_count += 1

    # Print a professional metric summary of the script execution
    print("-" * 50)
    print(f"ORGANIZATION COMPLETE: {moved_count} files moved | {skipped_count} files skipped.")

# =====================================================================
# PRESENTATION LAYER: CLI INTERFACE
# =====================================================================

def main():
    """Manages user inputs and launches the organization engine."""
    print("========================================")
    print("     AUTOMATED BULK FILE ORGANIZER     ")
    print("========================================")
    print("This utility will sort files into cleanly categorized subfolders.")
    
    # Prompt the user for the target path
    user_path = input("\nEnter the full path of the folder to clean up: ").strip()
    
    if not user_path:
        print("[INVALID] Path cannot be empty.")
        return

    # Trigger the core processing logic
    organize_folder(user_path)

if __name__ == "__main__":
    main()