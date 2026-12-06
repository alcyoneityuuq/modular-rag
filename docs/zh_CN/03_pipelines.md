
# Pipelines 层（顶层流程层）

pipelines 层是系统的顶层流程层，负责组合多个 orchestrators 编排器，构建完整的业务流程，本身不包含实际业务逻辑，仅负责调用中间层 orchestrators 并传递数据。

---

## indexing_pipeline.py

### 功能概述
接收上传的文件列表和模型实例，依次调用文档加载、文本分割、向量编码、向量存储编排器，将文档内容索引到向量数据库。

### 输入数据类型
```python
@dataclass
class IndexingPipelineInput:
    emb: Any                                       # 嵌入模型实例
    database: Any                                  # 向量数据库实例
    file_contents: List[tuple[bytes, str]]         # 文件列表，每个元素为(文件字节内容, 文件名)
    logs: Dict[str, str] = field(default_factory=dict)
```

### 输出数据类型
```python
@dataclass
class IndexingPipelineOutput:
    message: str                                   # 处理完成消息
    logs: Dict[str, str] = field(default_factory=dict)
```

### 包含的中间层编排器
- `document_loader` (orchestrators) - 文档加载编排器
- `text_splitter` (orchestrators) - 文本分割编排器
- `embedder` (orchestrators) - 向量编码编排器
- `vector_writer` (orchestrators) - 向量写入编排器

---

## querying_pipeline.py

### 功能概述
接收用户问题、历史对话和模型实例，依次调用向量编码、向量检索、答案生成编排器，返回流式生成的答案。

### 输入数据类型
```python
@dataclass
class QueryingPipelineInput:
    emb: Any                                       # 嵌入模型实例
    database: Any                                  # 向量数据库实例
    question: str                                  # 用户提问
    history: List[dict]                            # 历史对话记录列表
    logs: Dict[str, str] = field(default_factory=dict)
```

### 输出数据类型
```python
@dataclass
class QueryingPipelineOutput:
    stream: Iterator[str]                          # 流式生成的答案迭代器
    logs: Dict[str, str] = field(default_factory=dict)
```

### 包含的中间层编排器
- `embedder` (orchestrators) - 向量编码编排器
- `vector_reader` (orchestrators) - 向量检索编排器
- `generator` (orchestrators) - 答案生成编排器

---

## model_management.py

### 功能概述
接收空输入，调用实例提供编排器，初始化并返回嵌入模型实例和向量数据库实例。

### 输入数据类型
```python
@dataclass
class ModelManagementInput:
    logs: Dict[str, str] = field(default_factory=dict)
```

### 输出数据类型
```python
@dataclass
class ModelManagementOutput:
    emb: Any                                       # 初始化的嵌入模型实例
    database: Any                                  # 初始化的向量数据库实例
    logs: Dict[str, str] = field(default_factory=dict)
```

### 包含的中间层编排器
- `instance_provider` (orchestrators) - 实例提供编排器