# Copilot Bridge Chatbot

Small Django app with a single chat page that talks to the
[copilot-http-bridge](../copilot-http-bridge) VS Code extension.

## Run

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/.

## Use

1. Make sure the `copilot-http-bridge` extension is running (its Extension
   Development Host window open, server listening on `127.0.0.1:3939`).
2. Type a message and hit Send.

The bridge URL defaults to `http://127.0.0.1:3939/ask`; override with the
`BRIDGE_URL` environment variable if needed.
