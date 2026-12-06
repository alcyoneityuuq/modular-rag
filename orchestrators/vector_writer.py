from data_types import VectorWriterInput, VectorWriterOutput, VectorStoreWriterInput, VectorStoreWriterOutput
from components.vector_store_writer import write_vectors
from pathlib import Path


def vector_writer_input(input: VectorWriterInput) -> VectorWriterOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    vectorStoreWriterInput = VectorStoreWriterInput(
        database=input.database,
        embeddings=input.embeddings,
        chunks=input.chunks,
        logs=input.logs
    )
    readout = write_vectors(vectorStoreWriterInput)
    vectorWriterOutput = VectorWriterOutput(
        logs=readout.logs,
    )

    input.logs["type Call chain"] += vectorWriterOutput.__class__.__name__ + "——"
    return vectorWriterOutput