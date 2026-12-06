from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import uvicorn
from pipelines.model_Management import load_model
from pipelines.indexing import index_documents
from pipelines.querying import query
from data_types import (
    ModelManagementInput,
    IndexingPipelineInput,
    QueryingPipelineInput,
    QueryRequestInput,QueryRequestOutput,
    IndexRequestInput,IndexRequestOutput,
    SystemRequestInput,SystemRequestOutput,
)
from pathlib import Path
import shutil
import configparser
from config import config, BASE_DIR
from fastapi import Depends
from datetime import datetime
import json
import os
from huggingface_hub import snapshot_download

app = FastAPI()

emb_instance = None
database_instance = None


MODELS_DIR = BASE_DIR / "models"
DB_DIR = BASE_DIR / "db"
DOCUMENT_DIR = BASE_DIR / "document"
CONFIG_FILE = BASE_DIR / "config.ini"
LOG_FILE = Path(__file__).parent.parent / "log" / "logs.txt"



def get_help():
    help_text = """
可用命令列表：

信息获取：
  document_list                 - 获取文档列表
  full_config                   - 获取完整配置信息
  view_logs                     - 查看日志文件内容

系统管理：
  delete_vectors_and_documents  - 删除向量库和文档
  update_config <section> <key> <value>  - 更新配置项
                                  示例: update_config model bge_path new_model_path

帮助：
  help                          - 显示此帮助信息
"""
    return {"help": help_text.strip()}


def view_logs():
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        log_content = f.read()
    return {"logs": log_content if log_content else "日志文件为空"}

def get_document_list():
    documents = [f.name for f in DOCUMENT_DIR.iterdir() if f.is_file()]
    return {"documents": documents, "count": len(documents)}

def get_full_config():
    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        config_content = f.read()

    config_dict = {}
    for section in config.sections():
        config_dict[section] = dict(config.items(section))

    return {
        "config_content": config_content,
        "config_dict": config_dict
    }

def delete_vectors_and_documents():
    if DB_DIR.exists():
        shutil.rmtree(DB_DIR)
    DB_DIR.mkdir()

    if DOCUMENT_DIR.exists():
        shutil.rmtree(DOCUMENT_DIR)
    DOCUMENT_DIR.mkdir()

    return {"message": "向量库和文档已删除"}


def update_config(command):
    parts = command.split()
    if len(parts) != 4:
        return {"message": "update_config格式错误，使用 help 查看正确格式"}

    section = parts[1]
    key = parts[2]
    value = parts[3]

    cfg = configparser.ConfigParser()
    cfg.read(CONFIG_FILE, encoding="utf-8")

    if not cfg.has_section(section):
        return {"message": f"不存在section: {section}"}

    cfg.set(section, key, value)
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        cfg.write(f)

    return {"message": f"配置已更新: [{section}] {key} = {value}"}

def get_system_info(command,logs):
    match command:
        case "help":
            data = get_help()
        case "view_logs":
            data = view_logs()
        case "document_list":
            data = get_document_list()
        case "full_config":
            data = get_full_config()
        case "delete_vectors_and_documents":
            data = delete_vectors_and_documents()
        case _ if command.startswith("update_config"):
            data = update_config(command)
        case _:
            data = {"error": f"未知命令: {command}，使用 help 命令查看可用命令列表"}

    logs["log"] += ("命令"+str(command)+str(data))

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]

    log_dir = Path(__file__).parent.parent / "log"
    log_dir.mkdir(exist_ok=True)

    log_file = log_dir / "logs.txt"

    max_size = 10 * 1024 * 1024  # 10MB
    if log_file.exists() and log_file.stat().st_size > max_size:
        log_file.write_text("")  # 清空文件

    log_entry = f"[{timestamp}] {json.dumps(logs, ensure_ascii=False)}\n"
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(log_entry)

    return data


@app.post("/startup")
async def startup():
    global emb_instance, database_instance
    logs = {"type Call chain": "", "File Call Chain": "", "log": ""}
    if not os.listdir(MODELS_DIR):
        snapshot_download(repo_id="BAAI/bge-m3", local_dir=MODELS_DIR / "bge-m3")
    model_input = ModelManagementInput(logs=logs)
    model_output = load_model(model_input)
    emb_instance = model_output.emb
    database_instance = model_output.database
    return None


class SystemInfoRequest(BaseModel):
    command: str


@app.post("/index")
async def index_endpoint(request: IndexRequestInput= Depends()) -> IndexRequestOutput:
    file_contents = []
    for file in request.files:
        content = await file.read()
        file_contents.append((content, file.filename))

    logs = {"type Call chain": "", "File Call Chain": "", "log": ""}
    index_input = IndexingPipelineInput(
        emb=emb_instance,
        database=database_instance,
        file_contents=file_contents,
        logs=logs
    )
    index_output = index_documents(index_input)

    indexRequestOutput = IndexRequestOutput(
        message=index_output.message,
    )
    return indexRequestOutput


@app.post("/query")
async def query_endpoint(request: QueryRequestInput) -> QueryRequestOutput:
    logs = {"type Call chain": "", "File Call Chain": "", "log": ""}
    query_input = QueryingPipelineInput(
        emb=emb_instance,
        database=database_instance,
        question=request.question,
        history=request.history,
        logs=logs
    )
    query_output = query(query_input)

    async def stream_generator():
        for chunk in query_output.stream:
            yield chunk

    queryRequestOutput = QueryRequestOutput(
        response = StreamingResponse(stream_generator(), media_type="text/plain")
    )
    return queryRequestOutput.response


@app.post("/system")
async def system_endpoint(request: SystemRequestInput) -> SystemRequestOutput:
    logs = {"type Call chain": "", "File Call Chain": "", "log": ""}
    data= get_system_info(request.command,logs)

    systemRequestOutput = SystemRequestOutput(
        data=data,
    )

    return systemRequestOutput


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8002)
