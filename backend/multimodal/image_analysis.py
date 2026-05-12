from PIL import Image

def analyze_image(image_path: str) -> str:
    try:
        image = Image.open(image_path)

        width, height = image.size

        return f"Я получил изображение определенного размера{width}x{height} pixels"

    except Exception:
        return "Невозможно проанализировать изображение"