# IqbalAI

An AI tutoring chatbot for school students. The tutor, "Mr. Potter", explains a
topic in small steps and checks that the student has understood before moving on,
instead of giving a lecture.

## Features

- **Step-by-step tutor** – short explanations with a question after each one. Uses
  Llama 3.3 70B through the Groq API.
- **Voice** – talk to the tutor with OpenAI's realtime API (optional).
- **Accounts** – email verification, password reset with a one-time code, hashed
  passwords. Each student uses their own Groq API key.
- **Chat history** – chats are saved and private to each account. Older messages in a
  long chat are summarised, and a chat can be downloaded as a Word file.
- **Survey** – students can rate the tutor from 1 to 10.

## Built with

Flask, SQLite, LangChain, Groq, Flask-Mail and Bootstrap. Docker Compose runs four
copies of the app behind nginx.

## Run it

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env          # then fill it in, see below
python run.py
```

Then open http://localhost:5000. The database is created on the first start.

### Settings in `.env`

| Name | Needed for |
| --- | --- |
| `SECRET_KEY` | Always. It signs the login cookie, and the app does not start without it. |
| `MAIL_USERNAME`, `MAIL_PASSWORD` | Sign-up and password reset emails. The mail server is set in `app/config.py`. |
| `OPENAI_API_KEY` | Voice only. |
| `TRUSTED_HOSTS` | Running on your own domain: the host names the app answers to, separated by commas. |

### With Docker

```bash
docker-compose up --build
```

Set `FLASK_DEBUG=1` first if you want the app to reload while you edit the code.

## Tests

```bash
pip install -r tests/requirements.txt
pytest
```

The tests use a throwaway database and stand-ins for the AI libraries, so they need
no API keys.

## Project layout

```
app/
├── routes/      # pages and API endpoints
├── services/    # chat and prompt logic
├── models/      # database access, Groq client, vector store
└── utils/       # database setup, login check, constants
templates/       # HTML pages
tests/           # accounts, chat privacy, survey
```
