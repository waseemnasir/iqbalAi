"""Test setup: a throwaway database, no emails sent, and stand-ins for the heavy AI libraries."""
import os
import sys
from unittest.mock import MagicMock

import pytest

os.environ['SECRET_KEY'] = 'only-for-tests'


class FakeGroq:
    def __init__(self, *args, **kwargs):
        pass


sys.modules['groq'] = MagicMock(Groq=FakeGroq)
for name in ('langchain_groq', 'langchain_nomic', 'langchain_community', 'langchain_community.vectorstores',
             'langchain_community.embeddings', 'langchain_community.embeddings.fastembed', 'tiktoken'):
    sys.modules[name] = MagicMock()


@pytest.fixture
def app(tmp_path, monkeypatch):
    from app import create_app
    from app.config import Config
    monkeypatch.setattr(Config, 'DATABASE', str(tmp_path / 'test.db'))
    monkeypatch.setattr(Config, 'MAIL_SUPPRESS_SEND', True, raising=False)
    app = create_app()
    app.config['SESSION_COOKIE_SECURE'] = False  # the test client uses plain HTTP
    return app
