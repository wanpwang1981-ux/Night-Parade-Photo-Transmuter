from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import logging
import os
from pathlib import Path

# --- Path Configuration ---
# Get the absolute path to the project root directory.
# This ensures that all paths are resolved correctly, regardless of the execution directory.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
LOGS_DIR = PROJECT_ROOT / "logs"
FRONTEND_DIR = PROJECT_ROOT / "frontend"

# --- Logging Configuration ---
LOGS_DIR.mkdir(exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    filename=LOGS_DIR / 'backend.log',
    filemode='a'
)
logger = logging.getLogger(__name__)

# Main app that will serve the frontend
app = FastAPI(title="Night Parade Photo Transmuter")

# Sub-app for the API to be mounted under /api
api_app = FastAPI(title="API")

@api_app.post("/transform-image/")
async def transform_image(file: UploadFile = File(...)):
    """
    Handles the full image transformation pipeline:
    1. Receives an image.
    2. Detects people in the image.
    3. Removes the detected people (inpainting).
    4. Generates 'Hyakki Yagyō' style prompts for each person.
    5. Regenerates the image with the 妖怪 characters.
    6. Returns the final image (currently returns metadata).
    """
    # Lazy import the pipeline to prevent model loading on startup
    from . import pipeline

    logger.info(f"Received file: {file.filename} for transformation.")
    image_bytes = await file.read()

    # 1. Detect people
    detections = pipeline.detect_people(image_bytes)
    logger.info(f"Workflow Step 1: People detection complete. Found {len(detections)} person(s).")

    # 2. Remove people (inpainting)
    inpainted_image_bytes = pipeline.remove_people(image_bytes, detections)
    logger.info("Workflow Step 2: People removal (inpainting) complete.")

    # 3. Generate prompts
    prompts = pipeline.generate_hyakki_prompts(detections)
    logger.info("Workflow Step 3: Prompt generation complete.")
    for p in prompts:
        logger.info(f"  - Prompt for ID {p['id']}: {p['prompt']}")

    # 4. Regenerate final image
    final_image_bytes = pipeline.regenerate_image(inpainted_image_bytes, prompts)
    logger.info("Workflow Step 4: Final image regeneration complete.")

    # For now, return a JSON response with the results of the pipeline.
    # In a real application, this might return the final image file.
    return JSONResponse(content={
        "filename": file.filename,
        "status": "processing_complete",
        "detections": detections,
        "prompts": prompts,
        "log_file": "logs/backend.log"
    }, status_code=200)

# Mount the API app under the /api path
app.mount("/api", api_app)

# Mount the static frontend files at the root.
app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="static")