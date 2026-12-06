
## 项目简介


**这是一个模块化 RAG 框架**

### 背景问题

在实际开发 AI 项目时（比如纯 RAG、n8n 工作流环境、不同项目大小和需求的 AI 项目）：

- 不同的项目使用着相似的 RAG 流程，只是具体实现不同
- 这导致每一个项目的 RAG 具体实现方式不同、架构不同
- 导致 AI 项目只能短期使用，无法长期的维护和扩展

而 AI 项目不仅需要长期使用，还需要根据 AI 进展、需求变化进行维护和扩展。

**决定是否能长期使用的关键因素：**
- 易读性
- 可维护性
- 可扩展性

### 解决方案

为了解决这些问题，设计了模块化 RAG 框架

#### 1. 作为整体模块的灵活性

自身作为一个独立模块可以适配不同的场景：
- 嵌入到其他项目中
- 直接运行 HTTP 服务
- Docker 部署
- 嵌入到 n8n 等工作流中

#### 2. 内部模块化的灵活性

自身为多个模块组合而成，可以在不影响整体框架的前提下：
- 完全更改原有的功能文件
- 增加新的功能文件
- 只需要文件符合模块的输入和输出规则
- 模块化带来的优势：每个功能和文件都可以独立运行测试

## 简易架构图
![架构图](docs/zh_CN/images/1.1.png)
![架构图](docs/zh_CN/images/1.2.png)
![架构图](docs/zh_CN/images/1.3.png)


## 快速开始

### HTTP 服务

```bash
python http_service.py
```

服务启动后监听 `0.0.0.0:8002`，依次执行：

```bash
# 初始化模型
curl -X POST http://localhost:8002/startup

# 上传文档
curl -X POST http://localhost:8002/index -F "files=@your_document.pdf"

# 提问
curl -X POST http://localhost:8002/query \
  -H "Content-Type: application/json" \
  -d '{"question": "你的问题", "history": []}'
```

### 嵌入到其他项目中

将整个框架作为子目录放入你的项目：

```python
from modular_rag.pipelines.model_Management import load_model
from modular_rag.pipelines.indexing import index_documents
from modular_rag.pipelines.querying import query
from modular_rag.data_types import ModelManagementInput, IndexingPipelineInput, QueryingPipelineInput

logs = {"type Call chain": "", "File Call Chain": "", "log": ""}

# 初始化
model = load_model(ModelManagementInput(logs=logs))

# 上传文档
with open("your_document.pdf", "rb") as f:
    index_documents(IndexingPipelineInput(
        emb=model.emb, database=model.database,
        file_contents=[(f.read(), "your_document.pdf")], logs=logs
    ))

# 提问
output = query(QueryingPipelineInput(
    emb=model.emb, database=model.database,
    question="你的问题", history=[], logs=logs
))
for chunk in output.stream:
    print(chunk, end="")
```

### Docker 部署

**拉取镜像：**
```bash
docker pull alcyone123/modular-rag:latest
```

**启动容器：**
```bash
docker run -d \
  --name modular-rag \
  -p 8002:8002 \
  -v ./db:/app/db \
  -v ./document:/app/document \
  -v ./log:/app/log \
  alcyone123/modular-rag:latest
```

**测试服务：**
```bash
# 初始化模型
curl -X POST http://localhost:8002/startup

# 上传文档
curl -X POST http://localhost:8002/index -F "files=@your_document.pdf"

# 提问
curl -X POST http://localhost:8002/query \
  -H "Content-Type: application/json" \
  -d '{"question": "你的问题", "history": []}'
```


## 配置说明

项目使用 `config.ini` 进行配置：

```ini
[model]
emb = bge-m3              # 嵌入模型名称
database = chromadb       # 向量数据库

[generator]
api_key = sk-xxx          # DeepSeek API 密钥
History = 10              # 对话历史保留条数

[chunker]
chunking_strategy = sliding_window  # 分块策略: fixed_length/semantic_unit/sliding_window
chunk_size = 1024                   # 分块大小
overlap = 100                       # 重叠字符数
min_chunk_size = 50                 # 最小分块大小
separator = 。|！|？|\n\n          # 语义分隔符

[embedder]
batch_size = 32           # 批处理大小

[vector_store_reader]
n_results = 5             # 检索结果数量
```

**运行时修改配置：**
```bash
POST /system
{ "command": "update_config chunker chunk_size 2048" }
```

## 系统命令

通过 `/system` 端点执行管理命令：

| 命令 | 说明 |
|------|------|
| `help` | 查看所有可用命令 |
| `document_list` | 查看已上传文档列表 |
| `full_config` | 查看完整配置 |
| `view_logs` | 查看系统日志 |
| `delete_vectors_and_documents` | 清空向量库和文档 |
| `update_config <section> <key> <value>` | 更新配置项 |

**使用示例：**
```bash
curl -X POST http://localhost:8002/system \
  -H "Content-Type: application/json" \
  -d '{"command": "document_list"}'
```

## 详细文档目录

### [Components 层](docs/zh_CN/01_components.md)
### [Orchestrators 层](docs/zh_CN/02_orchestrators.md)
### [Pipelines 层](docs/zh_CN/03_pipelines.md)
### [简单扩展方式](docs/zh_CN/Expand.md)

