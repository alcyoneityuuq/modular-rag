from orchestrators.document_loader import load_document
from orchestrators.text_splitter import split_text
from orchestrators.embedder import embed_texts
from orchestrators.vector_writer import vector_writer_input
from data_types import (
    IndexingPipelineInput, IndexingPipelineOutput,
    DocumentLoaderInput, TextSplitterInput,
    EmbedderOrchestratorInput,
    VectorWriterInput
)
from pathlib import Path
from datetime import datetime
import json

def index_documents(input: IndexingPipelineInput) -> IndexingPipelineOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    loader_input = DocumentLoaderInput(file_contents=input.file_contents,logs=input.logs)
    loader_output = load_document(loader_input)

    splitter_input = TextSplitterInput(text=loader_output.text,logs=loader_output.logs)
    splitter_output = split_text(splitter_input)

    embedder_input = EmbedderOrchestratorInput(chunks=splitter_output.chunks,logs=splitter_output.logs, emb=input.emb)
    embedder_output = embed_texts(embedder_input)

    store_input = VectorWriterInput(
        database = input.database,
        chunks=splitter_output.chunks,
        embeddings=embedder_output.embeddings,
        logs=embedder_output.logs
    )
    store_output = vector_writer_input(store_input)

    indexingPipelineOutput = IndexingPipelineOutput(
        message=f"处理完成",
        logs=store_output.logs
    )

    input.logs["type Call chain"] += indexingPipelineOutput.__class__.__name__ + "——"

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]

    log_dir = Path(__file__).parent.parent / "log"
    log_dir.mkdir(exist_ok=True)

    log_file = log_dir / "logs.txt"

    max_size = 10 * 1024 * 1024  # 10MB
    if log_file.exists() and log_file.stat().st_size > max_size:
        log_file.write_text("")  # 清空文件

    log_entry = f"[{timestamp}] {json.dumps(indexingPipelineOutput.logs, ensure_ascii=False)}\n"
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(log_entry)

    return indexingPipelineOutput