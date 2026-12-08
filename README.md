# PDF Summarizer (Python)

Extractive summarizer: reads a PDF (or `.txt`) and prints the most important sentences,
scored by word frequency. Works offline, no API key needed.

## Requirements
- Python 3.8+
- `pip install -r requirements.txt` (only needed for PDF files)

## Usage
```bash
python summarize.py document.pdf -n 5
python summarize.py sample.txt -n 3
```

## How it works
1. Extracts text (`pypdf`)
2. Counts word frequencies, ignoring stop words
3. Scores each sentence by the average frequency of its words
4. Prints the top N sentences in original order

## Ideas to extend
- Swap the scoring for an LLM API call
- Add a simple web UI (Flask / Streamlit)
