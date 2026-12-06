from data_types import VectorStoreReaderInput, VectorStoreReaderOutput
from pathlib import Path
from config import config

def read_vectors(input: VectorStoreReaderInput) -> VectorStoreReaderOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    n_results = config.getint("vector_store_reader", "n_results")

    results = input.database.query(
        query_embeddings=input.embeddings,
        n_results=n_results,
    )
    vectorStoreReaderOutput = VectorStoreReaderOutput(documents=results["documents"],logs=input.logs)

    input.logs["type Call chain"] += vectorStoreReaderOutput.__class__.__name__ + "——"
    return vectorStoreReaderOutput
