import pytest

import html2text_edgar

ITEMS = "<li>First</li><li>Second</li>"


@pytest.mark.parametrize(
    "html,expected",
    [
        (f"<ul>{ITEMS}</ul>", ["* First", "* Second"]),
        (f"<ol>{ITEMS}</ol>", ["1. First", "2. Second"]),
        (f'<ol type="a">{ITEMS}</ol>', ["a. First", "b. Second"]),
        (f'<ol type="A">{ITEMS}</ol>', ["A. First", "B. Second"]),
        (f'<ol type="i">{ITEMS}</ol>', ["i. First", "ii. Second"]),
        (f'<ol type="I">{ITEMS}</ol>', ["I. First", "II. Second"]),
        (f'<ol type="a" start="3">{ITEMS}</ol>', ["c. First", "d. Second"]),
        (f'<ol start="0">{ITEMS}</ol>', ["0. First", "1. Second"]),
        (f'<ol start="-1">{ITEMS}</ol>', ["-1. First", "0. Second"]),
        (f"<ol type>{ITEMS}</ol>", ["1. First", "2. Second"]),
        (f'<ol type="unknown">{ITEMS}</ol>', ["1. First", "2. Second"]),
        (
            f'<ol type="a"><li>Outer<ol type="i">{ITEMS}</ol></li><li>Next</li></ol>',
            ["a. Outer", "i. First", "ii. Second", "b. Next"],
        ),
    ],
)
def test_list_labels(html, expected):
    lines = html2text_edgar.html2text(html).splitlines()
    assert [line.strip() for line in lines if line.strip()] == expected
