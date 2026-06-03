"""ANSI escape sequence parser and syntax highlighting."""

import re
from typing import List, Tuple
from pygments import highlight
from pygments.lexers import get_lexer_by_name, TextLexer
from pygments.formatters import Terminal256Formatter
from pygments.util import ClassNotFound

# ANSI escape code patterns
ANSI_ESCAPE = re.compile(r'\x1b\[[0-9;]*[a-zA-Z]')
ANSI_COLOR_MAP = {
    30: "black", 31: "red", 32: "green", 33: "yellow",
    34: "blue", 35: "magenta", 36: "cyan", 37: "white",
    90: "bright_black", 91: "bright_red", 92: "bright_green",
    93: "bright_yellow", 94: "bright_blue", 95: "bright_magenta",
    96: "bright_cyan", 97: "bright_white",
}


def parse_ansi(text: str) -> List[Tuple[str, str]]:
    """Parse ANSI escape codes and return styled text segments.

    Returns list of (text, color_name) tuples.
    """
    segments = []
    current_color = "foreground"
    pos = 0

    for match in ANSI_ESCAPE.finditer(text):
        # Add text before this escape
        if match.start() > pos:
            segment_text = text[pos:match.start()]
            if segment_text:
                segments.append((segment_text, current_color))

        # Parse the escape code
        code = match.group()
        if code == '\x1b[0m':
            current_color = "foreground"
        else:
            nums = re.findall(r'\d+', code[2:-1])
            for num in nums:
                n = int(num)
                if n in ANSI_COLOR_MAP:
                    current_color = ANSI_COLOR_MAP[n]
                elif n == 0:
                    current_color = "foreground"

        pos = match.end()

    # Add remaining text
    if pos < len(text):
        segments.append((text[pos:], current_color))

    return segments if segments else [(text, "foreground")]


def strip_ansi(text: str) -> str:
    """Remove all ANSI escape codes from text."""
    return ANSI_ESCAPE.sub('', text)


def highlight_syntax(code: str, language: str = "text") -> str:
    """Apply syntax highlighting to code using Pygments."""
    try:
        lexer = get_lexer_by_name(language)
    except ClassNotFound:
        lexer = TextLexer()

    formatter = Terminal256Formatter(style="monokai")
    return highlight(code, lexer, formatter)


def detect_language(text: str) -> str:
    """Attempt to detect the programming language of text content."""
    indicators = {
        "python": [r'def\s+\w+', r'import\s+\w+', r'from\s+\w+\s+import', r'class\s+\w+'],
        "javascript": [r'const\s+\w+', r'let\s+\w+', r'var\s+\w+', r'function\s+\w+', r'=>'],
        "typescript": [r'interface\s+\w+', r'type\s+\w+', r':\s*(string|number|boolean)'],
        "rust": [r'fn\s+\w+', r'let\s+mut\s+', r'impl\s+\w+', r'use\s+\w+'],
        "go": [r'func\s+\w+', r'package\s+\w+', r'import\s+\(', r':=\s*'],
        "bash": [r'#!/bin/(ba)?sh', r'\$\{?\w+', r'echo\s+', r'if\s*\[' ],
        "json": [r'^\s*[\{\[]', r'"\w+":\s*'],
        "html": [r'<html', r'<div', r'<span', r'</\w+>'],
        "css": [r'\w+\s*\{', r'[\.\#]\w+\s*\{', r'@media'],
    }

    for lang, patterns in indicators.items():
        for pattern in patterns:
            if re.search(pattern, text, re.MULTILINE):
                return lang

    return "text"
