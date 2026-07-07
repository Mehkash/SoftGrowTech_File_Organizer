const fileInput = document.getElementById("fileInput");
const summary = document.getElementById("summary");
const categoryList = document.getElementById("categoryList");

const categories = {
    Images: [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    Documents: [".pdf", ".doc", ".docx", ".txt", ".rtf", ".xls", ".xlsx", ".ppt", ".pptx", ".csv"],
    Videos: [".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv"],
    Audio: [".mp3", ".wav", ".aac", ".flac", ".m4a"],
    Archives: [".zip", ".rar", ".7z", ".tar", ".gz"],
    Code: [".py", ".html", ".css", ".js", ".java", ".cpp", ".c"],
};

function getExtension(filename) {
    const dotIndex = filename.lastIndexOf(".");
    return dotIndex === -1 ? "" : filename.slice(dotIndex).toLowerCase();
}

function getCategory(filename) {
    const extension = getExtension(filename);

    for (const [category, extensions] of Object.entries(categories)) {
        if (extensions.includes(extension)) {
            return category;
        }
    }

    return "Others";
}

function renderCategories(files) {
    const groupedFiles = {};

    Array.from(files).forEach((file) => {
        const category = getCategory(file.name);

        if (!groupedFiles[category]) {
            groupedFiles[category] = [];
        }

        groupedFiles[category].push(file.name);
    });

    categoryList.innerHTML = "";

    Object.entries(groupedFiles).forEach(([category, filenames]) => {
        const card = document.createElement("article");
        card.className = "category";

        const title = document.createElement("h2");
        title.textContent = category;

        const list = document.createElement("ul");

        filenames.forEach((filename) => {
            const item = document.createElement("li");
            item.textContent = filename;
            list.appendChild(item);
        });

        card.appendChild(title);
        card.appendChild(list);
        categoryList.appendChild(card);
    });
}

fileInput.addEventListener("change", () => {
    const files = fileInput.files;

    if (!files.length) {
        summary.textContent = "No files selected yet.";
        categoryList.innerHTML = "";
        return;
    }

    summary.textContent = `${files.length} file(s) selected for organization preview.`;
    renderCategories(files);
});
