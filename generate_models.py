#!/usr/bin/env python3
"""
Generate example Gridfinity models

This script demonstrates how to use the gridfinity module to generate
various Gridfinity storage solutions.
"""

import os
from gridfinity import GridfinityBin, GridfinityBaseplate, save_scad_file


def main():
    """Generate example Gridfinity models."""
    
    # Create output directory
    output_dir = "models"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    print("Generating Gridfinity models...")
    
    # Generate various bin sizes
    bin_configs = [
        (1, 1, 42, "small_bin_1x1"),
        (2, 1, 42, "medium_bin_2x1"), 
        (2, 2, 42, "large_bin_2x2"),
        (1, 1, 84, "tall_bin_1x1"),
        (3, 1, 60, "long_bin_3x1"),
    ]
    
    for width, depth, height, name in bin_configs:
        bin_model = GridfinityBin(width, depth, height)
        scad_code = bin_model.generate_scad()
        filename = os.path.join(output_dir, f"{name}.scad")
        save_scad_file(filename, scad_code)
    
    # Generate baseplates
    baseplate_configs = [
        (3, 3, "baseplate_3x3"),
        (4, 3, "baseplate_4x3"),
        (5, 5, "baseplate_5x5"),
    ]
    
    for width, depth, name in baseplate_configs:
        baseplate = GridfinityBaseplate(width, depth)
        scad_code = baseplate.generate_scad()
        filename = os.path.join(output_dir, f"{name}.scad")
        save_scad_file(filename, scad_code)
    
    print(f"\nGenerated {len(bin_configs) + len(baseplate_configs)} models in '{output_dir}/' directory")
    print("\nTo use these models:")
    print("1. Install OpenSCAD (https://openscad.org/)")
    print("2. Open any .scad file in OpenSCAD")
    print("3. Press F5 to preview or F6 to render")
    print("4. Export as STL for 3D printing")


if __name__ == "__main__":
    main()