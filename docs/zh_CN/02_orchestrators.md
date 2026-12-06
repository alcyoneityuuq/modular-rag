

# Orchestrators 层（中间编排层）

orchestrators 层是系统的中间编排层，负责流程和数据流转控制，本身不包含实际业务逻辑，仅负责调用底层 components 组件并传递数据。

---

## document_loader.py

### 功能概述
接收文件列表（字节内容+文件名），调用文档解析组件将文件内容解析为纯文本和元数据。

### 输入数据类型
```python
@dataclass
class DocumentLoaderInput:
    file_contents: List[tuple[bytes, str]]         # 文件列表，每个元素为(文件字节内容, 文件名)
    logs: Dict[str, str] = field(default_factory=dict)
```

### 输出数据类型
```python
@dataclass
class DocumentLoaderOutput:
    text: str                                      # 解析后的文本内容
    metadata: dict                                 # 文档元数据
    logs: Dict[str, str] = field(default_factory=dict)
```

### 包含的底层组件
- `pdf_parser` (components) - 文档解析器

---

## text_splitter.py

### 功能概述
接收完整文本字符串，调用分块组件将文本切分为多个文本块列表。

### 输入数据类型
```python
@dataclass
class TextSplitterInput:
    text: str                                      # 需要分割的完整文本
    logs: Dict[str, str] = field(default_factory=dict)
```

### 输出数据类型
```python
@dataclass
class TextSplitterOutput:
    chunks: List[str]                              # 切分后的文本块列表
    logs: Dict[str, str] = field(default_factory=dict)
```

### 包含的底层组件
- `chunker` (components) - 文本分块器

---

## embedder.py

### 功能概述
接收文本块列表和嵌入模型实例，调用编码组件将文本转换为向量表示列表。

### 输入数据类型
```python
@dataclass
class EmbedderOrchestratorInput:
    emb: Any                                       # 嵌入模型实例
    chunks: List[str]                              # 文本块列表
    logs: Dict[str, str] = field(default_factory=dict)
```

### 输出数据类型
```python
@dataclass
class EmbedderOrchestratorOutput:
    embeddings: List[List[float]]                  # 向量列表
    logs: Dict[str, str] = field(default_factory=dict)
```

### 包含的底层组件
- `embedder` (components) - 向量编码器

---

## vector_writer.py

### 功能概述
接收向量列表、文本块列表和数据库实例，调用写入组件将向量和文本存储到向量数据库。

### 输入数据类型
```python
@dataclass
class VectorWriterInput:
    database: Any                                  # 向量数据库实例
    embeddings: List[List[float]]                  # 向量列表
    chunks: List[str]                              # 文本块列表
    logs: Dict[str, str] = field(default_factory=dict)
```

### 输出数据类型
```python
@dataclass
class VectorWriterOutput:
    logs: Dict[str, str] = field(default_factory=dict)
```

### 包含的底层组件
- `vector_store_writer` (components) - 向量存储写入器

---

## vector_reader.py

### 功能概述
接收查询向量和数据库实例，调用检索组件从向量数据库中检索相似文档。

### 输入数据类型
```python
@dataclass
class VectorReaderInput:
    database: Any                                  # 向量数据库实例
    embeddings: List[List[float]]                  # 查询向量列表
    logs: Dict[str, str] = field(default_factory=dict)
```

### 输出数据类型
```python
@dataclass
class VectorReaderOutput:
    documents: List[List[str]]                     # 检索到的文档列表
    logs: Dict[str, str] = field(default_factory=dict)
```

### 包含的底层组件
- `vector_store_reader` (components) - 向量存储读取器

---

## generator.py

### 功能概述
接收用户问题、检索到的文档和历史对话，调用生成组件返回流式生成的答案。

### 输入数据类型
```python
@dataclass
class GeneratorOrchestratorInput:
    question: str                                  # 用户问题
    documents: List[List[str]]                     # 检索到的相关文档
    history: List[dict]                            # 历史对话记录
    logs: Dict[str, str] = field(default_factory=dict)
```

### 输出数据类型
```python
@dataclass
class GeneratorOrchestratorOutput:
    stream: Iterator[str]                          # 流式生成的答案迭代器
    logs: Dict[str, str] = field(default_factory=dict)
```

### 包含的底层组件
- `generator` (components) - 答案生成器

---

## instance_provider.py

### 功能概述
接收空输入，调用模型加载和数据库加载组件，返回嵌入模型实例和向量数据库实例。

### 输入数据类型
```python
@dataclass
class InstanceProviderInput:
    logs: Dict[str, str] = field(default_factory=dict)
```

### 输出数据类型
```python
@dataclass
class InstanceProviderOutput:
    emb: Any                                       # 嵌入模型实例
    database: Any                                  # 向量数据库实例
    logs: Dict[str, str] = field(default_factory=dict)
```

### 包含的底层组件
- `bge_model_loader` (components) - BGE模型加载器
- `chroma_client_loader` (components) - ChromaDB客户端加载器
