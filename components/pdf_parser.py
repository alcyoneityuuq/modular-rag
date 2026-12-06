import pymupdf
from docx import Document
import openpyxl
from io import BytesIO
from data_types import PDFParserInput, PDFParserOutput
from pathlib import Path

SUPPORTED_EXTENSIONS = {'.pdf', '.docx', '.doc', '.xlsx', '.xls'}
DOCUMENT_DIR = Path(__file__).parent.parent / "document"

def _parse_pdf(content: bytes, filename: str) -> tuple[str, dict]:
    save_path = DOCUMENT_DIR / filename
    with open(save_path, 'wb') as f:
        f.write(content)

    doc = pymupdf.open(stream=content, filetype="pdf")
    all_text = ""
    chunks = []

    page_count = len(doc)

    for page_num, page in enumerate(doc):
        page_height = page.rect.height
        text = page.get_text("dict")

        for block in text.get("blocks", []):
            if block.get("type") == 1 and page_num > 1:
                continue

            block_y = block.get("bbox", [0, 0, 0, 0])[1]
            if block_y < page_height * 0.05 or block_y > page_height * 0.95:
                continue

            block_text = ""
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    text_content = span.get("text", "")
                    if text_content.strip():
                        block_text += text_content

            block_text = " ".join(block_text.split())
            if len(block_text.strip()) > 4:
                all_text += block_text + "\n"

                chunks.append({
                    "text": block_text,
                    "page": page_num + 1,
                    "bbox": block.get("bbox", []),
                    "font_size": line.get("spans", [{}])[0].get("size", 0) if block.get("lines") else 0,
                    "font_name": line.get("spans", [{}])[0].get("font", "") if block.get("lines") else ""
                })

    doc.close()

    metadata = {
        "page_count": page_count,
        "chunks": chunks
    }
    return all_text, metadata



def _parse_word(content: bytes, filename: str) -> tuple[str, dict]:

    save_path = DOCUMENT_DIR / filename
    with open(save_path, 'wb') as f:
        f.write(content)

    doc = Document(BytesIO(content))
    all_text = ""
    chunks = []

    for idx, paragraph in enumerate(doc.paragraphs):
        text = paragraph.text.strip()
        if text:
            all_text += text + "\n"
            chunks.append({
                "text": text,
                "paragraph_index": idx,
                "style": paragraph.style.name,
                "in_table": False
            })

    for table_idx, table in enumerate(doc.tables):
        for row_idx, row in enumerate(table.rows):
            for col_idx, cell in enumerate(row.cells):
                cell_text = cell.text.strip()
                if cell_text:
                    all_text += cell_text + " "
                    chunks.append({
                        "text": cell_text,
                        "in_table": True,
                        "table_index": table_idx,
                        "row": row_idx,
                        "col": col_idx
                    })
            all_text += "\n"

    metadata = {
        "paragraph_count": len(doc.paragraphs),
        "table_count": len(doc.tables),
        "chunks": chunks
    }
    return all_text, metadata


def _parse_excel(content: bytes, filename: str) -> tuple[str, dict]:
    save_path = DOCUMENT_DIR / filename
    with open(save_path, 'wb') as f:
        f.write(content)

    wb = openpyxl.load_workbook(BytesIO(content), data_only=True)
    all_text = ""
    sheet_names = []
    chunks = []

    for sheet in wb.worksheets:
        sheet_names.append(sheet.title)
        all_text += f"\n=== Sheet: {sheet.title} ===\n"

        for row_idx, row in enumerate(sheet.iter_rows(values_only=True), start=1):
            for col_idx, cell in enumerate(row, start=1):
                if cell is not None:
                    cell_str = str(cell).strip()
                    if cell_str:
                        all_text += cell_str + " "

                        cell_obj = sheet.cell(row_idx, col_idx)
                        chunks.append({
                            "text": cell_str,
                            "sheet": sheet.title,
                            "cell": cell_obj.coordinate,  # 如 "A1"
                            "row": row_idx,
                            "col": col_idx,
                            "value_type": str(type(cell).__name__),
                            "is_merged": isinstance(cell_obj, openpyxl.cell.cell.MergedCell)
                        })
            all_text += "\n"

    wb.close()
    metadata = {
        "sheet_count": len(sheet_names),
        "sheet_names": sheet_names,
        "chunks": chunks
    }
    return all_text, metadata


def parse_pdf(input: PDFParserInput) -> PDFParserOutput:

    input.logs["type Call chain"] += input.__class__.__name__ + "——"
    input.logs["File Call Chain"] += Path(__file__).name + "——"


    all_text = ""
    parsed_files = []
    source_names = []

    for content, filename in input.file_contents:
        ext = None
        for supported_ext in SUPPORTED_EXTENSIONS:
            if filename.lower().endswith(supported_ext):
                ext = supported_ext
                break

        if not ext:
            raise ValueError(f"不支持的文件格式: {filename}，仅支持 PDF、Word(docx/doc)、Excel(xlsx/xls) 格式")

        if ext == '.pdf':
            text, meta = _parse_pdf(content, filename)
            file_type = 'pdf'
        elif ext in ['.docx', '.doc']:
            text, meta = _parse_word(content, filename)
            file_type = 'docx'
        elif ext in ['.xlsx', '.xls']:
            text, meta = _parse_excel(content, filename)
            file_type = 'xlsx'

        all_text += f"\n\n{'='*50}\n来源文件: {filename}\n{'='*50}\n\n"
        all_text += text

        parsed_files.append({
            "filename": filename,
            "file_type": file_type,
            **meta
        })

    pdfParserOutput =PDFParserOutput(
        text=all_text,
        metadata={
            "parsed_files": parsed_files,
            "total_count": len(input.file_contents),
            "success_count": len(parsed_files)
        },
        logs = input.logs
    )
    input.logs["log"] += str(source_names)

    input.logs["type Call chain"] += pdfParserOutput.__class__.__name__ + "——"
    return pdfParserOutput
