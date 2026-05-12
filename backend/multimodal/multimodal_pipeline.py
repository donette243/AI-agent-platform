from backend.multimodal.voice_interface import process_voice
from backend.multimodal.image_analysis import analyze_image


def process_multimodal_input(text: str | None = None, audio_path: str | None = None, image_path: str | None = None) -> dict:
    return {
        "text": text,
        "audio_text": process_voice(audio_path) if audio_path else None,
        "image_text": analyze_image(image_path) if image_path else None,
    }