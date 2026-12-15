from app import greet

def test_greet():
    assert greet("Chief") == "Hello, Chief! Welcome to DevOps."

def test_greet_with_another_name():
    assert greet("Jenkins") == "Hello, Jenkins! Welcome to DevOps."