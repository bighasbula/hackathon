# Hackathon OCR Project

An OCR pipeline for Russian, Kazakh, and English banking PDFs that handles noisy/skewed scans and extracts text with high accuracy.

## Features

- Multi-language support (Russian, Kazakh, English)
- Handles noisy and skewed document scans
- High accuracy text extraction
- Outputs plain text or JSON format
- Built with PaddleOCR

## Setup

1. Clone the repository:
```bash
git clone <your-repo-url>
cd Hackathon
```

2. Create and activate virtual environment:
```bash
python -m venv venv
venv\Scripts\Activate.ps1  # Windows
# or
source venv/bin/activate    # Linux/Mac
```

3. Install dependencies:
```bash
python -m pip install paddlepaddle
python -m pip install "paddleocr[all]" opencv-python pdf2image scikit-image streamlit gradio
```

## Usage

### Basic OCR Pipeline
```bash
python test_ocr.py
```

### Web Interface
```bash
streamlit run app.py
```

## Project Structure

- `app.py` - Streamlit web interface
- `test_ocr.py` - Basic OCR testing script
- `PaddleOCR/` - PaddleOCR library and models
- `data/` - Sample PDF documents for testing

## Development Phases

1. **Planning** - Environment setup and role assignment
2. **Data** - Collect ~70 PDFs for testing
3. **MVP** - Preprocess → OCR pipeline
4. **Demo** - Streamlit/Gradio interface

## Contributing

This is a hackathon project. Please follow the established roles and development phases.

## License

MIT License
