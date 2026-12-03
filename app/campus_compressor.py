import logging
import os
from typing import Optional

logger = logging.getLogger(__name__)

_MODEL_INSTANCE = None
_TOKENIZER_INSTANCE = None
_LOAD_FAILED = False

DEFAULT_MODEL_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "campus_compressor_model")
)


def get_campus_compressor(model_path: Optional[str] = None):
    """
    Lazy singleton loader for the local fine-tuned Campus-Compressor model.
    Loads once into memory on CPU and reuses across requests.
    """
    global _MODEL_INSTANCE, _TOKENIZER_INSTANCE, _LOAD_FAILED
    if _LOAD_FAILED:
        return None, None
    if _MODEL_INSTANCE is not None:
        return _MODEL_INSTANCE, _TOKENIZER_INSTANCE

    target_path = model_path or os.getenv("CAMPUS_COMPRESSOR_PATH", DEFAULT_MODEL_PATH)
    if not os.path.exists(target_path):
        logger.warning("Campus compressor model directory not found at: %s", target_path)
        _LOAD_FAILED = True
        return None, None

    try:
        import torch
        from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

        logger.info("Loading local Campus-Compressor model from: %s", target_path)
        tokenizer = AutoTokenizer.from_pretrained(target_path)
        model = AutoModelForSeq2SeqLM.from_pretrained(target_path)
        model.eval()

        _MODEL_INSTANCE = model
        _TOKENIZER_INSTANCE = tokenizer
        logger.info("Campus-Compressor model loaded successfully into memory.")
        return _MODEL_INSTANCE, _TOKENIZER_INSTANCE
    except Exception as e:
        logger.error("Failed to load Campus-Compressor model: %s", e)
        _LOAD_FAILED = True
        return None, None


def compress_with_local_model(text: str, max_length: int = 128) -> Optional[str]:
    """
    Compresses a student/faculty campus query using the local fine-tuned FLAN-T5 model.
    Returns the compressed string if successful and shorter, else None.
    """
    if not text or len(text.strip()) < 30:
        return None

    model, tokenizer = get_campus_compressor()
    if model is None or tokenizer is None:
        return None

    try:
        import torch

        input_prompt = "compress campus query: " + text.strip()
        inputs = tokenizer(input_prompt, return_tensors="pt")

        with torch.no_grad():
            outputs = model.generate(
                **inputs,
                max_length=max_length,
                num_beams=4,
                no_repeat_ngram_size=3,
                repetition_penalty=1.2,
                length_penalty=1.0,
                early_stopping=True,
            )

        compressed = tokenizer.decode(outputs[0], skip_special_tokens=True).strip()
        # Clean up any trailing punctuation artifacts
        compressed = compressed.rstrip(" ;,").strip()
        if compressed and not compressed.endswith((".", "!", "?")):
            compressed += "."

        if compressed and len(compressed) < len(text.strip()):
            return compressed
        return None
    except Exception as e:
        logger.warning("Error running local campus compressor inference: %s", e)
        return None
