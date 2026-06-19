# AI Document Analyzer

An AI-powered application that analyzes both general and business-related documents.
Built with Python, Streamlit, and the Gemini API.

## Architecture

The project has been refactored for maximum scalability and single responsibility:

- `app.py`: Streamlit entry point.
- `config/`: Configuration setup.
- `modules/`: Focused logic modules for different document tasks.
- `prompts/`: Isolated text files containing optimized prompt instructions for the AI.
- `ui/`: Streamlit components.

## Getting Started

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure Environment variables:
Rename `.env.example` to `.env` and add your `GEMINI_API_KEY`.

3. Run the App:
```bash
streamlit run app.py
```
