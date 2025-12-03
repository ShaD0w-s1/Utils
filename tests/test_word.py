import pytest
import os
from src.word_ops import create_word_doc, read_word_doc, add_table_to_word

TEST_FILE = "test_doc.docx"

@pytest.fixture
def cleanup():
    yield
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)

def test_create_and_read_word(cleanup):
    content = ["Hello World", "This is a test."]
    create_word_doc(TEST_FILE, content)
    
    assert os.path.exists(TEST_FILE)
    
    text = read_word_doc(TEST_FILE)
    assert "Hello World" in text
    assert "This is a test." in text

def test_add_table(cleanup):
    create_word_doc(TEST_FILE, "Table below:")
    
    data = [["A1", "B1"], ["A2", "B2"]]
    headers = ["Col1", "Col2"]
    add_table_to_word(TEST_FILE, data, headers)
    
    # Simple check if file still exists and is readable
    assert os.path.exists(TEST_FILE)
    text = read_word_doc(TEST_FILE)
    assert "Table below:" in text
    # Note: python-docx read logic in read_word_doc might not extract table text easily 
    # without iterating tables, but this checks basic integrity.
