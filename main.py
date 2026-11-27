
import io
from pathlib import Path

from fastapi import FastAPI, File, Form, UploadFile, HTTPException
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pypdf import PdfReader, PdfWriter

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
        # Validate filename
        if not file.filename or not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Please upload a valid PDF file."
            )

        # Read uploaded file
        pdf_data = await file.read(MAX_FILE_SIZE + 1)

        if len(pdf_data) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="File size must be less than 25 MB."
            )

        if not pdf_data.startswith(b"%PDF-"):
            raise HTTPException(
                status_code=400,
                detail="Invalid PDF file."
            )

        # Open PDF
        input_buffer = io.BytesIO(pdf_data)
        reader = PdfReader(input_buffer, strict=False)

        # Check and decrypt PDF if encrypted
        if reader.is_encrypted:
            result = reader.decrypt(password)

            if not result:
                raise HTTPException(
                    status_code=401,
                    detail="Incorrect PDF password."
                )

        # Create unlocked PDF
        writer = PdfWriter()
        writer.append(reader)

        output_buffer = io.BytesIO()
        writer.write(output_buffer)
        output_buffer.seek(0)

        # Generate output filename
        original_name = Path(file.filename).stem
        output_filename = f"{original_name}_unlocked.pdf"

        return StreamingResponse(
            output_buffer,
            media_type="application/pdf",
            headers={
                "Content-Disposition": (
                    f'attachment; filename="{output_filename}"'
                ),
                "Content-Length": str(output_buffer.getbuffer().nbytes),
                "Cache-Control": "no-store"
            }
        )

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to process this PDF. Please check the file."
        )

    finally:
        await file.close()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
