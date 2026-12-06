# chunker.py Module

## Functional Overview
Receives a complete long text string and splits it into a list of smaller text chunks for output based on the configured chunking strategy.

 ## Input Data Type
```python
@dataclass
class ChunkerInput:
text: str # Original text to be chunked
logs: Dict[str, str] = field(default_factory=dict) # Log tracking dictionary
```

## Output Data Type
```python
@dataclass
class ChunkerOutput:
chunks: List[str] # List of text chunks after splitting
logs: Dict[str, str] = field(default_factory=dict) # Updated log tracking dictionary
```

## Adjustable configuration
``` ini
[chunker]
chunking_strategy = sliding_window     # Chunking strategy: fixed_length/semantic_unit/sliding_window
chunk_size = 1024                      # Chunk size (number of characters)
overlap = 100                          # Number of overlapping characters to maintain contextual coherence
min_chunk_size = 50                    # Minimum chunk size; chunks smaller than this value will be filtered out
max_chunk_size = 1024                  # Maximum chunk size, used only for the semantic_unit strategy
separator = 。 |！|？ |\n\n             # Semantic separators, use | to separate multiple separators; only used for the semantic_unit strategy
```

# embedder.py module

## Functional Overview
Receives a list of text chunks and an embedding model object, converts each text chunk into a vector representation (embeddings), and outputs a list of vectors.

 ## Input Data Types
```python
@dataclass
class EmbedderInput:
chunks: List[str] # List of text chunks to be encoded
emb: Any # Embedding model instance
logs: Dict[str, str] = field(default_factory=dict) # Log tracking dictionary
```

## Output Data Type
```python
@dataclass
class EmbedderOutput:
emb: Any # Embedding model instance
embeddings: List[List[float]] # List of vectors corresponding to text blocks
logs: Dict[str, str] = field(default_factory=dict) # Updated log tracking dictionary
```

## Adjustable Configuration
``` ini
[embedder]
batch_size = 32 # Batch size, controls how many text blocks are encoded at once
```

---

# generator.py module

## Function Overview
Receives user questions, retrieved relevant documents, and historical conversation records, and calls the large language model to generate a streaming output of the answer.

 ## Input Data Types
```python
@dataclass
class GeneratorInput:
question: str # Question asked by the user
documents: List[List[str]] # List of retrieved relevant documents
history: List[dict] # Conversation history records
logs: Dict[str, str] = field(default_factory=dict) # Log tracking dictionary
```

## Output Data Type
```python
@dataclass
class GeneratorOutput:
stream: Iterator[str] # Text generator for streaming output
logs: Dict[str, str] = field(default_factory=dict) # Updated log tracking dictionary
```

## Adjustable Configuration
``` ini
[generator]
api_key = sk-b26eecc6dd9c4382940481c3d08608e0 # DeepSeek API key
History = 10 # Number of historical conversation turns to retain
```

---

# parser.py module

## Function Overview
Receives file content (byte stream) and a list of file names, parses PDF, Word, and Excel files, and extracts text content and metadata for output.

 ## Input Data Types
```python
@dataclass
class PDFParserInput:
file_contents: List[tuple[bytes, str]] # List of tuples containing file contents and file names
logs: Dict[str, str] = field(default_factory=dict) # Log tracking dictionary
```

## Output Data Type
```python
@dataclass
class PDFParserOutput:
text: str # All extracted text content
metadata: dict # Metadata information from file parsing
logs: Dict[str, str] = field(default_factory=dict) # Updated log tracking dictionary
```

## Adjustable configuration
without the need for a configuration file. Supported file formats:` .pdf `,` .docx `,` .doc `,` .xlsx `,` .xls`

---

# vector_store_reader.py module

## Function Overview Receives
a vector database instance and a query vector, and retrieves a list of the most similar documents from the vector database as output.

 ## Input Data Types
```python
@dataclass
class VectorStoreReaderInput:
database: Any # Vector database instance
embeddings: List[List[float]] # List of query vectors
logs: Dict[str, str] = field(default_factory=dict) # Log tracking dictionary
```

## Output Data Type
```python
@dataclass
class VectorStoreReaderOutput:
documents: List[List[str]] # List of retrieved relevant documents
logs: Dict[str, str] = field(default_factory=dict) # Updated log tracking dictionary
```

## Adjustable configuration
``` ini
[vector_store_reader]
n_results = 5 # Number of similar documents returned
```

---

# vector_store_writer.py module

## Function Overview Receives
text blocks, corresponding vectors, and a vector database instance, and stores the text blocks and their vectors in the vector database.

 ## Input Data Types
```python
@dataclass
class VectorStoreWriterInput:
embeddings: List[List[float]] # List of vectors corresponding to the text chunks
database: Any # Vector database instance
chunks: List[str] # List of text chunks
logs: Dict[str, str] = field(default_factory=dict) # Log tracking dictionary
```

## Output Data Type
```python
@dataclass
class VectorStoreWriterOutput:
logs: Dict[str, str] = field(default_factory=dict) # Updated log tracking dictionary
```

## Adjustable configuration
without a configuration file

---

# bge.py module

## Function Overview
Initializes and returns an instance of the BGE-M3 embedding model.

 ## Input Data Type
No input parameters

## Output data type
Returns a `FlagModel` instance object (embedding model)

 ## The configurable
model path is fixed as: `../../models/bge-m3`. The model uses fp16 precision and normalized embeddings.

---

# chroma.py module

## Functional Overview
Initializes and returns an instance of the ChromaDB vector database collection.

 ## Input Data Type
No input parameters

## Output data type
Returns a ChromaDB collection object (collection)

 ## Adjustable configuration: The
database path is fixed as: `db`, and the collection name is fixed as: `documents`

