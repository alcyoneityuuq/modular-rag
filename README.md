
### [中文版](README.zh-CN.md)
## Project Overview

** This is a modular RAG framework **

### Background Issues

When actually developing AI projects (such as pure RAG, n8n workflow environments, and AI projects of different sizes and requirements):

 - Different projects use similar RAG processes, but with different specific implementations.
- This results in each project having a different specific implementation and architecture for RAG .
- This results in AI projects being usable only in the short term, without the possibility of long-term maintenance and expansion.

AI projects not only require long-term use but also need to be maintained and expanded based on AI advancements and changing requirements.

 ** Key factors that determine whether long-term use is possible: **
- Readability-
Maintainability
- Scalability

### Solution

To address these issues, a modular RAG framework designed.

#### 1. Flexibility as an integrated module

As an independent module, it can adapt to different scenarios:
 - Embedded in other projects
- Directly run an HTTP service
- Docker deployment
- Embedded in workflows such as n8n

#### 2. Flexibility of internal modularity

It is composed of multiple modules and can, without affecting the overall framework:
 - Completely change the original function files
- Add new function files
- The file only needs to comply with the module's input and output rules.
- Advantages of modularity: Each function and file can be tested independently.

## Simplified Architecture Diagram
![架构图](docs/en_US/images/1.1.png)
![架构图](docs/en_US/images/1.2.png)
![架构图](docs/en_US/images/1.3.png)


## Quick Start

### HTTP Service

```bash
python http_service.py
```

Monitor after service start `0.0.0.0:8002`，依次执行：

```bash
# Initialize Model
curl -X POST http://localhost:8002/startup

# Upload Document
curl -X POST http://localhost:8002/index -F "files=@your_document.pdf"

# Ask a Question
curl -X POST http://localhost:8002/query \
  -H "Content-Type: application/json" \
  -d '{"question": "You Question", "history": []}'
```

### Embedded in other projects

Place the entire framework as a subdirectory in your project: 

```python
from modular_rag.pipelines.model_Management import load_model
from modular_rag.pipelines.indexing import index_documents
from modular_rag.pipelines.querying import query
from modular_rag.data_types import ModelManagementInput, IndexingPipelineInput, QueryingPipelineInput

logs = {"type Call chain": "", "File Call Chain": "", "log": ""}

# Initialize
model = load_model(ModelManagementInput(logs=logs))

# 上Upload Document
with open("your_document.pdf", "rb") as f:
    index_documents(IndexingPipelineInput(
        emb=model.emb, database=model.database,
        file_contents=[(f.read(), "your_document.pdf")], logs=logs
    ))

# Ask a Question
output = query(QueryingPipelineInput(
    emb=model.emb, database=model.database,
    question="You Question", history=[], logs=logs
))
for chunk in output.stream:
    print(chunk, end="")
```

### Docker Deployment

**Pull Image：**
```bash
docker pull alcyone123/modular-rag:latest
```

**Start Container ：**
```bash
docker run -d \
  --name modular-rag \
  -p 8002:8002 \
  -v ./db:/app/db \
  -v ./document:/app/document \
  -v ./log:/app/log \
  alcyone123/modular-rag:latest
```

**Testing Services：**
```bash
# Initialize Model
curl -X POST http://localhost:8002/startup

# Upload Document
curl -X POST http://localhost:8002/index -F "files=@your_document.pdf"

# Ask a Question
curl -X POST http://localhost:8002/query \
  -H "Content-Type: application/json" \
  -d '{"question": "You Question", "history": []}'
```


## Configuration Instructions

The project is configured using `config.ini` :

```ini
[model]
emb = bge-m3              # Embedded Model Name
database = chromadb       # Vector Database

[generator]
api_key = sk-xxx          # DeepSeek API Key
History = 10              # Number of conversation history entries retained

[chunker]
chunking_strategy = sliding_window  # Partitioning Strategy: fixed_length/semantic_unit/sliding_window
chunk_size = 1024                   # Block Size
overlap = 100                       # Number of Overlapping Characters
min_chunk_size = 50                 # Minimum Chunk Size
separator = 。|！|？|\n\n          # Semantic Separator

[embedder]
batch_size = 32           # Batch Size

[vector_store_reader]
n_results = 5             # Number of search results
```

**Modify configuration at runtime：**
```bash
POST /system
{ "command": "update_config chunker chunk_size 2048" }
```

## System Commands

Execute administrative commands via the `/system` endpoint:

| Command| Description|
|------|------|
| `help` | View all available commands |
| `document_list` | View the list of uploaded documents|
| `full_config` | View Full Configuration|
| `view_logs` | View System Logs |
| `delete_vectors_and_documents` | Clear Vector Library and Documents|
| `update_config <section> <key> <value>` | Update Configuration Item |

**Usage Examples：**
```bash
curl -X POST http://localhost:8002/system \
  -H "Content-Type: application/json" \
  -d '{"command": "document_list"}'
```

## Detailed Document Directory

### [Components Layer](docs/en_US/01_components.md)
### [Orchestrators Layer](docs/en_US/02_orchestrators.md)
### [Pipelines Layer](docs/en_US/03_pipelines.md)
### [Simple expansion method](docs/en_US/Expand.md)

