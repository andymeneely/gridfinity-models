#!/usr/bin/env python3
"""
Test script for gridfinity module

Simple tests to verify the gridfinity module works correctly.
"""

import os
import tempfile
from gridfinity import GridfinityBin, GridfinityBaseplate, save_scad_file


def test_gridfinity_bin():
    """Test GridfinityBin functionality."""
    print("Testing GridfinityBin...")
    
    try:
        # Test basic bin creation
        bin_model = GridfinityBin(2, 1, 42)
        assert bin_model.width_units == 2, f"Expected width_units=2, got {bin_model.width_units}"
        assert bin_model.depth_units == 1, f"Expected depth_units=1, got {bin_model.depth_units}"
        assert bin_model.height == 42, f"Expected height=42, got {bin_model.height}"
        assert bin_model.width == 84.0, f"Expected width=84.0, got {bin_model.width}"  # 2 * 42
        assert bin_model.depth == 42.0, f"Expected depth=42.0, got {bin_model.depth}"  # 1 * 42
        
        # Test SCAD generation
        scad_code = bin_model.generate_scad()
        assert "grid_size = 42.0" in scad_code, "grid_size = 42.0 not found in SCAD code"
        assert "width = 84.0" in scad_code, "width = 84.0 not found in SCAD code"
        assert "depth = 42.0" in scad_code, "depth = 42.0 not found in SCAD code"
        assert "bin_height = 42.0" in scad_code, "bin_height = 42.0 not found in SCAD code"
        assert "module bin_body()" in scad_code, "module bin_body() not found in SCAD code"
        
        print("✓ GridfinityBin tests passed")
    except Exception as e:
        print(f"❌ GridfinityBin test failed: {e}")
        raise


def test_gridfinity_baseplate():
    """Test GridfinityBaseplate functionality."""
    print("Testing GridfinityBaseplate...")
    
    try:
        # Test basic baseplate creation
        baseplate = GridfinityBaseplate(3, 3)
        assert baseplate.width_units == 3, f"Expected width_units=3, got {baseplate.width_units}"
        assert baseplate.depth_units == 3, f"Expected depth_units=3, got {baseplate.depth_units}"
        assert baseplate.width == 126.0, f"Expected width=126.0, got {baseplate.width}"  # 3 * 42
        assert baseplate.depth == 126.0, f"Expected depth=126.0, got {baseplate.depth}"  # 3 * 42
        
        # Test SCAD generation
        scad_code = baseplate.generate_scad()
        assert "grid_size = 42.0" in scad_code, "grid_size = 42.0 not found in SCAD code"
        assert "width = 126.0" in scad_code, "width = 126.0 not found in SCAD code"
        assert "depth = 126.0" in scad_code, "depth = 126.0 not found in SCAD code"
        assert "module magnet_hole()" in scad_code, "module magnet_hole() not found in SCAD code"
        assert "module grid_pattern()" in scad_code, "module grid_pattern() not found in SCAD code"
        
        print("✓ GridfinityBaseplate tests passed")
    except Exception as e:
        print(f"❌ GridfinityBaseplate test failed: {e}")
        raise


def test_file_generation():
    """Test file generation functionality."""
    print("Testing file generation...")
    
    try:
        with tempfile.TemporaryDirectory() as temp_dir:
            # Test bin file generation
            bin_model = GridfinityBin(1, 1, 42)
            test_file = os.path.join(temp_dir, "test_bin.scad")
            save_scad_file(test_file, bin_model.generate_scad())
            
            assert os.path.exists(test_file), f"File {test_file} was not created"
            
            # Verify file contents
            with open(test_file, 'r') as f:
                content = f.read()
                assert "Gridfinity model generated" in content, "Header comment not found in file"
                assert "module bin_body()" in content, "bin_body module not found in file"
        
        print("✓ File generation tests passed")
    except Exception as e:
        print(f"❌ File generation test failed: {e}")
        raise


def main():
    """Run all tests."""
    print("Running gridfinity module tests...\n")
    
    try:
        test_gridfinity_bin()
        test_gridfinity_baseplate()
        test_file_generation()
        
        print("\n🎉 All tests passed!")
        print("The gridfinity module is working correctly.")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        return 1
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())