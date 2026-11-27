# PDF Password Remover

A simple web application for removing password protection from PDF files.
The application processes uploaded PDFs in memory and provides the unlocked
PDF as a download.

## Features

- PDF file upload and drag-and-drop
- Password visibility toggle
- 25 MB maximum file size
- Fast API backend with in-memory PDF processing
- Responsive web interface
- Automatic unlocked-PDF download

## Project Structure

```text
pdf-password-remover/
├── main.py
├── requirements.txt
├── README.md
├── Frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
└── venv/
```

## Requirements

- Python 3.9 or newer
- Windows, macOS, or Linux

## Installation

1. Open a terminal in the project directory.

2. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:

   **Windows**

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**

   ```bash
   source venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run the Application

Start the server with:

```bash
python main.py
```

Then open `http://127.0.0.1:8000` in a browser.

## Usage

1. Select or drag a PDF file into the upload area.
2. Enter the PDF password.
3. Click **Unlock PDF**.
4. The unlocked PDF downloads automatically.

## API

### Unlock a PDF

```text
POST /unlock
```

Multipart form fields:

| Field | Type | Description |
|---|---|---|
| `file` | PDF upload | The protected PDF file |
| `password` | Text | The PDF password |

## Notes

- Use this tool only with PDF files that you are authorized to unlock.
- PDF files are not written to disk or permanently stored by the application.
- Maximum upload size is 25 MB.
