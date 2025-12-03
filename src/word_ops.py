from docx import Document
import os

def create_word_doc(filename, content):
    """
    Create a new Word document with the given content.
    
    Args:
        filename (str): Path to the new Word file.
        content (str or list): Content to write. If list, each item is a paragraph.
    """
    doc = Document()
    
    if isinstance(content, list):
        for line in content:
            doc.add_paragraph(str(line))
    else:
        doc.add_paragraph(str(content))
        
    doc.save(filename)
    print(f"Created Word document: {filename}")

def read_word_doc(filename):
    """
    Read text from a Word document.
    
    Args:
        filename (str): Path to the Word file.
        
    Returns:
        str: The full text content of the document.
    """
    if not os.path.exists(filename):
        raise FileNotFoundError(f"File not found: {filename}")
        
    doc = Document(filename)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    return '\n'.join(full_text)

def add_table_to_word(filename, data, headers=None):
    """
    Add a table to an existing or new Word document.
    
    Args:
        filename (str): Path to the Word file.
        data (list of list): Table data (rows).
        headers (list): Optional list of header strings.
    """
    if os.path.exists(filename):
        doc = Document(filename)
    else:
        doc = Document()
        
    if not data:
        return

    # Determine rows and cols
    rows = len(data) + (1 if headers else 0)
    cols = len(data[0]) if data else 0
    
    table = doc.add_table(rows=rows, cols=cols)
    table.style = 'Table Grid'
    
    # Write headers
    row_idx = 0
    if headers:
        hdr_cells = table.rows[0].cells
        for i, header in enumerate(headers):
            hdr_cells[i].text = str(header)
        row_idx = 1
        
    # Write data
    for row_data in data:
        row_cells = table.rows[row_idx].cells
        for i, item in enumerate(row_data):
            row_cells[i].text = str(item)
        row_idx += 1
        
    doc.save(filename)
    print(f"Added table to Word document: {filename}")
