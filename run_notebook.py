"""
Script to execute all cells in Jupyter notebooks
"""
import nbformat
from nbconvert.preprocessors import ExecutePreprocessor
import sys
from pathlib import Path

def run_notebook(notebook_path):
    """Execute all cells in a Jupyter notebook"""
    print(f"\n{'='*80}")
    print(f"Running notebook: {notebook_path.name}")
    print(f"{'='*80}\n")
    
    # Read the notebook
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = nbformat.read(f, as_version=4)
    
    # Configure the executor
    ep = ExecutePreprocessor(timeout=600, kernel_name='python3')
    
    try:
        # Execute the notebook
        ep.preprocess(nb, {'metadata': {'path': str(notebook_path.parent)}})
        
        # Save the executed notebook
        with open(notebook_path, 'w', encoding='utf-8') as f:
            nbformat.write(nb, f)
        
        print(f"\n✓ Successfully executed: {notebook_path.name}\n")
        return True
        
    except Exception as e:
        print(f"\n✗ Error executing {notebook_path.name}: {str(e)}\n")
        return False

if __name__ == "__main__":
    # Define notebooks to run in order
    base_path = Path(r"c:\Users\SinhaAp\Downloads\PDF\Ground_water_level_analysis-main (1)\Ground_water_level_analysis-main\notebooks")
    
    notebooks = [
        "03-EDA.ipynb",
        "04-modeling.ipynb",
    ]
    
    success_count = 0
    failed_notebooks = []
    
    for notebook_name in notebooks:
        notebook_path = base_path / notebook_name
        if notebook_path.exists():
            if run_notebook(notebook_path):
                success_count += 1
            else:
                failed_notebooks.append(notebook_name)
        else:
            print(f"✗ Notebook not found: {notebook_name}")
            failed_notebooks.append(notebook_name)
    
    # Summary
    print(f"\n{'='*80}")
    print(f"EXECUTION SUMMARY")
    print(f"{'='*80}")
    print(f"Total notebooks: {len(notebooks)}")
    print(f"Successfully executed: {success_count}")
    print(f"Failed: {len(failed_notebooks)}")
    if failed_notebooks:
        print(f"Failed notebooks: {', '.join(failed_notebooks)}")
    print(f"{'='*80}\n")
