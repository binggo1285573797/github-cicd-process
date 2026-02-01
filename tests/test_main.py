import pytest
from src.main import process_command

def test_greet():
    assert process_command({"action": "greet", "name": "World"}) == "Hello, World!"

def test_calculate():
    assert process_command({"action": "calculate", "value": 2}) == "Result: 50.0"

def test_calculate_zero():
    # This should fail or raise error, strictly checking behavior
    with pytest.raises(ZeroDivisionError):
        process_command({"action": "calculate", "value": 0})
