import json
import urllib.error
import urllib.request

from django.conf import settings
from django.contrib import messages
from django.shortcuts import redirect, render

SESSION_HISTORY_KEY = 'bridge_history'


def _call_bridge(prompt):
    payload = json.dumps({'prompt': prompt}).encode('utf-8')
    req = urllib.request.Request(
        settings.BRIDGE_URL,
        data=payload,
        method='POST',
        headers={'Content-Type': 'application/json'},
    )
    try:
        with urllib.request.urlopen(req, timeout=settings.BRIDGE_TIMEOUT_SECONDS) as resp:
            body = json.loads(resp.read().decode('utf-8'))
            return body.get('reply', ''), None
    except urllib.error.HTTPError as exc:
        try:
            body = json.loads(exc.read().decode('utf-8'))
            detail = body.get('error', exc.reason)
        except (ValueError, UnicodeDecodeError):
            detail = exc.reason
        return None, f'Bridge returned {exc.code}: {detail}'
    except urllib.error.URLError as exc:
        return None, (
            f'Could not reach the bridge at {settings.BRIDGE_URL} ({exc.reason}). '
            'Is the Extension Development Host window running?'
        )


def index(request):
    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'send':
            prompt = request.POST.get('prompt', '').strip()
            if not prompt:
                return redirect('chat:index')

            history = request.session.get(SESSION_HISTORY_KEY, [])
            history.append({'role': 'user', 'content': prompt})

            reply, error = _call_bridge(prompt)
            if error:
                messages.error(request, error)
            else:
                history.append({'role': 'assistant', 'content': reply})

            request.session[SESSION_HISTORY_KEY] = history
            request.session.modified = True
            return redirect('chat:index')

        if action == 'clear':
            request.session.pop(SESSION_HISTORY_KEY, None)
            return redirect('chat:index')

    context = {
        'history': request.session.get(SESSION_HISTORY_KEY, []),
        'bridge_url': settings.BRIDGE_URL,
    }
    return render(request, 'chat/index.html', context)
