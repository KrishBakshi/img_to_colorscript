#!/usr/bin/env python3
"""
Image to Colorscript Converter
Converts images to colorful terminal output using ANSI escape codes
"""

import argparse
import sys
from pathlib import Path
from PIL import Image


def rgb_to_ansi(r: int, g: int, b: int, background: bool = False) -> str:
    """
    Convert RGB values to ANSI 24-bit true color escape code.
    
    Args:
        r: Red value (0-255)
        g: Green value (0-255)
        b: Blue value (0-255)
        background: If True, sets background color; if False, sets foreground color
    
    Returns:
        ANSI escape code string
    """
    if background:
        return f"\033[48;2;{r};{g};{b}m"
    return f"\033[38;2;{r};{g};{b}m"


def reset_color() -> str:
    """Return ANSI reset code."""
    return "\033[0m"


def image_to_colorscript(
    image_path: str,
    width: int = 150,
    use_background: bool = True,
    char: str = "█",
    aspect_ratio: float = 0.5,
    sharp: bool = True
) -> str:
    """
    Convert an image to a colorscript string.
    
    Args:
        image_path: Path to the image file
        width: Target width in characters (default: 150)
        use_background: Use background colors instead of foreground (default: True)
        char: Character to use for foreground mode (default: █)
        aspect_ratio: Height adjustment factor for terminal characters (default: 0.5)
        sharp: Use sharp/crisp rendering instead of smooth (default: True)
    
    Returns:
        Colorscript string with ANSI codes
    """
    try:
        # Open and convert image to RGB
        img = Image.open(image_path)
        img = img.convert('RGB')
        
        # Calculate new dimensions
        original_width, original_height = img.size
        new_width = width
        new_height = int((original_height / original_width) * width * aspect_ratio)
        
        # Resize image with appropriate resampling method
        # NEAREST for sharp, crisp pixels; LANCZOS for smooth but potentially blurry
        if sharp:
            img = img.resize((new_width, new_height), Image.Resampling.NEAREST)
        else:
            img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # Convert to colorscript
        output = []
        pixels = img.load()
        
        for y in range(new_height):
            line = []
            for x in range(new_width):
                r, g, b = pixels[x, y]
                
                if use_background:
                    # Use background color with space character
                    line.append(f"{rgb_to_ansi(r, g, b, background=True)} {reset_color()}")
                else:
                    # Use foreground color with specified character
                    line.append(f"{rgb_to_ansi(r, g, b, background=False)}{char}{reset_color()}")
            
            output.append(''.join(line))
        
        return '\n'.join(output)
    
    except FileNotFoundError:
        print(f"Error: Image file '{image_path}' not found.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error processing image: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(
        description="Convert images to colorscripts for terminal display",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s image.jpg
  %(prog)s image.png -w 200
  %(prog)s photo.jpg -w 100 --foreground
  %(prog)s logo.png -w 80 --smooth
        """
    )
    
    parser.add_argument(
        'image',
        type=str,
        help='Path to the image file'
    )
    
    parser.add_argument(
        '-w', '--width',
        type=int,
        default=150,
        help='Output width in characters (default: 150)'
    )
    
    parser.add_argument(
        '-f', '--foreground',
        action='store_true',
        help='Use foreground colors instead of background colors'
    )
    
    parser.add_argument(
        '-c', '--char',
        type=str,
        default='█',
        help='Character to use in foreground mode (default: █)'
    )
    
    parser.add_argument(
        '-a', '--aspect',
        type=float,
        default=0.5,
        help='Aspect ratio adjustment (default: 0.5)'
    )
    
    parser.add_argument(
        '-s', '--smooth',
        action='store_true',
        help='Use smooth/blurred rendering instead of sharp (default: sharp)'
    )
    
    args = parser.parse_args()
    
    # Validate image path
    if not Path(args.image).exists():
        print(f"Error: Image file '{args.image}' does not exist.", file=sys.stderr)
        sys.exit(1)
    
    # Generate and print colorscript
    colorscript = image_to_colorscript(
        args.image,
        width=args.width,
        use_background=not args.foreground,
        char=args.char,
        aspect_ratio=args.aspect,
        sharp=not args.smooth
    )
    
    print(colorscript)


if __name__ == "__main__":
    main()
