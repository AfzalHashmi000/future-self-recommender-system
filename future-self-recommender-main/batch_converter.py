#!/usr/bin/env python3
"""
Batch convert all Python files in a directory and subdirectories to Jupyter notebooks
"""

import os
import sys
from pathlib import Path

def batch_convert(root_directory="."):
    """Convert all .py files in directory and subdirectories to .ipynb notebooks"""
    
    # Import the converter function
    from enhanced_converter import enhanced_python_to_notebook
    
    root_directory = Path(root_directory)
    
    if not root_directory.exists():
        print(f"❌ Directory {root_directory} not found")
        return
    
    # Find all Python files recursively, excluding virtual environments
    python_files = []
    for py_file in root_directory.rglob("*.py"):
        # Skip files in virtual environments and cache directories
        if any(part in str(py_file) for part in ['.venv', 'venv', '__pycache__', '.git']):
            continue
        python_files.append(py_file)
    
    if not python_files:
        print("❌ No Python files found in directory and subdirectories")
        return
    
    print(f"📁 Found {len(python_files)} Python files:")
    for py_file in python_files:
        print(f"   - {py_file.relative_to(root_directory)}")
    
    print("\n🔄 Starting conversion...")
    
    successful = 0
    failed = 0
    
    for py_file in python_files:
        # Skip the converter scripts themselves
        if py_file.name in ["convert_to_notebook.py", "enhanced_converter.py", "batch_converter.py"]:
            print(f"   Skipping converter script: {py_file.name}")
            continue
            
        # Create notebook file with the same relative path structure
        relative_path = py_file.relative_to(root_directory)
        notebook_file = root_directory / f"{relative_path.with_suffix('.ipynb')}"
        
        # Create parent directories if they don't exist
        notebook_file.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            print(f"   Converting: {relative_path}")
            enhanced_python_to_notebook(str(py_file), str(notebook_file))
            successful += 1
        except Exception as e:
            print(f"❌ Failed to convert {py_file.name}: {e}")
            failed += 1
    
    print(f"\n✅ Conversion complete!")
    print(f"   Successful: {successful}")
    print(f"   Failed: {failed}")

if __name__ == "__main__":
    directory = sys.argv[1] if len(sys.argv) > 1 else "."
    batch_convert(directory)