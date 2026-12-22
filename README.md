# PromptLite

**Less prompt. Same intent. Smarter AI.**

PromptLite is an AI-powered prompt optimization tool that reduces unnecessary wording in prompts while preserving their original intent, context, instructions, and constraints.

It uses Google's Gemini API to optimize prompts through three modes: Light, Balanced, and Aggressive.

## Demo

![PromptLite Demo](asset/promptlite-demo.png)

## Features

- **Three optimization modes:** Light, Balanced, and Aggressive.
- **Intent preservation:** Validates optimized prompts against important original requirements.
- **Token comparison:** Displays estimated original tokens, optimized tokens, and reduction.
- **Redundancy detection:** Identifies repetitive wording and unnecessary phrases.
- **Standalone Chrome extension:** Enter prompts manually and copy optimized results.
- **Safety checks:** Rejects outputs that fail validation or exceed the configured length threshold.

## Tech Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| AI Model | Google Gemini API |
| Tokenization | tiktoken |
| Frontend | HTML, CSS, JavaScript |
| Browser Extension | Chrome Manifest V3 |
| Configuration | python-dotenv |

## Project Structure

```text
PromptLite/
├── backend/
│   ├── analyzer.py
│   ├── llm_client.py
│   ├── main.py
│   ├── optimizer.py
│   ├── pipeline.py
│   ├── redundancy.py
│   ├── tokenizer.py
│   └── validator.py
├── evaluation/
│   ├── dataset.json
│   ├── evaluate.py
│   ├── metrics.py
│   └── category_analysis.py
├── extension/
│   ├── manifest.json
│   ├── popup.html
│   ├── popup.css
│   ├── popup.js
│   └── background.js
├── tests/
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Divyansh-ai11/PromptLite.git
cd PromptLite
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r backend/requirements.txt
```

### 4. Configure Gemini API key

Create a `.env` file inside the `backend/` directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your API key to GitHub.

### 5. Start the backend

```powershell
cd backend
uvicorn main:app --reload
```

Backend API: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

### 6. Install the Chrome extension

1. Open Chrome and visit `chrome://extensions/`.
2. Enable Developer mode.
3. Click Load unpacked.
4. Select the `extension/` folder.
5. Open PromptLite from the Chrome extensions menu.

## How It Works

1. Enter a prompt manually.
2. Select an optimization mode.
3. PromptLite analyzes the original prompt.
4. Redundant wording is identified.
5. Gemini generates an optimized version.
6. Validation checks whether important requirements are preserved.
7. Token estimates are compared.
8. Copy the optimized prompt.

## Optimization Modes

| Mode | Description |
|---|---|
| Light | Makes small improvements while preserving structure. |
| Balanced | Reduces unnecessary wording and improves clarity. |
| Aggressive | Attempts stronger compression while preserving essential requirements. |

## Evaluation

PromptLite includes a dataset of 100 prompts across six categories:

- Coding
- Education
- Research
- Business
- Content Writing
- Data Analysis

Evaluation metrics include token reduction, validation rate, acceptance rate, and category-wise performance.

Token counts are estimates using `tiktoken`, not exact Gemini token counts.

## Current Limitations

- Prompt validation uses heuristic checks and cannot guarantee complete semantic equivalence.
- Optimization depends on Gemini API availability.
- Token estimates may differ from the target model's actual tokenization.
- The evaluation dataset is included, but full-scale evaluation results should be verified before making performance claims.

## Future Improvements

- Improve semantic requirement validation.
- Expand automated testing.
- Improve evaluation across different prompt categories.
- Add support for additional AI providers.

## Author

**Divyansh-ai11**

[GitHub Repository](https://github.com/Divyansh-ai11/PromptLite)
