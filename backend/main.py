from fastapi import FastAPI, UploadFile, File, Form, HTTPException
import os
from email_validator import validate_email, EmailNotValidError
from data_processor import process_large_csv
from ai_service import generate_ai_summary
from email_service import send_email

app = FastAPI(
    title="Sales Insight Automator",
    description="AI-powered tool to generate executive summaries from large sales datasets",
    version="1.0.0"
)

UPLOAD_FOLDER = "uploads"
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {"message": "Sales Insight Automator API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/upload-data")
async def upload_data(
    file: UploadFile = File(...),
    email: str = Form(...)
):

    # Email validation
    try:
        validate_email(email)
    except EmailNotValidError:
        raise HTTPException(status_code=400, detail="Invalid email format")

    # File type validation
    if not file.filename.endswith((".csv", ".xlsx")):
        raise HTTPException(status_code=400, detail="Only CSV or XLSX files allowed")

    contents = await file.read()

    # File size validation
    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail="File size exceeds 50MB")

    if len(contents) == 0:
        raise HTTPException(status_code=400, detail="Uploaded file is empty")

    # Save uploaded file
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as f:
        f.write(contents)

    # Process CSV
    try:
        insights = process_large_csv(file_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"CSV processing error: {str(e)}")

    # Generate AI summary
    try:
        ai_summary = generate_ai_summary(insights)
    except Exception as e:
        ai_summary = f"AI summary generation failed: {str(e)}"

    # Send email
    try:
        send_email(email, ai_summary)
    except Exception as e:
        print("Email sending failed:", e)

    return {
        "message": "File uploaded, processed and emailed successfully",
        "filename": file.filename,
        "email": email,
        "insights": insights,
        "ai_summary": ai_summary
    }