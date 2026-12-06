
# Orchestrators Layer (Intermediate Orchestration Layer)

 The orchestrators layer is the system's intermediate orchestration layer, responsible for controlling process and data flow. It does not contain actual business logic itself, but is only responsible for calling underlying components and passing data.

 ---

## document_loader.py

### Functional Overview
Receives a list of files (byte content + file name) and calls the document parsing component to parse the file content into plain text and metadata.

 ### Input Data Types
```python
@dataclass
class DocumentLoaderInput:
file_contents: List[tuple[bytes, str]] # List of files, each element is (file byte content, file name)
logs: Dict[str, str] = field(default_factory=dict)
```

### Output Data Type
```python
@dataclass
class DocumentLoaderOutput:
text: str # Parsed text content
metadata: dict # Document metadata
logs: Dict[str, str] = field(default_factory=dict)
```

### Included underlying components
- `pdf_parser` (components) - Document parser

---

## text_splitter.py

### Functional Overview
Receives a complete text string and calls the chunking component to split the text into a list of multiple text chunks.

 ### Input Data Types
```python
@dataclass
class TextSplitterInput:
text: str # The complete text to be split
logs: Dict[str, str] = field(default_factory=dict)
```

### Output Data Type
```python
@dataclass
class TextSplitterOutput:
chunks: List[str] # List of split text chunks
logs: Dict[str, str] = field(default_factory=dict)
```

### Included underlying components
- `chunker` (components) - Text chunker

---

## embedder.py

### Functional Overview
Receives a list of text chunks and an embedding model instance, and calls the encoding component to convert the text into a list of vector representations.

 ### Input Data Types
```python
@dataclass
class EmbedderOrchestratorInput:
emb: Any # Embedding model instance
chunks: List[str] # List of text chunks
logs: Dict[str, str] = field(default_factory=dict)
```

### Output Data Type
```python
@dataclass
class EmbedderOrchestratorOutput:
embeddings: List[List[float]] # List of vectors
logs: Dict[str, str] = field(default_factory=dict)
```

### Included underlying components
- `embedder` (components) - Vector embedder

---

## vector_writer.py

### Functional Overview
Receives a list of vectors, a list of text blocks, and a database instance, and calls the writer component to store the vectors and text in the vector database.

 ### Input Data Types
```python
@dataclass
class VectorWriterInput:
database: Any # Vector database instance
embeddings: List[List[float]] # List of vectors
chunks: List[str] # List of text chunks
logs: Dict[str, str] = field(default_factory=dict)
```

### Output Data Type
```python
@dataclass
class VectorWriterOutput:
logs: Dict[str, str] = field(default_factory=dict)
```

### Included underlying components
- `vector_store_writer` (components) - Vector store writer

---

## vector_reader.py

### Functional Overview
Receives the query vector and database instance, and calls the retrieval component to retrieve similar documents from the vector database.

 ### Input Data Types
```python
@dataclass
class VectorReaderInput:
database: Any # Vector database instance
embeddings: List[List[float]] # List of query vectors
logs: Dict[str, str] = field(default_factory=dict)
```

### Output Data Type
```python
@dataclass
class VectorReaderOutput:
documents: List[List[str]] # List of retrieved documents
logs: Dict[str, str] = field(default_factory=dict)
```

### Underlying components included
- `vector_store_reader` (components) - Vector store reader

---

## generator.py

### Functional Overview
Receives user questions, retrieved documents, and historical conversations, and calls the generation component to return streamed-generated answers.

 ### Input Data Types
```python
@dataclass
class GeneratorOrchestratorInput:
question: str # User question
documents: List[List[str]] # Retrieved relevant documents
history: List[dict] # History of conversations
logs: Dict[str, str] = field(default_factory=dict)
```

### Output Data Type
```python
@dataclass
class GeneratorOrchestratorOutput:
stream: Iterator[str] # Iterator for streaming-generated answers
logs: Dict[str, str] = field(default_factory=dict)
```

### Included underlying components
- `generator` (components) - Answer generator

---

## instance_provider.py

### Functional Overview
Receives an empty input, calls the model loading and database loading components, and returns an embedding model instance and a vector database instance.

 ### Input Data Types
```python
@dataclass
class InstanceProviderInput:
logs: Dict[str, str] = field(default_factory=dict)
```

### Output Data Type
```python
@dataclass
class InstanceProviderOutput:
emb: Any # Embedding model instance
database: Any # Vector database instance
logs: Dict[str, str] = field(default_factory=dict)
```

### Included underlying components
- `bge_model_loader` (components) - BGE model loader
- `chroma_client_loader` (components) - ChromaDB client loader
