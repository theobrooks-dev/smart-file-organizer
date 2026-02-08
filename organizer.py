"""
Smart File Organizer
-------------------
Automatically sorts files into categorized folders based on file type.

Features:
- Rule-based file classification
- Automatic folder creation
- Duplicate filename handling
- Safety checks
- Summary reporting

Built as part of degree apprenticeship preparation projects.
"""


import os
import shutil

# ---------- File Type Rules ----------
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".doc", ".txt"],
    "Code": [".py", ".js", ".html", ".css"],
    "Archives": [".zip", ".rar"],
    "Data": [".csv", ".xlsx"]
}


# ---------- Category Detection ----------
def get_category(filename):
    ext = os.path.splitext(filename)[1].lower()

    for category, extensions in FILE_TYPES.items():
        if ext in extensions:
            return category

    return "Other"


# ---------- Ensure Folder Exists ----------
def ensure_folder(base, name):
    path = os.path.join(base, name)
    if not os.path.exists(path):
        os.makedirs(path)
    return path


# ---------- Main Program ----------
def organize_folder(folder_path):

    if not os.path.exists(folder_path):
        print("❌ Folder does not exist.")
        return

    files = os.listdir(folder_path)
    moved_count = 0

    for file in files:

        full_path = os.path.join(folder_path, file)

        # skip directories
        if not os.path.isfile(full_path):
            continue

        category = get_category(file)
        target_folder = ensure_folder(folder_path, category)

        base, ext = os.path.splitext(file)
        new_path = os.path.join(target_folder, file)

        # handle duplicates
        counter = 1
        while os.path.exists(new_path):
            new_path = os.path.join(
                target_folder,
                f"{base}_{counter}{ext}"
            )
            counter += 1

        print(f"Moving {file} → {category}")
        shutil.move(full_path, new_path)
        moved_count += 1
        print(f"Moved: {file} → {category}")

    print("\n✅ Done.")
    print(f"Total files organized: {moved_count}")


# ---------- Run ----------
folder = input("Enter folder path to organize: ")
organize_folder(folder)
