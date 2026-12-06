from data_types import ModelManagementInput, ModelManagementOutput
from data_types import InstanceProviderInput
from pathlib import Path
from orchestrators.instance_provider import get_instance
from datetime import datetime
import json


def load_model(input: ModelManagementInput) -> ModelManagementOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"


    instanceProviderInput = InstanceProviderInput(logs=input.logs)
    instanceProviderOutput = get_instance(instanceProviderInput)


    modelManagementOutput = ModelManagementOutput(emb=instanceProviderOutput.emb,database=instanceProviderOutput.database,logs=instanceProviderOutput.logs)

    input.logs["type Call chain"] += modelManagementOutput.__class__.__name__ + "——"


    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]


    log_dir = Path(__file__).parent.parent / "log"
    log_dir.mkdir(exist_ok=True)

    log_file = log_dir / "logs.txt"


    max_size = 10 * 1024 * 1024  # 10MB
    if log_file.exists() and log_file.stat().st_size > max_size:
        log_file.write_text("")  # 清空文件


    log_entry = f"[{timestamp}] {json.dumps(modelManagementOutput.logs, ensure_ascii=False)}\n"
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(log_entry)

    return modelManagementOutput
