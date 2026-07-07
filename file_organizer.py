from pathlib import Path
import shutil


FILE_CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".xls", ".xlsx", ".ppt", ".pptx", ".csv"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".m4a"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".html", ".css", ".js", ".java", ".cpp", ".c"},
}


def get_category(file_path):
    """Return the category folder name for a file."""
    extension = file_path.suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def get_unique_destination(destination_folder, filename):
    """Avoid overwriting files by adding a number to duplicate names."""
    destination = destination_folder / filename

    if not destination.exists():
        return destination

    file_stem = destination.stem
    file_suffix = destination.suffix
    counter = 1

    while True:
        new_name = f"{file_stem}_{counter}{file_suffix}"
        new_destination = destination_folder / new_name

        if not new_destination.exists():
            return new_destination

        counter += 1


def organize_folder(folder_path):
    """Organize files in the selected folder by type."""
    folder = Path(folder_path).expanduser()

    if not folder.exists():
        print("Error: The folder path does not exist.")
        return

    if not folder.is_dir():
        print("Error: Please enter a valid folder path.")
        return

    moved_files = 0

    for item in folder.iterdir():
        if item.is_file():
            category = get_category(item)
            destination_folder = folder / category
            destination_folder.mkdir(exist_ok=True)

            destination = get_unique_destination(destination_folder, item.name)
            shutil.move(str(item), str(destination))
            moved_files += 1

    if moved_files == 0:
        print("No files were found to organize.")
    else:
        print(f"Organization complete. {moved_files} file(s) moved successfully.")


def main():
    print("File Organizer Tool")
    print("-------------------")
    folder_path = input("Enter the folder path to organize: ").strip()
    organize_folder(folder_path)


if __name__ == "__main__":
    main()
