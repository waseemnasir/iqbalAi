"""Accounts are protected and one student can never reach another student's chats."""
import importlib
import re

import pytest

from app import mail
from app.models.models import ChatModel, UserModel
from app.routes import auth
from app.utils.db import get_db


def add_user(app, name, password='secret-pass'):
    with app.app_context():
        UserModel.create_user(name, f'{name}@example.com', password, '9', 'English', 'groq-key')


def login(app, name, password='secret-pass'):
    client = app.test_client()
    client.post('/login', data={'useremail': f'{name}@example.com', 'password': password})
    return client


def logged_in(client):
    return client.get('/check_session').status_code == 200


def stored_password(app, name):
    with app.app_context():
        return UserModel.get_user_by_email(f'{name}@example.com')['password']


def test_chats_are_private(app, monkeypatch):
    monkeypatch.setattr(ChatModel, 'generate_response', lambda self, **kwargs: 'Hello from Mr. Potter')
    add_user(app, 'sara')
    add_user(app, 'ali')
    sara, ali = login(app, 'sara'), login(app, 'ali')
    chat = sara.post('/chat', json={'input': 'my private question'}).get_json()['conversation_id']

    assert ali.get(f'/get_messages/{chat}').status_code == 404
    assert ali.get(f'/download_chat/{chat}').status_code == 404
    assert ali.post('/chat', json={'input': 'let me in', 'conversation_id': chat}).status_code == 404

    messages = [m['message'] for m in sara.get(f'/get_messages/{chat}').get_json()]
    assert messages == ['my private question', 'Hello from Mr. Potter']


def test_voice_session_needs_a_login(app, monkeypatch):
    calls = []
    monkeypatch.setenv('OPENAI_API_KEY', 'not-a-real-key')
    monkeypatch.setattr(auth.requests, 'post', lambda *args, **kwargs: calls.append(args))
    assert app.test_client().get('/session').status_code == 302
    assert calls == []


def test_passwords_are_hashed(app):
    add_user(app, 'sara')
    assert stored_password(app, 'sara').startswith('scrypt:')
    assert logged_in(login(app, 'sara'))
    assert not logged_in(login(app, 'sara', 'wrong'))


def test_older_accounts_are_upgraded_at_login(app):
    add_user(app, 'sara')
    with app.app_context():
        get_db().execute("UPDATE users SET password = 'old-pass'")
        get_db().commit()
    assert not logged_in(login(app, 'sara', 'wrong'))
    assert logged_in(login(app, 'sara', 'old-pass'))
    assert stored_password(app, 'sara').startswith('scrypt:')
    assert logged_in(login(app, 'sara', 'old-pass'))


@pytest.mark.parametrize('wrong_guesses, works', [(4, True), (5, False)])
def test_reset_code_locks_after_five_wrong_guesses(app, wrong_guesses, works):
    add_user(app, 'sara')
    client = app.test_client()
    with mail.record_messages() as outbox:
        client.post('/forgot_password', data={'useremail': 'sara@example.com'})
    code = re.search(r'\d{6}', outbox[0].body).group()
    wrong = '000000' if code != '000000' else '111111'
    for otp in [wrong] * wrong_guesses + [code]:
        client.post('/reset_password', data={'useremail': 'sara@example.com', 'otp': otp,
                                             'new_password': 'new-pass', 'confirm_password': 'new-pass'})
    assert logged_in(login(app, 'sara', 'new-pass')) is works


def test_registration_needs_the_emailed_link(app):
    with mail.record_messages() as outbox:
        app.test_client().post('/register_email', data={'useremail': 'sara@example.com'})
    link = re.search(r'/verify_email/\S+', outbox[0].body).group()
    form = {'useremail': 'sara@example.com', 'username': 'sara', 'password': 'secret-pass',
            'class_standard': '9', 'medium': 'English', 'groq_api_key': 'groq-key'}

    assert b'Email not verified' in app.test_client().post('/register', data=form).data

    owner = app.test_client()
    owner.get(link)
    assert owner.post('/register', data=form).status_code == 302
    assert logged_in(login(app, 'sara'))


def test_unknown_host_is_refused(app):
    assert app.test_client().get('/login').status_code == 200
    assert app.test_client().get('/login', base_url='http://evil.example').status_code == 400


def test_app_will_not_start_without_a_secret_key(monkeypatch):
    monkeypatch.delenv('SECRET_KEY')
    monkeypatch.setattr('dotenv.load_dotenv', lambda *args, **kwargs: None)
    with pytest.raises(RuntimeError, match='SECRET_KEY'):
        importlib.reload(importlib.import_module('app.config'))
