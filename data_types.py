from dataclasses import dataclass, field
from typing import Iterator, Any , Dict
from typing import Annotated, List
from fastapi import File, UploadFile


@dataclass
class PDFParserInput:
    file_contents: List[tuple[bytes, str]]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class PDFParserOutput:
    text: str
    metadata: dict
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class ChunkerInput:
    text: str
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class ChunkerOutput:
    chunks: List[str]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class EmbedderInput:
    chunks: List[str]
    emb: Any
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class EmbedderOutput:
    emb: Any
    embeddings: List[List[float]]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class VectorStoreWriterInput:
    embeddings: List[List[float]]
    database: Any
    chunks: List[str]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class VectorStoreWriterOutput:
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class VectorStoreReaderInput:
    database: Any
    embeddings: List[List[float]]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class VectorStoreReaderOutput:
    documents: List[List[str]]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class GeneratorInput:
    question: str
    documents: List[List[str]]
    history: List[dict]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class GeneratorOutput:
    stream: Iterator[str]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class DocumentLoaderInput:
    file_contents: List[tuple[bytes, str]]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class DocumentLoaderOutput:
    text: str
    metadata: dict
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class TextSplitterInput:
    text: str
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class TextSplitterOutput:
    chunks: List[str]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class EmbedderOrchestratorInput:
    emb : Any
    chunks: List[str]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class EmbedderOrchestratorOutput:
    embeddings: List[List[float]]
    logs: Dict[str, str] = field(default_factory=dict)


@dataclass
class VectorReaderInput:
    database: Any
    embeddings: List[List[float]]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class VectorReaderOutput:
    documents: List[List[str]]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class VectorWriterInput:
    database: Any
    embeddings: List[List[float]]
    chunks: List[str] = field(default_factory=list)
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class VectorWriterOutput:
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class GeneratorOrchestratorInput:
    question: str
    documents: List[List[str]]
    history: List[dict]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class GeneratorOrchestratorOutput:
    stream: Iterator[str]
    logs: Dict[str, str] = field(default_factory=dict)


@dataclass
class IndexingPipelineInput:
    emb: Any
    database : Any
    file_contents: List[tuple[bytes, str]]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class IndexingPipelineOutput:
    message: str
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class QueryingPipelineInput:
    emb : Any
    database : Any
    question: str
    history: List[dict]
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class QueryingPipelineOutput:
    stream: Iterator[str]
    logs: Dict[str, str] = field(default_factory=dict)


@dataclass
class SystemInfoInput:
    command: str  # 命令字符串
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class SystemInfoOutput:
    data: Dict[str, Any]  # 结构化数据
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class InstanceProviderInput:
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class InstanceProviderOutput:
    emb: Any
    database : Any
    logs: Dict[str, str] = field(default_factory=dict)


@dataclass
class ModelManagementInput:
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class ModelManagementOutput:
    emb: Any
    database: Any
    logs: Dict[str, str] = field(default_factory=dict)

@dataclass
class QueryRequestInput:
    question: str
    history: List[dict]

@dataclass
class QueryRequestOutput:
    response: Any

@dataclass
class IndexRequestInput:
    files: Annotated[List[UploadFile], File()]

@dataclass
class IndexRequestOutput:
    message: str

@dataclass
class SystemRequestInput:
    command: str

@dataclass
class SystemRequestOutput:
    data: Dict[str, Any]