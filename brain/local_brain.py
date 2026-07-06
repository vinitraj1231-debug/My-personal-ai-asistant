import os
from typing import List, Dict, Any
try:
    from llama_cpp import Llama
except ImportError:
    Llama = None

class LocalBrain:
    def __init__(self, model_path: str = "brain/models/llama-3-8b.gguf"):
        self.model_path = model_path
        self.llm = None
        if Llama and os.path.exists(model_path):
            self.llm = Llama(model_path=model_path, n_ctx=4096)
        else:
            print(f"Warning: Model not found at {model_path} or llama-cpp not installed.")

    def generate(self, prompt: str, max_tokens: int = 512) -> str:
        if not self.llm:
            return "Local Brain Error: LLM not initialized or model missing."

        output = self.llm(
            f"Q: {prompt} A: ",
            max_tokens=max_tokens,
            stop=["Q:", "\n"],
            echo=False
        )
        return output["choices"][0]["text"]

    def analyze_image(self, image_path: str):
        """Advanced placeholder for vision analysis using OpenCV."""
        import cv2
        import numpy as np

        if not os.path.exists(image_path):
            return "Error: Image not found."

        img = cv2.imread(image_path)
        if img is None:
            return "Error: Failed to load image."

        # Perform basic processing
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        height, width = gray.shape

        return f"Image analyzed: {width}x{height} resolution. Basic grayscale conversion successful."
