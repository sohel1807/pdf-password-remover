
import io
from pathlib import Path

from fastapi import FastAPI, File, Form, UploadFile, HTTPException
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pypdf import PdfReader, PdfWriter
import pymupdf

app = FastAPI(title="PDF Password Remover")

BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR / "frontend"

MAX_FILE_SIZE = 25 * 1024 * 1024  # 25 MB

app.mount(
    "/static",
    StaticFiles(directory=str(FRONTEND_DIR)),
    name="static"
)


@app.get("/")
async def home():
    return FileResponse(FRONTEND_DIR / "index.html")



@app.post("/unlock")
async def unlock_pdf(
    file: UploadFile = File(...),
    password: str = Form(...)
):
    try:
        if not file.filename or not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Please upload a valid PDF file."
            )

        pdf_data = await file.read(MAX_FILE_SIZE + 1)

        if len(pdf_data) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="File size must be less than 25 MB."
            )

        doc = pymupdf.open(stream=pdf_data, filetype="pdf")

        if doc.needs_pass:
            if not doc.authenticate(password):
                doc.close()
                raise HTTPException(
                    status_code=401,
                    detail="Incorrect PDF password."
                )

        output_buffer = io.BytesIO()

        doc.save(
            output_buffer,
            encryption=pymupdf.PDF_ENCRYPT_NONE
        )

        output_buffer.seek(0)
        doc.close()

        original_name = Path(file.filename).stem
        output_filename = f"{original_name}_unlocked.pdf"

        return StreamingResponse(
            output_buffer,
            media_type="application/pdf",
            headers={
                "Content-Disposition": f'attachment; filename="{output_filename}"',
                "Content-Length": str(output_buffer.getbuffer().nbytes),
                "Cache-Control": "no-store"
            }
        )

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Unable to process PDF: {str(e)}"
        )

    finally:
        await file.close()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
