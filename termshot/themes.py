"""Built-in terminal themes for termshot rendering."""

from dataclasses import dataclass
from typing import Dict


@dataclass
class Theme:
    """Terminal color theme configuration."""
    name: str
    background: str
    foreground: str
    cursor: str
    selection: str
    black: str
    red: str
    green: str
    yellow: str
    blue: str
    magenta: str
    cyan: str
    white: str
    bright_black: str
    bright_red: str
    bright_green: str
    bright_yellow: str
    bright_blue: str
    bright_magenta: str
    bright_cyan: str
    bright_white: str
    title_bar: str
    title_text: str
    button_close: str
    button_minimize: str
    button_maximize: str


THEMES: Dict[str, Theme] = {
    "dracula": Theme(
        name="Dracula",
        background="#282a36",
        foreground="#f8f8f2",
        cursor="#f8f8f2",
        selection="#44475a",
        black="#21222c",
        red="#ff5555",
        green="#50fa7b",
        yellow="#f1fa8c",
        blue="#bd93f9",
        magenta="#ff79c6",
        cyan="#8be9fd",
        white="#f8f8f2",
        bright_black="#6272a4",
        bright_red="#ff6e6e",
        bright_green="#69ff94",
        bright_yellow="#ffffa5",
        bright_blue="#d6acff",
        bright_magenta="#ff92df",
        bright_cyan="#a4ffff",
        bright_white="#ffffff",
        title_bar="#21222c",
        title_text="#f8f8f2",
        button_close="#ff5555",
        button_minimize="#f1fa8c",
        button_maximize="#50fa7b",
    ),
    "monokai": Theme(
        name="Monokai",
        background="#272822",
        foreground="#f8f8f2",
        cursor="#f8f8f2",
        selection="#49483e",
        black="#272822",
        red="#f92672",
        green="#a6e22e",
        yellow="#f4bf75",
        blue="#66d9ef",
        magenta="#ae81ff",
        cyan="#a1efe4",
        white="#f8f8f2",
        bright_black="#75715e",
        bright_red="#f92672",
        bright_green="#a6e22e",
        bright_yellow="#f4bf75",
        bright_blue="#66d9ef",
        bright_magenta="#ae81ff",
        bright_cyan="#a1efe4",
        bright_white="#f9f8f5",
        title_bar="#1e1f1c",
        title_text="#f8f8f2",
        button_close="#f92672",
        button_minimize="#f4bf75",
        button_maximize="#a6e22e",
    ),
    "solarized": Theme(
        name="Solarized Dark",
        background="#002b36",
        foreground="#839496",
        cursor="#839496",
        selection="#073642",
        black="#073642",
        red="#dc322f",
        green="#859900",
        yellow="#b58900",
        blue="#268bd2",
        magenta="#d33682",
        cyan="#2aa198",
        white="#eee8d5",
        bright_black="#586e75",
        bright_red="#cb4b16",
        bright_green="#586e75",
        bright_yellow="#657b83",
        bright_blue="#839496",
        bright_magenta="#6c71c4",
        bright_cyan="#93a1a1",
        bright_white="#fdf6e3",
        title_bar="#073642",
        title_text="#839496",
        button_close="#dc322f",
        button_minimize="#b58900",
        button_maximize="#859900",
    ),
    "github-dark": Theme(
        name="GitHub Dark",
        background="#0d1117",
        foreground="#c9d1d9",
        cursor="#c9d1d9",
        selection="#161b22",
        black="#484f58",
        red="#ff7b72",
        green="#3fb950",
        yellow="#d29922",
        blue="#58a6ff",
        magenta="#bc8cff",
        cyan="#39c5cf",
        white="#b1bac4",
        bright_black="#6e7681",
        bright_red="#ffa198",
        bright_green="#56d364",
        bright_yellow="#e3b341",
        bright_blue="#79c0ff",
        bright_magenta="#d2a8ff",
        bright_cyan="#56d4dd",
        bright_white="#f0f6fc",
        title_bar="#010409",
        title_text="#c9d1d9",
        button_close="#ff7b72",
        button_minimize="#d29922",
        button_maximize="#3fb950",
    ),
    "nord": Theme(
        name="Nord",
        background="#2e3440",
        foreground="#d8dee9",
        cursor="#d8dee9",
        selection="#434c5e",
        black="#3b4252",
        red="#bf616a",
        green="#a3be8c",
        yellow="#ebcb8b",
        blue="#81a1c1",
        magenta="#b48ead",
        cyan="#88c0d0",
        white="#e5e9f0",
        bright_black="#4c566a",
        bright_red="#bf616a",
        bright_green="#a3be8c",
        bright_yellow="#ebcb8b",
        bright_blue="#81a1c1",
        bright_magenta="#b48ead",
        bright_cyan="#8fbcbb",
        bright_white="#eceff4",
        title_bar="#242933",
        title_text="#d8dee9",
        button_close="#bf616a",
        button_minimize="#ebcb8b",
        button_maximize="#a3be8c",
    ),
}


def get_theme(name: str) -> Theme:
    """Get a theme by name."""
    if name not in THEMES:
        available = ", ".join(THEMES.keys())
        raise ValueError(f"Unknown theme '{name}'. Available themes: {available}")
    return THEMES[name]


def list_themes() -> list:
    """Return list of available theme names."""
    return list(THEMES.keys())
