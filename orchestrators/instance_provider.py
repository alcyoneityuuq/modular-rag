from data_types import InstanceProviderInput, InstanceProviderOutput
from components.chroma_client_loader import get_col
from pathlib import Path
from components.bge_model_loader import get_bge_model


def get_instance(input: InstanceProviderInput) -> InstanceProviderOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"
    emb = get_bge_model()
    database = get_col()

    instanceProviderOutput = InstanceProviderOutput(emb=emb , database=database,logs=input.logs)

    input.logs["type Call chain"] += instanceProviderOutput.__class__.__name__ + "——"
    return instanceProviderOutput
