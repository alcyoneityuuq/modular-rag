
# Pipelines Layer (Top-Level Process Layer)

 The pipelines layer is the top-level process layer of the system, responsible for combining multiple orchestrators to build a complete business process. It does not contain actual business logic itself, but is only responsible for calling the orchestrators in the middle layer and passing data.

 ---

## indexing_pipeline.py

### Functional Overview
Receives the list of uploaded files and the model instance, sequentially calls the document loading, text splitting, vector encoding, and vector storage orchestrators, and indexes the document content into the vector database.

 ### Input Data Types
```python
@dataclass
class IndexingPipelineInput:
emb: Any # Embedding model instance
database: Any # Vector database instance
file_contents: List[tuple[bytes, str]] # List of files, each element is (file byte content, file name)
logs: Dict[str, str] = field(default_factory=dict)
```

### Output Data Type
```python
@dataclass
class IndexingPipelineOutput:
message: str # Processing completion message
logs: Dict[str, str] = field(default_factory=dict)
```

### Included middle-layer orchestrators
- `document_loader` (orchestrators) - Document loading orchestrator
- `text_splitter` (orchestrators) - Text splitter orchestrator
- `embedder` (orchestrators) - Vector embedding orchestrator
- `vector_writer` (orchestrators) - Vector writer orchestrator

---

## querying_pipeline.py

### Function Overview
Receives user questions, historical conversations, and model instances, then sequentially calls the vector embedding, vector retrieval, and answer generation orchestrators to return streamed answers.

 ### Input Data Types
```python
@dataclass
class QueryingPipelineInput:
emb: Any # Embedding model instance
database: Any # Vector database instance
question: str # User question
history: List[dict] # List of historical conversation records
logs: Dict[str, str] = field(default_factory=dict)
```

### Output Data Type
```python
@dataclass
class QueryingPipelineOutput:
stream: Iterator[str] # Iterator for streaming-generated answers
logs: Dict[str, str] = field(default_factory=dict)
```

### Included middle-layer orchestrators
- `embedder` (orchestrators) - Vector embedding orchestrator
- `vector_reader` (orchestrators) - Vector retrieval orchestrator
- `generator` (orchestrators) - Answer generation orchestrator

---

## model_management.py

### Function Overview
Receives an empty input, calls the orchestrator provided by the instance, initializes and returns the embedding model instance and the vector database instance.

 ### Input Data Types
```python
@dataclass
class ModelManagementInput:
logs: Dict[str, str] = field(default_factory=dict)
```

### Output Data Type
```python
@dataclass
class ModelManagementOutput:
emb: Any # Initialized embedding model instance
database: Any # Initialized vector database instance
logs: Dict[str, str] = field(default_factory=dict)
```

### Included middle-layer orchestrators
- `instance_provider` (orchestrators) - Instance provider orchestrator