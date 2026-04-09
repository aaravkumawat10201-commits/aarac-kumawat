import os
import shutil

# Define the folder you want to clean up
# For Windows, it usually looks like: "C:/Users/YourName/Downloads"
target_dir = os.path.expanduser("~/Downloads")

# Dictionary of file categories and their extensions
file_categories = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Code": [".py", ".html", ".css", ".js", ".cpp"],
    "Archives": [".zip", ".rar", ".7z"]
}

def organize_folder():
    if not os.path.exists(target_dir):
        print("Folder not found!")
        return

    for filename in os.listdir(target_dir):
        file_path = os.path.join(target_dir, filename)

        # Skip if it's a folder
        if os.path.isdir(file_path):
            continue

        # Get file extension
        _, extension = os.path.splitext(filename)

        # Find the category for the extension
        for category, extensions in file_categories.items():
            if extension.lower() in extensions:
                category_path = os.path.join(target_dir, category)
                
                # Create category folder if it doesn't exist
                if not os.path.exists(category_path):
                    os.makedirs(category_path)

                # Move the file
                shutil.move(file_path, os.path.join(category_path, filename))
                print(f"Moved: {filename} -> {category}")

if __name__ == "__main__":
    print("Starting cleanup...")
    organize_folder()
    print("Cleanup complete!")
