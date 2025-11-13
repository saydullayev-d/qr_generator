from fastapi import FastAPI, HTTPException, Request
from app.models.qr_text import QrText
from app.services.generator import generate, delete_img
from fastapi.responses import FileResponse
from typing import List
import os
import json


app = FastAPI()

@app.get("/")
async def get_root():
    return("Server is working")

@app.post('/')
async def generate_code(qr_texts: List[QrText]):
    for qr_text in qr_texts:
        text = f"Наименование: {qr_text.name}\nМасса: {qr_text.weight}\nСостав: {qr_text.composition}\nДата: {qr_text.date}\nGUID: {qr_text.guid}"
        img_path = generate(text)
        if not os.path.exists(img_path):
            raise HTTPException(status_code=404, detail="File not found")
        # delete_img(img_path)
        return FileResponse(img_path)

