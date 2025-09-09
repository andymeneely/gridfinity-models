# Gridfinity Models
My own models for GridFinity - Python scripts for generating 3D printable Gridfinity storage solutions

## Overview

This repository contains Python scripts that generate OpenSCAD code for Gridfinity models. Gridfinity is a modular storage system with standardized 42mm x 42mm grid units that snap together for organized storage.

## Features

- **GridfinityBin**: Generate storage bins of various sizes
- **GridfinityBaseplate**: Generate baseplates with magnet and screw holes
- **Modular Design**: Easy to extend and customize
- **Standard Compliance**: Follows Gridfinity dimensional standards

## Quick Start

### Prerequisites

- Python 3.6+
- [OpenSCAD](https://openscad.org/) for viewing and rendering models

### Generate Models

1. Clone this repository
2. Run the example generator:

```bash
python generate_models.py
```

This will create a `models/` directory with various Gridfinity components:

- `small_bin_1x1.scad` - 1x1 grid unit bin
- `medium_bin_2x1.scad` - 2x1 grid unit bin  
- `large_bin_2x2.scad` - 2x2 grid unit bin
- `tall_bin_1x1.scad` - Tall 1x1 grid unit bin
- `long_bin_3x1.scad` - Long 3x1 grid unit bin
- `baseplate_3x3.scad` - 3x3 grid baseplate
- `baseplate_4x3.scad` - 4x3 grid baseplate
- `baseplate_5x5.scad` - 5x5 grid baseplate

### Using the Generated Models

1. Install [OpenSCAD](https://openscad.org/)
2. Open any `.scad` file in OpenSCAD
3. Press F5 to preview or F6 to render
4. Export as STL for 3D printing

## Custom Models

You can create custom models using the Python API:

```python
from gridfinity import GridfinityBin, GridfinityBaseplate, save_scad_file

# Create a custom bin (width=2, depth=3, height=60mm)
custom_bin = GridfinityBin(width_units=2, depth_units=3, height=60)
scad_code = custom_bin.generate_scad()
save_scad_file("my_custom_bin.scad", scad_code)

# Create a custom baseplate (5x2 grid)
custom_baseplate = GridfinityBaseplate(width_units=5, depth_units=2)
scad_code = custom_baseplate.generate_scad()
save_scad_file("my_custom_baseplate.scad", scad_code)
```

## Gridfinity Standards

This implementation follows the Gridfinity standard specifications:

- **Grid Size**: 42mm x 42mm per unit
- **Base Height**: 7mm
- **Wall Thickness**: 1.2mm  
- **Corner Radius**: 3.75mm
- **Stacking Lip**: 1.8mm high, 2mm wide
- **Magnet Holes**: 6.5mm diameter, 2.4mm deep
- **Screw Holes**: 3mm diameter

## Testing

Run the test suite to verify everything works:

```bash
python test_gridfinity.py
```

## File Structure

```
gridfinity-models/
├── gridfinity.py           # Core Gridfinity classes and functions
├── generate_models.py      # Example model generator script
├── test_gridfinity.py      # Test suite
├── requirements.txt        # Python dependencies
├── models/                 # Generated OpenSCAD files
└── README.md              # This file
```

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## License

MIT License - see LICENSE file for details.
