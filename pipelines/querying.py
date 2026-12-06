from orchestrators.generator import generate_answer
from orchestrators.embedder import embed_texts
from orchestrators.vector_reader import vector_reader_input
from data_types import (
    QueryingPipelineInput, QueryingPipelineOutput,
    GeneratorOrchestratorInput,
    EmbedderOrchestratorInput,
    VectorReaderInput
)
import time
from pathlib import Path
from datetime import datetime
import json

def query(input: QueryingPipelineInput) -> QueryingPipelineOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    embedder_input = EmbedderOrchestratorInput(chunks=[input.question], emb=input.emb, logs=input.logs)
    embedder_output = embed_texts(embedder_input)

    query_input = VectorReaderInput(
        embeddings=embedder_output.embeddings,
        logs=input.logs,
        database=input.database
    )
    query_output = vector_reader_input(query_input)

    generator_input = GeneratorOrchestratorInput(
        question=input.question,
        documents=query_output.documents,
        history=input.history,
        logs=input.logs
    )
    generator_output = generate_answer(generator_input)

    input.logs["log"] += (str(time.time()) +"问题："+ input.question + "向量库查询结果" + str(query_output.documents))

    queryingPipelineOutput = QueryingPipelineOutput(stream=generator_output.stream, logs=input.logs)


    input.logs["type Call chain"] +=  queryingPipelineOutput.__class__.__name__ + "——"


    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]


    log_dir = Path(__file__).parent.parent / "log"
    log_dir.mkdir(exist_ok=True)

    log_file = log_dir / "logs.txt"


    max_size = 10 * 1024 * 1024  # 10MB
    if log_file.exists() and log_file.stat().st_size > max_size:
        log_file.write_text("")  # 清空文件

    log_entry = f"[{timestamp}] {json.dumps(queryingPipelineOutput.logs, ensure_ascii=False)}\n"
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(log_entry)


    return queryingPipelineOutput
