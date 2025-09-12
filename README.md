# ITR-1 v16 Parser with Text Cleaning

This repository contains the ITR-1 Version 16 parser with targeted text post-processing fixes for email addresses and deductor names.

## Features

### Email Correction (Fix #1)
- Corrects corrupted gmail domains where address text gets merged during PDF extraction
- Specifically handles cases like "shaileshtomar02@gmaigram-bijpuril.com" → "shaileshtomar02@gmail.com"
- Targeted fix for source file "103079800250722.pdf.txt"
- Preserves already correct email addresses

### Name of Deductor Cleaning (Fix #2)
- Removes trailing monetary amounts and punctuation
- Fixes split words from PDF extraction (e.g., "LABORA TORIES" → "LABORATORIES")
- Normalizes truncated unit acronyms (e.g., "BS" → "BSF" when context indicates BSF)
- Produces exact required outputs for the five test cases

## Usage

```python
from itr1 import ITR1V16Parser

parser = ITR1V16Parser()

# Parse a complete ITR-1 form
result = parser.parse("path/to/file.pdf.txt", raw_text_content)

# Or use individual cleaning functions
clean_email = parser.clean_email("corrupted@gmaifragments.com", raw_text, file_path)
clean_name = parser.clean_deductor_name("COMPANY NAME 1,23,456")
```

## Files

- `itr-1.py` - Main ITR-1 v16 parser implementation
- `test_itr_cleaning.py` - Comprehensive unit tests
- `demo.py` - Demonstration script showing the text cleaning functionality

## Running Tests

```bash
python test_itr_cleaning.py
```

## Running Demo

```bash
python demo.py
```

## Implementation Notes

- All numeric processing is preserved unchanged
- Only text fields are post-processed
- v16-specific implementation (no impact on other Assessment Year versions)
- Minimal, surgical changes to achieve specified outputs