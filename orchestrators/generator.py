from data_types import GeneratorOrchestratorInput, GeneratorOrchestratorOutput
from components.generator import generate
from data_types import GeneratorInput
from pathlib import Path

def generate_answer(input: GeneratorOrchestratorInput) -> GeneratorOrchestratorOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    generator_input = GeneratorInput(
        question=input.question,
        documents=input.documents,
        history=input.history,
        logs=input.logs
    )
    generator_output = generate(generator_input)
    generatorOrchestratorOutput = GeneratorOrchestratorOutput(
        stream=generator_output.stream,
        logs=input.logs
    )

    input.logs["type Call chain"] += generatorOrchestratorOutput.__class__.__name__ + "——"
    return generatorOrchestratorOutput
