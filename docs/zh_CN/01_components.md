# chunker.py 模块

## 功能概述
接收一个完整的长文本字符串，根据配置的分块策略将其切分成多个小文本块列表输出。

## 输入数据类型
```python
@dataclass
class ChunkerInput:
    text: str                                      # 需要分块的原始文本
    logs: Dict[str, str] = field(default_factory=dict)  # 日志追踪字典
```

## 输出数据类型
```python
@dataclass
class ChunkerOutput:
    chunks: List[str]                              # 切分后的文本块列表
    logs: Dict[str, str] = field(default_factory=dict)  # 更新后的日志追踪字典
```

## 可调整配置
```ini
[chunker]
chunking_strategy = sliding_window  # 分块策略: fixed_length(固定长度)/semantic_unit(语义单元)/sliding_window(滑动窗口)
chunk_size = 1024                   # 分块大小(字符数)
overlap = 100                       # 重叠字符数，用于保持上下文连贯性
min_chunk_size = 50                 # 最小分块大小，小于此值的块会被过滤
max_chunk_size = 1024               # 最大分块大小，仅用于semantic_unit策略
separator = 。|！|？|\n\n          # 语义分隔符，用|分隔多个，仅用于semantic_unit策略
```

# embedder.py 模块

## 功能概述
接收文本块列表和嵌入模型对象，将每个文本块转换成向量表示（embeddings），输出向量列表。

## 输入数据类型
```python
@dataclass
class EmbedderInput:
    chunks: List[str]                              # 待编码的文本块列表
    emb: Any                                       # 嵌入模型实例
    logs: Dict[str, str] = field(default_factory=dict)  # 日志追踪字典
```

## 输出数据类型
```python
@dataclass
class EmbedderOutput:
    emb: Any                                       # 嵌入模型实例
    embeddings: List[List[float]]                  # 文本块对应的向量列表
    logs: Dict[str, str] = field(default_factory=dict)  # 更新后的日志追踪字典
```

## 可调整配置
```ini
[embedder]
batch_size = 32  # 批处理大小，控制一次编码多少个文本块
```

---

# generator.py 模块

## 功能概述
接收用户问题、检索到的相关文档和历史对话记录，调用大语言模型生成回答的流式输出。

## 输入数据类型
```python
@dataclass
class GeneratorInput:
    question: str                                  # 用户提出的问题
    documents: List[List[str]]                     # 检索到的相关文档列表
    history: List[dict]                            # 历史对话记录
    logs: Dict[str, str] = field(default_factory=dict)  # 日志追踪字典
```

## 输出数据类型
```python
@dataclass
class GeneratorOutput:
    stream: Iterator[str]                          # 流式输出的文本生成器
    logs: Dict[str, str] = field(default_factory=dict)  # 更新后的日志追踪字典
```

## 可调整配置
```ini
[generator]
api_key = sk-b26eecc6dd9c4382940481c3d08608e0  # DeepSeek API密钥
History = 10                                     # 保留的历史对话轮数
```

---

# parser.py 模块

## 功能概述
接收文件内容（字节流）和文件名列表，解析PDF、Word、Excel文件，提取文本内容和元数据输出。

## 输入数据类型
```python
@dataclass
class PDFParserInput:
    file_contents: List[tuple[bytes, str]]         # 文件内容和文件名的元组列表
    logs: Dict[str, str] = field(default_factory=dict)  # 日志追踪字典
```

## 输出数据类型
```python
@dataclass
class PDFParserOutput:
    text: str                                      # 提取的所有文本内容
    metadata: dict                                 # 文件解析的元数据信息
    logs: Dict[str, str] = field(default_factory=dict)  # 更新后的日志追踪字典
```

## 可调整配置
无需配置文件，支持的文件格式：`.pdf`, `.docx`, `.doc`, `.xlsx`, `.xls`

---

# vector_store_reader.py 模块

## 功能概述
接收向量数据库实例和查询向量，从向量数据库中检索最相似的文档列表输出。

## 输入数据类型
```python
@dataclass
class VectorStoreReaderInput:
    database: Any                                  # 向量数据库实例
    embeddings: List[List[float]]                  # 查询向量列表
    logs: Dict[str, str] = field(default_factory=dict)  # 日志追踪字典
```

## 输出数据类型
```python
@dataclass
class VectorStoreReaderOutput:
    documents: List[List[str]]                     # 检索到的相关文档列表
    logs: Dict[str, str] = field(default_factory=dict)  # 更新后的日志追踪字典
```

## 可调整配置
```ini
[vector_store_reader]
n_results = 5  # 返回的相似文档数量
```

---

# vector_store_writer.py 模块

## 功能概述
接收文本块、对应的向量和向量数据库实例，将文本块及其向量存储到向量数据库中。

## 输入数据类型
```python
@dataclass
class VectorStoreWriterInput:
    embeddings: List[List[float]]                  # 文本块对应的向量列表
    database: Any                                  # 向量数据库实例
    chunks: List[str]                              # 文本块列表
    logs: Dict[str, str] = field(default_factory=dict)  # 日志追踪字典
```

## 输出数据类型
```python
@dataclass
class VectorStoreWriterOutput:
    logs: Dict[str, str] = field(default_factory=dict)  # 更新后的日志追踪字典
```

## 可调整配置
无需配置文件

---

# bge.py 模块

## 功能概述
初始化并返回BGE-M3嵌入模型实例。

## 输入数据类型
无输入参数

## 输出数据类型
返回 `FlagModel` 实例对象（嵌入模型）

## 可调整配置
模型路径固定为：`../../models/bge-m3`，模型使用fp16精度和归一化embeddings

---

# chroma.py 模块

## 功能概述
初始化并返回ChromaDB向量数据库集合实例。

## 输入数据类型
无输入参数

## 输出数据类型
返回 ChromaDB 集合对象（collection）

## 可调整配置
数据库路径固定为：`db`，集合名称固定为：`documents`
