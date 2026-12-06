from data_types import EmbedderOrchestratorInput, EmbedderOrchestratorOutput
from components.embedder import encode_texts
from data_types import EmbedderInput
from pathlib import Path

def embed_texts(input: EmbedderOrchestratorInput) -> EmbedderOrchestratorOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    embedder_input = EmbedderInput(chunks=input.chunks, emb=input.emb,logs=input.logs)
    embedder_output = encode_texts(embedder_input)

    embedderOrchestratorOutput = EmbedderOrchestratorOutput(embeddings=embedder_output.embeddings,logs=input.logs)

    input.logs["type Call chain"] += embedderOrchestratorOutput.__class__.__name__ + "——"
    return embedderOrchestratorOutput
