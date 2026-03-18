#!/usr/bin/env python3
"""
Image Background Remover - FastAPI Server

Usage:
    python app/api.py
    
API Endpoints:
    POST /remove - Upload image, get background-removed version
    GET /health - Health check
"""

from fastapi import FastAPI, File, UploadFile
from fastapi.responses import Response
from rembg import remove, new_session
import io

app = FastAPI(
    title="Image Background Remover API",
    description="AI-powered background removal service",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/remove")
async def remove_background(file: UploadFile = File(...)):
    """
    Remove background from uploaded image.
    
    Returns the processed image as PNG.
    """
    # Read uploaded file
    input_data = await file.read()
    
    # Create session with u2netp model
    session = new_session('u2netp')
    
    # Remove background
    output_data = remove(input_data, session=session)
    
    # Return as PNG
    return Response(
        content=output_data,
        media_type="image/png",
        headers={"Content-Disposition": "attachment; filename=removed.png"}
    )


@app.get("/")
def root():
    """API info."""
    return {
        "name": "Image Background Remover API",
        "version": "1.0.0",
        "endpoints": {
            "POST /remove": "Upload image to remove background",
            "GET /health": "Health check"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
