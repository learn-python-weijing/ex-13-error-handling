# Exercise 13 — Error Handling


def safe_divide(a, b):
    """Divide a by b.
    Raise ValueError with the message "Cannot divide by zero" if b is 0.
    """
    pass


def safe_index(lst, index):
    """Return lst[index].
    Return None if the index is out of range (instead of crashing).
    """
    pass


def parse_int(text):
    """Try to convert text to an integer.
    Return the integer if successful.
    Raise ValueError with message "Invalid integer: <text>" if it fails.
    """
    pass


def safe_get(d, key, default=None):
    """Return d[key], or default if the key doesn't exist.
    Do NOT use d.get() — implement it yourself using try/except.
    """
    pass


def validate_age(age):
    """Validate that age is a sensible human age.
    - Raise TypeError if age is not an integer
    - Raise ValueError if age is negative
    - Raise ValueError if age is greater than 150
    - Return age if it's valid
    """
    pass
