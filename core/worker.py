import numpy as np

class ModelWorker:
    def __init__(self, model_path: str):
        self.model_path = model_path
        self.is_loaded = False
        self._load_model()

    def _load_model(self):
        # Boilerplate for loading a serialized model (e.g., PyTorch .pt)
        print(f"Loading model weights from {self.model_path} into memory...")
        self.is_loaded = True

    def predict_batch(self, tensor_batch: np.ndarray) -> np.ndarray:
        if not self.is_loaded:
            raise RuntimeError("Model is not loaded.")
        # Mock inference logic
        return np.random.rand(tensor_batch.shape[0], 1)
