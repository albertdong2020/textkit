from textkit.strings import slugify, truncate, word_count


def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_leading_symbols():
    assert slugify("  --Already Clean") == "already-clean"


def test_word_count_irregular_whitespace():
    assert word_count("one  two\tthree\nfour") == 4


def test_word_count_empty():
    assert word_count("   ") == 0


def test_word_count_repeated_separators():
    assert word_count("a\t\tb") == 2
    assert word_count("  lead and trail  ") == 3
    assert word_count("x\n\ny\r\nz") == 3


def test_truncate():
    assert truncate("abcdefghij", 6) == "abc..."
    assert truncate("short", 10) == "short"
