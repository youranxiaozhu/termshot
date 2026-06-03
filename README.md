# Termshot

[![PyPI version](https://img.shields.io/pypi/v/termshot.svg)](https://pypi.org/project/termshot/)
[![Python versions](https://img.shields.io/pypi/pyversions/termshot.svg)](https://pypi.org/project/termshot/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Downloads](https://img.shields.io/pypi/dm/termshot.svg)](https://pypi.org/project/termshot/)

Turn terminal output into beautiful shareable images.

## Features

- **Pipe or file input** - Capture stdin or render files directly
- **Multiple themes** - Dracula, Monokai, Solarized, GitHub Dark, Nord
- **Syntax highlighting** - Auto-detect language or specify manually
- **Terminal decorations** - macOS-style window with traffic light buttons
- **Drop shadows** - Professional-looking screenshots
- **PNG/SVG output** - High-quality raster or vector output

## Installation

```bash
pip install termshot
```

Or with [pipx](https://pypa.github.io/pipx/):

```bash
pipx install termshot
```

## Quick Start

```bash
# Pipe terminal output
echo "Hello, World!" | termshot

# Render a file
termshot --file script.py --theme dracula

# Custom title and theme
cat server.log | termshot --theme nord --title "Server Logs"

# Save to specific location
termshot --file README.md --output docs/readme.png --theme github-dark
```

## Themes Gallery

### Dracula (default)
![Dracula theme](https://via.placeholder.com/600x200/282a36/f8f8f2?text=Dracula)

### Monokai
![Monokai theme](https://via.placeholder.com/600x200/272822/f8f8f2?text=Monokai)

### Solarized Dark
![Solarized theme](https://via.placeholder.com/600x200/002b36/839496?text=Solarized)

### GitHub Dark
![GitHub Dark theme](https://via.placeholder.com/600x200/0d1117/c9d1d9?text=GitHub+Dark)

### Nord
![Nord theme](https://via.placeholder.com/600x200/2e3440/d8dee9?text=Nord)

## Usage

```
termshot [OPTIONS]

Options:
  -f, --file PATH        Input file to render (instead of stdin)
  -o, --output PATH      Output file path (default: termshot.png)
  -t, --theme THEME      Color theme (default: dracula)
  --title TEXT            Terminal window title (default: Terminal)
  --font-size INT         Font size in pixels (default: 14)
  --no-shadow             Disable drop shadow effect
  --language LANG         Force syntax highlighting language
  --format FORMAT         Output format: PNG or SVG (default: PNG)
  --list-themes           List available themes and exit
  --version               Show version and exit
```

## Examples

### Capture command output
```bash
ls -la | termshot --theme monokai --title "Directory Listing"
```

### Render source code
```bash
termshot --file main.py --theme github-dark --language python
```

### Use in CI/CD
```bash
pytest --tb=short 2>&1 | termshot --title "Test Results" --output test-results.png
```

## Supported Languages

Auto-detected for syntax highlighting:

- Python, JavaScript, TypeScript
- Rust, Go, Bash
- JSON, HTML, CSS
- And many more via Pygments

## Development

```bash
git clone https://github.com/zhuchaojie/termshot.git
cd termshot
pip install -e ".[dev]"
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
