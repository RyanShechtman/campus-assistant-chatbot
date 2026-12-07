# Campus Assistant Chatbot

An independent, AI-assisted Python project exploring classical natural language processing for a command-line campus FAQ assistant. It uses character-level TF-IDF (2–4 character n-grams), cosine similarity, a 0.3 intent-matching threshold, and keyword-based lookup of illustrative campus information. It is not an LLM or an official university information service.

## Run locally

```bash
python -m pip install -r requirements.txt
python campus_chatbot.py
```

## Tests

```bash
python -m unittest discover -v
```

## Limitations

The bot uses a small fixed set of examples and hardcoded FAQ responses. Campus details are illustrative and are not verified university information. The similarity threshold is heuristic, not calibrated confidence. This is a learning prototype, not a production chatbot.
