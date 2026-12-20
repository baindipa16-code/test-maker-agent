# ❤️❤️❤️TEST MAKER UN LIMITED

A test-paper factory agent that produces complete, printable NEET (UG) mock test papers as finished PDFs.

## Features

- Authors original NEET-level questions across Physics, Chemistry, Botany, and Zoology
- Three-pass quality checking (self-review, independent blind solve, final verification)
- Produces print-ready PDFs with cover page, questions, answer key, and detailed solutions
- Supports up to 70 papers per run
- Works continuously for hours without stopping
- Chapter-wise mode available on request
- 10-16% figure questions by default
- Chapter list on cover page (subject-wise, numbered)

## Setup

1. Install the Mistral CLI: `curl -fsSL https://mistral.ai/cli/install.sh | bash`
2. Create a Mistral API key at https://console.mistral.ai/api-keys
3. Set your API key: `export MISTRAL_API_KEY="your-key-here"`
4. Install dependencies: `uv sync`
5. Run the agent: `uv run python main.py`

## Deploy to Mistral

```bash
mistral agents deploy
```

## Usage

Chat with the deployed agent:

```bash
mistral agents chat test-maker-un-limited
```

Example briefs:
- "Make me 2 test papers of 50 questions each, Physics and Chemistry"
- "Make a chapter-wise paper on Class 11 Chemistry, 4 questions per chapter, extreme hard"
- "Create 5 full NEET papers, 180 questions each"
