import pytest
from main import send, last_n, by_author, search, authors


def test_send_ok():
    messages = []
    send(messages, "Ann", "hello", "10:00")
    assert messages == [{"author": "Ann", "text": "hello", "time": "10:00"}]


def test_send_empty_text():
    with pytest.raises(ValueError, match="empty text"):
        send([], "Ann", "   ", "10:00")


def test_last_n():
    messages = [
        {"author": "A", "text": "1", "time": "1"},
        {"author": "B", "text": "2", "time": "2"},
        {"author": "C", "text": "3", "time": "3"},
    ]
    assert last_n(messages, 2) == messages[-2:]
    assert last_n(messages, 0) == []
    assert last_n(messages, 10) == messages


def test_last_n_negative():
    with pytest.raises(ValueError, match="n must be >= 0"):
        last_n([], -1)


def test_by_author():
    messages = [
        {"author": "Ann", "text": "hi", "time": "1"},
        {"author": "Bob", "text": "yo", "time": "2"},
        {"author": "Ann", "text": "again", "time": "3"},
    ]
    assert by_author(messages, "Ann") == [
        {"author": "Ann", "text": "hi", "time": "1"},
        {"author": "Ann", "text": "again", "time": "3"},
    ]
    assert by_author(messages, "Zoe") == []


def test_search():
    messages = [
        {"author": "Ann", "text": "Hello World", "time": "1"},
        {"author": "Bob", "text": "bye", "time": "2"},
    ]
    assert search(messages, "hello") == [messages[0]]
    assert search(messages, "NOPE") == []


def test_authors():
    messages = [
        {"author": "Bob", "text": "1", "time": "1"},
        {"author": "Ann", "text": "2", "time": "2"},
        {"author": "Bob", "text": "3", "time": "3"},
    ]
    assert authors(messages) == ["Ann", "Bob"]
    assert authors([]) == []
