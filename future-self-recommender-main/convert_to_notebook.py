#!/usr/bin/env python3
"""
Convert Python script to Jupyter Notebook
"""

import json
import sys
from pathlib import Path

def python_to_notebook(python_file, notebook_file):
    """Convert a Python script to Jupyter notebook format"""
    
    # Read the Python file
    with open(python_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Create notebook structure
    notebook = {
        "cells": [],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "name": "python",
                "version": "3.8.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    
    # Process the Python code
    current_cell = []
    in_code_block = False
    
    for line in lines:
        stripped_line = line.strip()
        
        # Handle markdown comments (lines starting with #)
        if stripped_line.startswith('# ') or stripped_line == '#':
            if in_code_block and current_cell:
                # Save previous code cell
                notebook["cells"].append({
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "outputs": [],
                    "source": current_cell
                })
                current_cell = []
                in_code_block = False
            
            # Add markdown cell
            markdown_content = stripped_line[1:].strip() if stripped_line.startswith('# ') else ""
            notebook["cells"].append({
                "cell_type": "markdown",
                "metadata": {},
                "source": [markdown_content + "\n"]
            })
        else:
            # Regular code line
            if not in_code_block:
                in_code_block = True
            current_cell.append(line)
    
    # Don't forget the last code cell
    if current_cell:
        notebook["cells"].append({
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": current_cell
        })
    
    # Write notebook file
    with open(notebook_file, 'w', encoding='utf-8') as f:
        json.dump(notebook, f, indent=2)
    
    print(f"Converted {python_file} to {notebook_file}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python convert_to_notebook.py <input.py> <output.ipynb>")
        sys.exit(1)
    
    python_file = sys.argv[1]
    notebook_file = sys.argv[2]
    
    if not Path(python_file).exists():
        print(f"Error: {python_file} not found")
        sys.exit(1)
    
    python_to_notebook(python_file, notebook_file)