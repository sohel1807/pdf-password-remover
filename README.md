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
├── modal_app.py
├── requirements.txt
├── README.md
├── Frontend/
│   ├── index.html
│   ├── api-config.js
│   ├── build.js
│   ├── package.json
│   ├── script.js
│   ├── style.css
│   └── vercel.json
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

## Deploy

The backend runs on Modal and the static frontend runs on Vercel.

### Deploy the backend to Modal

1. Install and configure the Modal CLI:

   ```bash
   pip install modal
   modal setup
   ```

2. From the repository root, deploy the app:

   ```bash
   modal deploy modal_app.py
   ```

3. Copy the HTTPS app URL printed by Modal.

### Deploy the frontend to Vercel

1. Import the repository in Vercel and set **Root Directory** to `Frontend`.
2. Add the environment variable `MODAL_API_URL` with the HTTPS app URL from Modal (no path, for example `https://your-app.modal.run`).
3. Deploy. The included Vercel configuration builds the static site and embeds the backend URL.

The Modal API allows requests from Vercel-hosted domains. If you use a custom frontend domain, add its exact origin to `allow_origins` in `modal_app.py` and redeploy the backend.

## Notes

- Use this tool only with PDF files that you are authorized to unlock.
- PDF files are not written to disk or permanently stored by the application.
- Maximum upload size is 25 MB.
