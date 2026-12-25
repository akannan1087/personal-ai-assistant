# CoachDevOps AI Lab 01 – Personal AI Assistant

Build a beginner-friendly conversational assistant using Python, OpenAI's Responses API and Streamlit. It remembers recent messages in the current session and lets you personalize the chat with a name and learning goal.

- [Step-by-step tutorial](https://www.coachdevops.com/2026/12/build-first-personal-ai-assistant.html)
- [YouTube walkthrough](https://youtu.be/HAhkr2fyCas)
- [AI Lab 02 – Jenkins troubleshooting agent](https://github.com/akannan1087/jenkins-ai-agent)

## Prerequisites

Python 3.11+ (3.12 recommended), Git, internet access, and an OpenAI API key with API billing. No Docker, Jenkins or Kubernetes is required.

## Quick start

Clone the repository:

```bash
git clone https://github.com/akannan1087/personal-ai-assistant.git
cd personal-ai-assistant
```

If GitHub SSH is configured, use `git clone git@github.com:akannan1087/personal-ai-assistant.git` instead.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

### Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit your private `.env` to set the actual key from [OpenAI API keys](https://platform.openai.com/api-keys). Keep the model set to `gpt-4.1-mini` or select one available to your API project. Never commit the real key.

Run the assistant:

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

Open http://localhost:8501.

## Try it

1. Enter an optional name and learning goal.
2. Ask: "Help me plan my day. I have two hours to learn."
3. Say: "My favorite programming language is Python."
4. Ask: "What is my favorite programming language?"
5. Clear the conversation and repeat the last question.

Conversation memory is temporary; the app sends up to 12 recent messages with each request. Messages and optional personalization are sent to OpenAI, so avoid sensitive data. API usage is billed separately from ChatGPT. This lab is intended for local learning, not production deployment.

## Files

| File | Purpose |
| --- | --- |
| app.py | Streamlit UI and OpenAI Responses API |
| requirements.txt | Python dependencies |
| .env.example | Safe configuration template |
| .gitignore | Excludes secrets and local files |
| README.md | Setup and usage |

Learn • Build • Transform — CoachDevOps
