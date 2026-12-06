from data_types import TextSplitterInput, TextSplitterOutput
from components.chunker import chunk_text
from data_types import ChunkerInput
from pathlib import Path

def split_text(input: TextSplitterInput) -> TextSplitterOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    chunker_input = ChunkerInput(
        text=input.text,
        logs=input.logs
    )
    chunker_output = chunk_text(chunker_input)
    textSplitterOutput = TextSplitterOutput(chunks=chunker_output.chunks,logs=input.logs)

    input.logs["type Call chain"] += textSplitterOutput.__class__.__name__ + "——"
    return textSplitterOutput
