# How to Run

## Prerequisites

- Python 3.10+
- An OpenAI API key

## Setup

1. Clone the repository and create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate   # Windows
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root with your API keys:

```
OPENAI_API_KEY=your-openai-key-here
```

## Local Models (Optional)

To use local models via Ollama:

1. Install Ollama from [ollama.com](https://ollama.com)
2. Pull your chosen models:

```bash
ollama pull llama3.1:8b
```

3. Make sure Ollama is running. The system will automatically detect any installed models and add them to the model selector in the UI.

## Run the App

```bash
streamlit run main.py
```

This opens the Streamlit chat interface where you can select a model, choose a defense phase, and test prompt injection attacks against the system.

---

Feel free to star and try your ideas on how to break the defense. Also check out my LinkedIn article on [Breaking and Defending LLM Systems](https://www.linkedin.com/pulse/breaking-defending-llm-systems-practical-guide-prompt-tunde-idowu-zcflf).