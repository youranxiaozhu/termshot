"""Command-line interface for termshot."""

import sys
import argparse
from pathlib import Path

from . import __version__
from .renderer import Renderer
from .themes import list_themes


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        prog="termshot",
        description="Turn terminal output into beautiful shareable images.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
  echo "Hello, World!" | termshot
  termshot --file script.py --theme dracula
  termshot --file output.log --theme nord --title "Server Log"
  cat README.md | termshot --theme github-dark --output readme.png
""",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    parser.add_argument(
        "-f", "--file",
        type=Path,
        help="Input file to render (instead of stdin)",
    )

    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=Path("termshot.png"),
        help="Output file path (default: termshot.png)",
    )

    parser.add_argument(
        "-t", "--theme",
        choices=list_themes(),
        default="dracula",
        help="Color theme (default: dracula)",
    )

    parser.add_argument(
        "--title",
        default="Terminal",
        help="Terminal window title (default: Terminal)",
    )

    parser.add_argument(
        "--font-size",
        type=int,
        default=14,
        help="Font size in pixels (default: 14)",
    )

    parser.add_argument(
        "--no-shadow",
        action="store_true",
        help="Disable drop shadow effect",
    )

    parser.add_argument(
        "--language",
        help="Force syntax highlighting language",
    )

    parser.add_argument(
        "--format",
        choices=["PNG", "SVG"],
        default="PNG",
        help="Output format (default: PNG)",
    )

    parser.add_argument(
        "--list-themes",
        action="store_true",
        help="List available themes and exit",
    )

    return parser.parse_args()


def read_input(args: argparse.Namespace) -> str:
    """Read input from file or stdin."""
    if args.file:
        if not args.file.exists():
            print(f"Error: File not found: {args.file}", file=sys.stderr)
            sys.exit(1)
        return args.file.read_text(encoding='utf-8')

    if sys.stdin.isatty():
        print("Error: No input provided. Pipe text or use --file.", file=sys.stderr)
        print("Example: echo 'Hello' | termshot", file=sys.stderr)
        sys.exit(1)

    return sys.stdin.read()


def main():
    """Main entry point for termshot CLI."""
    args = parse_args()

    if args.list_themes:
        print("Available themes:")
        for theme in list_themes():
            print(f"  - {theme}")
        return

    text = read_input(args)

    if not text.strip():
        print("Error: Empty input.", file=sys.stderr)
        sys.exit(1)

    renderer = Renderer(
        theme=args.theme,
        font_size=args.font_size,
        title=args.title,
        shadow=not args.no_shadow,
        language=args.language,
    )

    output_path = renderer.save(
        text=text,
        output_path=args.output,
        format=args.format,
    )

    print(f"Saved to {output_path}")


if __name__ == "__main__":
    main()
