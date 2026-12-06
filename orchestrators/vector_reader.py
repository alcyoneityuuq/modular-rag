from data_types import VectorReaderInput, VectorReaderOutput, VectorStoreReaderInput, VectorStoreReaderOutput
from components.vector_store_reader import read_vectors
from pathlib import Path

def vector_reader_input(input: VectorReaderInput) -> VectorReaderOutput:


    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    vectorStoreReaderInput = VectorStoreReaderInput(
        database=input.database,
        embeddings=input.embeddings,
        logs=input.logs
    )
    readout = read_vectors (vectorStoreReaderInput)
    vectorReaderOutput = VectorReaderOutput(
        documents=readout.documents,
        logs = readout.logs,
    )

    input.logs["type Call chain"] += vectorReaderOutput.__class__.__name__ + "——"
    return vectorReaderOutput