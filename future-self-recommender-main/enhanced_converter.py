#!/usr/bin/env python3
"""
Enhanced Python to Jupyter Notebook Converter
Better handling of docstrings and comments
"""

import json
import ast
import sys
from pathlib import Path

def enhanced_python_to_notebook(python_file, notebook_file):
    """Convert Python script to Jupyter notebook with better formatting"""
    
    with open(python_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Parse the Python code to understand structure
    try:
        tree = ast.parse(content)
    except SyntaxError as e:
        print(f"Warning: Could not parse Python syntax: {e}")
        tree = None
    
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
                "codemirror_mode": {"name": "ipython", "version": 3},
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.8.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    
    # Split content into lines
    lines = content.split('\n')
    
    # Add title cell
    notebook["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [f"# {Path(python_file).stem.replace('_', ' ').title()}\n\n"]
    })
    
    # Add description cell
    notebook["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["This notebook was automatically converted from a Python script.\n"]
    })
    
    # Process the code
    current_cell_lines = []
    
    for i, line in enumerate(lines):
        stripped_line = line.strip()
        
        # Skip empty lines at the start of a cell
        if not stripped_line and not current_cell_lines:
            continue
            
        # If we encounter a docstring or major comment section, create a markdown cell
        if (stripped_line.startswith('"""') and len(stripped_line) > 3) or \
           (stripped_line.startswith("'''") and len(stripped_line) > 3) or \
           (stripped_line.startswith('# ') and len(stripped_line) > 2):
            
            # Save previous code cell if it exists
            if current_cell_lines:
                notebook["cells"].append({
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "outputs": [],
                    "source": current_cell_lines + ['\n']
                })
                current_cell_lines = []
            
            # Handle docstrings
            if stripped_line.startswith('"""') or stripped_line.startswith("'''"):
                # Multi-line docstring - find the end
                docstring_lines = [line]
                j = i + 1
                while j < len(lines):
                    next_line = lines[j].strip()
                    docstring_lines.append(lines[j])
                    if (next_line.endswith('"""') and next_line != '"""') or \
                       (next_line.endswith("'''") and next_line != "'''"):
                        break
                    j += 1
                
                # Convert docstring to markdown
                doc_content = '\n'.join(docstring_lines)
                # Remove the triple quotes
                doc_content = doc_content.replace('"""', '').replace("'''", '')
                markdown_lines = ['# ' + line if line.strip() else '' for line in doc_content.split('\n')]
                
                notebook["cells"].append({
                    "cell_type": "markdown",
                    "metadata": {},
                    "source": markdown_lines + ['\n']
                })
                
                # Skip the processed lines
                i = j
                continue
                
            # Handle regular comments
            elif stripped_line.startswith('# '):
                comment_content = stripped_line[2:]  # Remove '# '
                notebook["cells"].append({
                    "cell_type": "markdown",
                    "metadata": {},
                    "source": [comment_content + '\n']
                })
                continue
        
        # Regular code line
        current_cell_lines.append(line)
    
    # Don't forget the last code cell
    if current_cell_lines:
        notebook["cells"].append({
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": current_cell_lines + ['\n']
        })
    
    # Write notebook file
    with open(notebook_file, 'w', encoding='utf-8') as f:
        json.dump(notebook, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Successfully converted {python_file} to {notebook_file}")
    print(f"📊 Created {len([c for c in notebook['cells'] if c['cell_type'] == 'code'])} code cells")
    print(f"📝 Created {len([c for c in notebook['cells'] if c['cell_type'] == 'markdown'])} markdown cells")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python enhanced_converter.py <input.py> <output.ipynb>")
        print("Example: python enhanced_converter.py streamlit_app.py streamlit_notebook.ipynb")
        sys.exit(1)
    
    python_file = sys.argv[1]
    notebook_file = sys.argv[2]
    
    if not Path(python_file).exists():
        print(f"❌ Error: {python_file} not found")
        sys.exit(1)
    
    enhanced_python_to_notebook(python_file, notebook_file)