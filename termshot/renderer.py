"""Core rendering engine for terminal screenshots."""

from pathlib import Path
from typing import Optional, Union
from PIL import Image

from .themes import Theme, get_theme
from .formatter import parse_ansi, strip_ansi, highlight_syntax, detect_language
from .terminal import (
    render_terminal_frame,
    render_content_area,
    add_shadow,
    hex_to_rgb,
)


class Renderer:
    """Render terminal output to beautiful images."""

    def __init__(
        self,
        theme: Union[str, Theme] = "dracula",
        font_size: int = 14,
        line_height: int = 20,
        padding: int = 20,
        title: str = "Terminal",
        shadow: bool = True,
        language: Optional[str] = None,
    ):
        if isinstance(theme, str):
            self.theme = get_theme(theme)
        else:
            self.theme = theme

        self.font_size = font_size
        self.line_height = line_height
        self.padding = padding
        self.title = title
        self.shadow = shadow
        self.language = language

    def render_text(self, text: str) -> Image.Image:
        """Render text content to an image."""
        # Auto-detect language if not specified
        lang = self.language or detect_language(text)

        # Apply syntax highlighting if we detected a language
        if lang != "text":
            highlighted = highlight_syntax(text, lang)
            segments = parse_ansi(highlighted)
        else:
            segments = parse_ansi(text)

        # Calculate content dimensions
        max_line_width = self._estimate_max_line_width(segments)
        total_lines = sum(text.count('\n') for text, _ in segments) + len(segments)

        content_width = max(max_line_width + 40, 600)
        content_height = total_lines * self.line_height

        # Create terminal frame
        frame = render_terminal_frame(
            content_width=content_width,
            content_height=content_height,
            theme=self.theme,
            title=self.title,
            padding=self.padding,
        )

        # Render content
        frame = render_content_area(
            frame=frame,
            lines=segments,
            theme=self.theme,
            padding=self.padding,
            font_size=self.font_size,
            line_height=self.line_height,
        )

        # Add shadow if enabled
        if self.shadow:
            frame = add_shadow(frame)

        return frame

    def _estimate_max_line_width(self, segments: list) -> int:
        """Estimate the maximum line width in pixels."""
        # Rough estimate: ~8.4 pixels per character at 14pt
        char_width = self.font_size * 0.6
        max_width = 0

        for text, _ in segments:
            for line in text.split('\n'):
                line_width = int(len(line) * char_width)
                max_width = max(max_width, line_width)

        return max_width

    def save(
        self,
        text: str,
        output_path: Union[str, Path],
        format: str = "PNG",
    ) -> Path:
        """Render and save to a file."""
        output_path = Path(output_path)
        image = self.render_text(text)
        image.save(str(output_path), format=format)
        return output_path

    def render_file(self, file_path: Union[str, Path]) -> Image.Image:
        """Render a file's contents to an image."""
        file_path = Path(file_path)
        text = file_path.read_text(encoding='utf-8')

        if not self.language:
            ext_map = {
                '.py': 'python',
                '.js': 'javascript',
                '.ts': 'typescript',
                '.rs': 'rust',
                '.go': 'go',
                '.sh': 'bash',
                '.json': 'json',
                '.html': 'html',
                '.css': 'css',
                '.md': 'markdown',
                '.yaml': 'yaml',
                '.yml': 'yaml',
                '.toml': 'toml',
                '.sql': 'sql',
            }
            self.language = ext_map.get(file_path.suffix.lower())

        return self.render_text(text)
