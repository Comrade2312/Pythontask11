import os
from PIL import Image

if not os.path.exists("Фото 2"):
    os.mkdir("Фото 2")

for i, g, f in os.walk("."):
    for file in f:
        if file.endswith(".jpg") or file.endswith(".png"):
            image = Image.open(os.path.join(i, file))
            image.show()
            print("Файл:", file)
            print("Размер изображения равен: ", image.size)
            print("Формат изображения: ", image.format)
            print("Цветовая модель изображения: ", image.mode)
            image.save(f"Фото 2/new_{file}")
            break
