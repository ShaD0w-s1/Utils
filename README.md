# Office Automation Utils

A Python toolkit for automating Excel, Word, and OA system interactions.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Excel Operations
```python
from src.excel_ops import create_excel, read_excel

data = [{"Name": "Alice", "Age": 30}]
create_excel("output.xlsx", data)
```

### Word Operations
```python
from src.word_ops import create_word_doc

create_word_doc("report.docx", ["Paragraph 1", "Paragraph 2"])
```

### OA Client
```python
from src.oa_client import OAClient

client = OAClient("http://oa.example.com")
# client.login() # Requires credentials
```

## Testing

Run tests with pytest:
```bash
pytest
```
