import pytest
import os
from src.excel_ops import create_excel, read_excel, append_to_excel

TEST_FILE = "test_data.xlsx"

@pytest.fixture
def cleanup():
    yield
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)

def test_create_and_read_excel(cleanup):
    data = [{"Name": "Alice", "Age": 30}, {"Name": "Bob", "Age": 25}]
    create_excel(TEST_FILE, data)
    
    assert os.path.exists(TEST_FILE)
    
    read_data = read_excel(TEST_FILE)
    assert len(read_data) == 2
    assert read_data[0]["Name"] == "Alice"
    assert read_data[1]["Age"] == 25

def test_append_excel(cleanup):
    data1 = [{"Name": "Alice", "Age": 30}]
    create_excel(TEST_FILE, data1)
    
    data2 = [{"Name": "Charlie", "Age": 35}]
    append_to_excel(TEST_FILE, data2)
    
    read_data = read_excel(TEST_FILE)
    assert len(read_data) == 2
    names = [row["Name"] for row in read_data]
    assert "Alice" in names
    assert "Charlie" in names
