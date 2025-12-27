import re
from docx import Document


def _strip_basic_tags(s: str) -> str:
    s = s.replace('<br/>', '\n').replace('<br>', '\n')
    # remove bold/strong tags but keep content
    s = re.sub(r'</?(b|strong)>', '', s)
    # remove any other tags
    s = re.sub(r'<[^>]+>', '', s)
    return s


def create_docx(text: str, path: str):
    doc = Document()
    for block in text.split("\n\n"):
        block = _strip_basic_tags(block)
        # preserve explicit newlines inside a block
        for line in block.split('\n'):
            if line.strip():
                doc.add_paragraph(line.strip())
        # add an empty paragraph between blocks
        doc.add_paragraph('')
    doc.save(path)
