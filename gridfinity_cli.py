#!/usr/bin/env python3
"""
Gridfinity CLI Tool

Command-line interface for generating Gridfinity models.
"""

import argparse
import os
import sys
from gridfinity import GridfinityBin, GridfinityBaseplate, save_scad_file


def create_bin(args):
    """Create a Gridfinity bin."""
    print(f"Creating {args.width}x{args.depth} bin with height {args.height}mm...")
    
    bin_model = GridfinityBin(args.width, args.depth, args.height)
    scad_code = bin_model.generate_scad()
    
    # Generate filename if not provided
    if not args.output:
        args.output = f"bin_{args.width}x{args.depth}_{args.height}mm.scad"
    
    save_scad_file(args.output, scad_code)
    print(f"Generated: {args.output}")


def create_baseplate(args):
    """Create a Gridfinity baseplate."""
    print(f"Creating {args.width}x{args.depth} baseplate...")
    
    baseplate = GridfinityBaseplate(args.width, args.depth)
    scad_code = baseplate.generate_scad()
    
    # Generate filename if not provided
    if not args.output:
        args.output = f"baseplate_{args.width}x{args.depth}.scad"
    
    save_scad_file(args.output, scad_code)
    print(f"Generated: {args.output}")


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Generate Gridfinity models in OpenSCAD format",
        prog="gridfinity-cli"
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Bin command
    bin_parser = subparsers.add_parser('bin', help='Generate a storage bin')
    bin_parser.add_argument('width', type=int, help='Width in grid units')
    bin_parser.add_argument('depth', type=int, help='Depth in grid units')
    bin_parser.add_argument('height', type=float, help='Height in mm')
    bin_parser.add_argument('-o', '--output', help='Output filename (auto-generated if not specified)')
    bin_parser.set_defaults(func=create_bin)
    
    # Baseplate command
    baseplate_parser = subparsers.add_parser('baseplate', help='Generate a baseplate')
    baseplate_parser.add_argument('width', type=int, help='Width in grid units')
    baseplate_parser.add_argument('depth', type=int, help='Depth in grid units')
    baseplate_parser.add_argument('-o', '--output', help='Output filename (auto-generated if not specified)')
    baseplate_parser.set_defaults(func=create_baseplate)
    
    # Parse arguments
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 1
    
    # Validate grid dimensions
    if hasattr(args, 'width') and (args.width < 1 or args.width > 20):
        print("Error: Width must be between 1 and 20 grid units")
        return 1
    
    if hasattr(args, 'depth') and (args.depth < 1 or args.depth > 20):
        print("Error: Depth must be between 1 and 20 grid units")
        return 1
    
    if hasattr(args, 'height') and (args.height < 5 or args.height > 200):
        print("Error: Height must be between 5 and 200 mm")
        return 1
    
    # Create output directory if specified
    if args.output and os.path.dirname(args.output):
        os.makedirs(os.path.dirname(args.output), exist_ok=True)
    
    # Execute the command
    try:
        args.func(args)
        return 0
    except Exception as e:
        print(f"Error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())