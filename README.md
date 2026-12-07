# Campus Assistant Chatbot

An independent personal project exploring lightweight natural language processing in Python, developed with AI assistance. The command-line chatbot classifies user intent and provides simple campus FAQ responses without an LLM or external API.

## How it works

- Character-level TF-IDF vectorization (2–4 character n-grams) of example phrases.
- Cosine similarity to select the closest example and its intent; scores below 0.3 fall back to an unknown intent.
- Five known intent categories: greeting, goodbye, help, information request and gratitude.
- Keyword matching against a small, hardcoded FAQ dictionary for information requests.

## Run locally

```bash
python -m pip install -r requirements.txt
python campus_chatbot.py
```

Example interaction:

```text
Bot: Hello! I am a basic campus assistant chatbot.
You: hello
Bot: Hello, how can I help you today?
You: where is the library
Bot: The library is accessible at all times, located in the center of campus.
You: bye
Bot: Goodbye!
```

The campus answers are illustrative placeholders, not verified university information. Do not rely on them for real campus services.

## Tests

```bash
python -m unittest discover -v
```

The added portfolio smoke tests check representative intent inputs, FAQ handling and a complete command-line interaction. They are not an independent accuracy benchmark or an evaluation of robustness on unseen data. The original project source is preserved; the README, requirements file and smoke tests were added with AI assistance for portfolio publication.

## Limitations

The small phrase bank and fixed similarity threshold can misclassify unusual inputs. FAQ selection uses substring matching and cannot answer questions outside the supplied dictionary. This is classical NLP, not a generative chatbot, deployed service or trained language model. The dependencies listed are the versions used for the portfolio smoke tests, not necessarily the original development environment.
