#!/usr/bin/env python3
"""
Image Background Remover - CLI Tool

Usage:
    python app/main.py input.png output.png
"""

import sys
from rembg import remove, new_session
from PIL import Image


def remove_background(input_path: str, output_path: str):
    """Remove background from an image using u2netp (lightweight model)."""
    print(f"Processing: {input_path}")
    
    # Read input image
    with open(input_path, 'rb') as i:
        input_data = i.read()
    
    # Create session with u2netp model (lightweight, faster)
    session = new_session('u2netp')
    
    # Remove background
    output_data = remove(input_data, session=session)
    
    # Save output image
    with open(output_path, 'wb') as o:
        o.write(output_data)
    
    print(f"Saved: {output_path}")


def main():
    if len(sys.argv) != 3:
        print("Usage: python app/main.py <input_image> <output_image>")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    
    try:
        remove_background(input_path, output_path)
        print("✓ Background removed successfully!")
    except Exception as e:
        print(f"✗ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
