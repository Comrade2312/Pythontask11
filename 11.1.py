import os
from PIL import Image, ImageEnhance

if not os.path.exists("Фото"):
    os.mkdir("Фото")

for i, g, f in os.walk("."):
    for file in f:
        if file.endswith(".png"):
            img = Image.open(os.path.join(i, file))
            enhancer = ImageEnhance.Contrast(img)
            result = enhancer.enhance(1.5)
            result.save(f"Фото/new_{file}")
