from FlagEmbedding import FlagModel
from pathlib import Path

def get_bge_model():
    model_path = Path(__file__).parent.parent / "models" / "bge-m3"
    return FlagModel(str(model_path), use_fp16=True, normalize_embeddings=True)
