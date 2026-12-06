from data_types import DocumentLoaderInput, DocumentLoaderOutput
from components.pdf_parser import parse_pdf
from data_types import PDFParserInput
from pathlib import Path

def load_document(input: DocumentLoaderInput) -> DocumentLoaderOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"

    parser_input = PDFParserInput(file_contents=input.file_contents,logs=input.logs)
    parser_output = parse_pdf(parser_input)

    documentLoaderOutput = DocumentLoaderOutput(
        text=parser_output.text,
        metadata=parser_output.metadata,
        logs=input.logs
    )

    input.logs["type Call chain"] += documentLoaderOutput.__class__.__name__ + "——"
    return documentLoaderOutput
