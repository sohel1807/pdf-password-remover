
const pdfFile = document.getElementById("pdfFile");
const uploadArea = document.getElementById("uploadArea");
const browseBtn = document.getElementById("browseBtn");

const fileInfo = document.getElementById("fileInfo");
const fileName = document.getElementById("fileName");
const fileSize = document.getElementById("fileSize");

const removeFile = document.getElementById("removeFile");
const password = document.getElementById("password");
const togglePassword = document.getElementById("togglePassword");

const unlockBtn = document.getElementById("unlockBtn");
const message = document.getElementById("message");
const loading = document.getElementById("loading");

const MAX_FILE_SIZE = 25 * 1024 * 1024;
const API_BASE_URL = (window.PDF_API_BASE_URL || "").replace(/\/+$/, "");

let selectedFile = null;


// Open file picker
browseBtn.addEventListener("click", () => {
    pdfFile.click();
});

uploadArea.addEventListener("click", (event) => {
    if (event.target.closest("button")) return;
    pdfFile.click();
});


// File selection
pdfFile.addEventListener("change", () => {
    if (pdfFile.files.length > 0) {
        handleFile(pdfFile.files[0]);
    }
});


// Drag and drop
uploadArea.addEventListener("dragover", (event) => {
    event.preventDefault();
    uploadArea.classList.add("dragover");
});

uploadArea.addEventListener("dragleave", () => {
    uploadArea.classList.remove("dragover");
});

uploadArea.addEventListener("drop", (event) => {
    event.preventDefault();

    uploadArea.classList.remove("dragover");

    const file = event.dataTransfer.files[0];

    if (file) {
        handleFile(file);
    }
});


// Validate and display file
function handleFile(file) {

    clearMessage();

    if (!file.name.toLowerCase().endsWith(".pdf")) {
        showMessage("Please select a PDF file.", "error");
        return;
    }

    if (file.size > MAX_FILE_SIZE) {
        showMessage("File size must be less than 25 MB.", "error");
        return;
    }

    if (file.size === 0) {
        showMessage("The selected file is empty.", "error");
        return;
    }

    selectedFile = file;

    fileName.textContent = file.name;
    fileSize.textContent = formatSize(file.size);

    fileInfo.classList.remove("hidden");
    uploadArea.classList.add("hidden");
}


// Format file size
function formatSize(bytes) {

    if (bytes < 1024 * 1024) {
        return (bytes / 1024).toFixed(2) + " KB";
    }

    return (bytes / (1024 * 1024)).toFixed(2) + " MB";
}


// Remove selected file
removeFile.addEventListener("click", () => {

    selectedFile = null;

    pdfFile.value = "";
    password.value = "";

    fileInfo.classList.add("hidden");
    uploadArea.classList.remove("hidden");

    clearMessage();
});


// Show / hide password
togglePassword.addEventListener("click", () => {

    if (password.type === "password") {
        password.type = "text";
        togglePassword.textContent = "Hide";
    } else {
        password.type = "password";
        togglePassword.textContent = "Show";
    }
});


// Unlock PDF
unlockBtn.addEventListener("click", async () => {

    clearMessage();

    if (!selectedFile) {
        showMessage("Please upload a PDF file first.", "error");
        return;
    }

    if (!password.value) {
        showMessage("Please enter the PDF password.", "error");
        password.focus();
        return;
    }

    const formData = new FormData();

    formData.append("file", selectedFile);
    formData.append("password", password.value);

    unlockBtn.disabled = true;
    loading.classList.remove("hidden");
    unlockBtn.textContent = "Processing...";

    try {

        const response = await fetch(`${API_BASE_URL}/unlock`, {
            method: "POST",
            body: formData
        });

        if (!response.ok) {

            const errorData = await response.json();

            throw new Error(
                errorData.detail || "Unable to unlock PDF."
            );
        }

        // Receive unlocked PDF
        const blob = await response.blob();

        // Extract output filename from response
        const disposition = response.headers.get(
            "Content-Disposition"
        );

        const match = disposition?.match(/filename="([^"]+)"/);

        const outputName = match
            ? match[1]
            : "unlocked.pdf";

        // Download PDF
        const url = window.URL.createObjectURL(blob);

        const link = document.createElement("a");

        link.href = url;
        link.download = outputName;

        document.body.appendChild(link);
        link.click();
        link.remove();

        window.URL.revokeObjectURL(url);

        showMessage(
            "PDF unlocked successfully! Your download has started.",
            "success"
        );

    } catch (error) {

        showMessage(error.message, "error");

    } finally {

        unlockBtn.disabled = false;
        loading.classList.add("hidden");
        unlockBtn.innerHTML = "🔓 Unlock PDF";
    }
});


// Show message
function showMessage(text, type) {

    message.textContent = text;
    message.className = "message " + type;
}


// Clear message
function clearMessage() {

    message.textContent = "";
    message.className = "message hidden";
}
