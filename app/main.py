from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from app.services import analyze_text

app = FastAPI(title="FastAPI File Upload Project")

@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI File Upload Project!"}

@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    """
    Приймає текстовий файл, обробляє його і повертає статистику.
    """
    content = await file.read()
    text = content.decode("utf-8", errors="ignore")
    stats = analyze_text(text)
    return JSONResponse(content=stats)
