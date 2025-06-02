def reverse_string(s):
    """
    Возвращает строку в обратном порядке.

    Args:
        s (str): Входная строка, которую нужно перевернуть.

    Returns:
        str: Перевернутая строка.

    Examples:
        >>> reverse_string("hello")
        'olleh'
        >>> reverse_string("Python")
        'nohtyP'
        >>> reverse_string("12345")
        '54321'
        >>> reverse_string("a")
        'a'
        >>> reverse_string("")
        ''
    """
    return s[::-1]


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
