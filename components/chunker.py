import re
from data_types import ChunkerInput, ChunkerOutput
from config import config
from pathlib import Path

def _filter_text(text: str) -> str:
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'\n\s*\n\s*\n+', '\n\n', text)
    text = re.sub(r'[\x00-\x08\x0b-\x0c\x0e-\x1f\x7f]', '', text)
    text = text.strip()

    return text


def _fixed_length_chunk(text: str, chunk_size: int, overlap: int, min_chunk_size: int) -> list:
    chunks = []
    start = 0
    text_len = len(text)
    stride = chunk_size - overlap

    while start < text_len:
        end = min(start + chunk_size, text_len)
        chunk = text[start:end].strip()

        if len(chunk) >= min_chunk_size:
            chunks.append(chunk)

        if end >= text_len:
            break

        start += stride

    return chunks


def _semantic_unit_chunk(text: str, separators: list, min_chunk_size: int, max_chunk_size: int) -> list:
    chunks = []

    pattern = '|'.join(re.escape(sep) for sep in separators)

    units = re.split(f'({pattern})', text)

    current_chunk = ""

    for i, unit in enumerate(units):
        if unit in separators:
            current_chunk += unit
            if len(current_chunk.strip()) >= min_chunk_size:
                chunks.append(current_chunk.strip())
                current_chunk = ""
        else:
            if len(current_chunk) + len(unit) <= max_chunk_size:
                current_chunk += unit
            else:
                if len(current_chunk.strip()) >= min_chunk_size:
                    chunks.append(current_chunk.strip())
                current_chunk = unit

    if len(current_chunk.strip()) >= min_chunk_size:
        chunks.append(current_chunk.strip())

    return chunks


def _sliding_window_chunk(text: str, chunk_size: int, overlap: int, min_chunk_size: int) -> list:
    chunks = []
    start = 0
    text_len = len(text)
    stride = chunk_size - overlap

    while start < text_len:
        end = min(start + chunk_size, text_len)
        chunk = text[start:end].strip()

        if len(chunk) >= min_chunk_size:
            chunks.append(chunk)

        if end >= text_len:
            break

        start += stride

    return chunks


def chunk_text(input: ChunkerInput) -> ChunkerOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    strategy = config.get("chunker", "chunking_strategy", fallback="fixed_length")
    chunk_size = config.getint("chunker", "chunk_size", fallback=512)
    overlap = config.getint("chunker", "overlap", fallback=100)
    min_chunk_size = config.getint("chunker", "min_chunk_size", fallback=50)
    max_chunk_size = config.getint("chunker", "max_chunk_size", fallback=1024)
    separator_str = config.get("chunker", "separator", fallback="。|！|？|\\n\\n")


    separators = [s.strip() for s in separator_str.split('|')]

    filtered_text = _filter_text(input.text)

    if strategy == "fixed_length":
        chunks = _fixed_length_chunk(filtered_text, chunk_size, overlap, min_chunk_size)
    elif strategy == "semantic_unit":
        chunks = _semantic_unit_chunk(filtered_text, separators, min_chunk_size, max_chunk_size)
    elif strategy == "sliding_window":
        chunks = _sliding_window_chunk(filtered_text, chunk_size, overlap, min_chunk_size)
    else:
        chunks = _fixed_length_chunk(filtered_text, chunk_size, overlap, min_chunk_size)
    chunkerOutput = ChunkerOutput(chunks=chunks,logs=input.logs)

    input.logs["type Call chain"] += chunkerOutput.__class__.__name__ + "——"
    return chunkerOutput
