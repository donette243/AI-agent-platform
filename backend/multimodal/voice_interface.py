from backend.multimodal.speech_to_text import transcribe_audio


def process_voice(file_path: str) -> str:
    return transcribe_audio(file_path)