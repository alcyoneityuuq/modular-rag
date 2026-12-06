from data_types import VectorStoreWriterInput, VectorStoreWriterOutput
from pathlib import Path
import hashlib

def write_vectors(input: VectorStoreWriterInput) -> VectorStoreWriterOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    ids = [
        hashlib.md5(text.encode('utf-8')).hexdigest()
        for text in input.chunks
    ]
    input.database.add(
        ids=ids,
        embeddings=input.embeddings,
        documents=input.chunks,
    )
    vectorStoreWriterOutput = VectorStoreWriterOutput(logs=input.logs)

    input.logs["type Call chain"] += vectorStoreWriterOutput.__class__.__name__ + "——"
    return vectorStoreWriterOutput
