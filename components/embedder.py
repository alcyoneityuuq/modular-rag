from pathlib import Path
from data_types import EmbedderInput, EmbedderOutput
from config import config

def encode_texts(input: EmbedderInput) -> EmbedderOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    batch_size = config.getint("embedder", "batch_size")
    embeddings = input.emb.encode(input.chunks, batch_size=batch_size).tolist()
    embedderOutput = EmbedderOutput(emb=input.emb,embeddings=embeddings, logs=input.logs)


    input.logs["type Call chain"] += embedderOutput.__class__.__name__ + "——"

    return embedderOutput
