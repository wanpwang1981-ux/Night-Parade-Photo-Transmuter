import logging
from PIL import Image
import io
import torch
from ultralytics import YOLO

logger = logging.getLogger(__name__)

# Load the YOLOv8 model.
# We load it here so it's a global object and doesn't get reloaded on every API call.
# 'yolov8n.pt' is a small and fast model, good for general purpose use.
try:
    model = YOLO('yolov8n.pt')
    logger.info("YOLOv8 model loaded successfully.")
except Exception as e:
    logger.error(f"Error loading YOLOv8 model: {e}")
    model = None

def detect_people(image_bytes: bytes) -> list:
    """
    Detects people in an image using the YOLOv8 model.
    """
    if model is None:
        logger.error("YOLOv8 model is not available. Cannot perform detection.")
        return []

    logger.info("AI-CORE: Detecting people (YOLOv8).")

    try:
        # Convert image bytes to a PIL Image
        image = Image.open(io.BytesIO(image_bytes))
        # Ensure image is in RGB format, as some models don't handle RGBA
        if image.mode == 'RGBA':
            image = image.convert('RGB')

        # Perform object detection
        results = model(image)

        detections = []
        person_id_counter = 1

        # Process results
        for r in results:
            boxes = r.boxes
            for box in boxes:
                # The 'person' class in the COCO dataset is class 0
                if int(box.cls[0]) == 0:
                    # Get coordinates as integers
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    detection = {
                        "box": [x1, y1, x2, y2],
                        "id": person_id_counter,
                        "confidence": float(box.conf[0])
                    }
                    detections.append(detection)
                    person_id_counter += 1

        logger.info(f"Found {len(detections)} person(s) in the image.")
        return detections

    except Exception as e:
        logger.error(f"An error occurred during person detection: {e}")
        return []

def remove_people(image_bytes: bytes, detections: list) -> bytes:
    """
    Placeholder function for inpainting/removing people from an image.
    This would use a technique like content-aware fill.
    """
    logger.info(f"AI-CORE: Removing {len(detections)} detected people (stub).")
    # For now, just return the original image bytes
    return image_bytes

def generate_hyakki_prompts(detections: list) -> list:
    """
    Placeholder function to generate 'Hyakki Yagyō' style prompts for each detected person.
    This would involve another AI to analyze character features.
    """
    logger.info(f"AI-PROMPT: Generating {len(detections)} Hyakki Yagyō prompts (stub).")
    prompts = []
    for detection in detections:
        # Mock prompt generation
        prompt = f"A Japanese demon (Oni) with red skin and a club, in the style of Utagawa Kuniyoshi, replacing person {detection['id']}."
        prompts.append({"id": detection['id'], "prompt": prompt})
    return prompts

def regenerate_image(image_bytes_inpainted: bytes, prompts: list) -> bytes:
    """
    Placeholder function to regenerate the final image using the inpainted image and prompts.
    This would use a diffusion model like Stable Diffusion.
    """
    logger.info("AI-GEN: Regenerating final image with Hyakki Yagyō characters (stub).")
    # Return the inpainted image as a placeholder for the final generated image
    return image_bytes_inpainted