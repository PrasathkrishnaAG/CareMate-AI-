import os
import json
from PIL import Image, ImageDraw

DATASET_DIR = os.path.dirname(os.path.abspath(__file__))
REF_IMG_DIR = os.path.join(DATASET_DIR, "reference_images")
os.makedirs(REF_IMG_DIR, exist_ok=True)

with open(os.path.join(DATASET_DIR, "reference_metadata.json"), "r") as f:
    refs = json.load(f)

for ref in refs:
    ref_id = ref["referenceId"]
    img_path = os.path.join(REF_IMG_DIR, f"{ref_id}.jpg")
    
    # Base skin tone
    img = Image.new("RGB", (256, 256), color=(220, 190, 170))
    draw = ImageDraw.Draw(img)
    
    # Render simulated wound pattern according to profile
    if "001" in ref_id: # Erythema
        draw.ellipse([80, 80, 176, 176], fill=(210, 90, 80), outline=(190, 70, 60))
    elif "002" in ref_id: # Superficial
        draw.ellipse([70, 70, 186, 186], fill=(180, 70, 70))
        draw.ellipse([95, 95, 161, 161], fill=(140, 40, 40))
    elif "003" in ref_id: # Deep Ulcer
        draw.ellipse([60, 60, 196, 196], fill=(160, 50, 50))
        draw.ellipse([85, 85, 171, 171], fill=(90, 20, 20))
    elif "004" in ref_id: # Callus
        draw.ellipse([75, 75, 181, 181], fill=(200, 160, 100), outline=(170, 120, 70))
        draw.line([90, 128, 166, 128], fill=(140, 60, 50), width=3)
    else: # Intact
        draw.rectangle([0, 0, 256, 256], fill=(230, 200, 180))
    
    img.save(img_path, quality=90)
    ref["imagePath"] = img_path

print(f"Successfully generated {len(refs)} reference images in {REF_IMG_DIR}")
