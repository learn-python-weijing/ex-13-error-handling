# Exercise 13 — Error Handling

## What you'll learn
- `try` / `except` blocks
- Raising exceptions with `raise`
- Writing functions that fail gracefully
- Common exception types: `ValueError`, `TypeError`, `KeyError`, `IndexError`

## Your task

Implement each function in `solution.py`.

## How to run the tests

```bash
pytest
```

## Key concepts

```python
# Catching an error:
try:
    result = int("not a number")
except ValueError:
    print("That wasn't a valid number!")

# Raising an error:
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
```

## Hints
- Use `except ExceptionType as e:` to capture the error message
- You can raise multiple types of exceptions from one function
- `pytest.raises(ValueError)` is how tests check that your function raises the right error
