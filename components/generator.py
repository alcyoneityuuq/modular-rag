from data_types import GeneratorInput, GeneratorOutput
from openai import OpenAI
from config import config
from pathlib import Path

api_key = config["generator"]["api_key"]

deepseek = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com"
)

def generate(input: GeneratorInput) -> GeneratorOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    History = config.getint("generator", "History")

    chunks = "\n".join(input.documents[0])
    system_prompt = f"""你是一个问答助手，请根据以下参考内容回答用户的问题。
    如果参考内容中没有相关信息，请说明无法回答。

    参考内容：
    {chunks}"""

    history = input.history[-History:]
    messages = []
    system_prompt = [{"role": "system", "content": system_prompt}]
    messages.extend(system_prompt)
    for msg in history:
        messages.append({"role": msg["role"], "content": msg["content"]})
    messages.append({"role": "user", "content": input.question})



    def stream():
        response = deepseek.chat.completions.create(
            model="deepseek-flash",
            messages=messages,
            stream=True
        )
        for chunk in response:
            delta = chunk.choices[0].delta.content
            if delta:
                yield delta

    generatorOutput = GeneratorOutput(stream=stream(),logs=input.logs)

    input.logs["type Call chain"] += generatorOutput.__class__.__name__ + "——"

    return generatorOutput
