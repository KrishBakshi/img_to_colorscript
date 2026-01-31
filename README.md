# Image to Colorscript

Convert images into beautiful colorscripts that can be displayed in your terminal using ANSI color codes.

## Features

- 🎨 **True Color Support**: Uses 24-bit ANSI colors for accurate color reproduction
- 📏 **Adjustable Width**: Control output size to fit your terminal
- 🎭 **Two Display Modes**: Background colors (default) or foreground colors with custom characters
- 🖼️ **Multiple Formats**: Supports all common image formats (PNG, JPG, GIF, etc.)
- ⚡ **Sharp Rendering**: Crisp, pixel-perfect output by default (no blur!)

## Installation

This project uses `uv` for dependency management. Install dependencies with:

```bash
uv sync
```

## Usage

### Basic Usage

```bash
python main.py image.jpg
```

### Advanced Options

```bash
# Specify custom width (higher = more detail)
python main.py image.png -w 200

# Use foreground colors with block character
python main.py photo.jpg --foreground

# Use smooth/blurred rendering (if you prefer)
python main.py logo.png -w 80 --smooth

# Adjust aspect ratio
python main.py image.jpg -w 100 -a 0.45
```

### Command-line Arguments

- `image` - Path to the image file (required)
- `-w, --width` - Output width in characters (default: 150)
- `-f, --foreground` - Use foreground colors instead of background colors
- `-c, --char` - Character to use in foreground mode (default: █)
- `-a, --aspect` - Aspect ratio adjustment factor (default: 0.5)
- `-s, --smooth` - Use smooth/blurred rendering instead of sharp (default: sharp)

### Examples

Display a photo with high detail:
```bash
python main.py photo.jpg -w 200
```

Create ASCII-style art with foreground colors:
```bash
python main.py logo.png --foreground --char "▓" -w 80
```

Use smooth rendering for artistic effect:
```bash
python main.py artwork.jpg -w 120 --smooth
```

## How It Works

1. **Image Loading**: Opens and converts the image to RGB format using Pillow
2. **Resizing**: Scales the image to fit the specified terminal width
3. **Color Conversion**: Converts each pixel to ANSI 24-bit true color codes
4. **Rendering**: Outputs colored characters/spaces that display the image in terminal

## Requirements

- Python >= 3.12
- Pillow >= 12.1.0
- A terminal that supports 24-bit ANSI colors (most modern terminals)

## Notes

- **Sharp vs Smooth**: By default, the script uses sharp/crisp rendering (NEAREST neighbor resampling) which prevents blur. Use `--smooth` for traditional smooth scaling if preferred.
- **Width matters**: Higher width values (150-250) provide more detail. The default is 150 characters.
- The aspect ratio adjustment (default 0.5) compensates for terminal characters being taller than they are wide
- Background mode (default) typically provides better color accuracy
- Foreground mode with block characters (█) can create interesting ASCII-art effects
- For best results, use terminals with true color support (iTerm2, kitty, Windows Terminal, etc.)

## License

MIT
