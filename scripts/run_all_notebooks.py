"""
Script to run all Jupyter notebooks sequentially
"""
import nbformat
from nbconvert.preprocessors import ExecutePreprocessor
import os

# List of notebooks to run in order
notebooks = [
    '02_exploratory_data_analysis.ipynb',
    '03_time_series_analysis.ipynb',
    '04_machine_learning_models.ipynb',
    '05_deep_learning_lstm_gru.ipynb',
    '06_clustering_analysis.ipynb'
]

# Working directory - use current script's directory as base
work_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(work_dir)

# Executor configuration
ep = ExecutePreprocessor(timeout=600, kernel_name='python3')

print("="*80)
print("RUNNING ALL NOTEBOOKS SEQUENTIALLY")
print("="*80)

for nb_name in notebooks:
    print(f"\n{'='*80}")
    print(f"Processing: {nb_name}")
    print(f"{'='*80}")
    
    try:
        # Read notebook
        with open(nb_name, 'r', encoding='utf-8') as f:
            nb = nbformat.read(f, as_version=4)
        
        # Execute notebook
        print(f"Executing {nb_name}...")
        ep.preprocess(nb, {'metadata': {'path': work_dir}})
        
        # Save executed notebook
        output_name = nb_name.replace('.ipynb', '_executed.ipynb')
        with open(output_name, 'w', encoding='utf-8') as f:
            nbformat.write(nb, f)
        
        print(f"✓ {nb_name} completed successfully!")
        print(f"  Saved as: {output_name}")
        
    except Exception as e:
        print(f"✗ Error in {nb_name}:")
        print(f"  {str(e)}")
        print(f"  Continuing to next notebook...")
        continue

print("\n" + "="*80)
print("ALL NOTEBOOKS PROCESSING COMPLETE!")
print("="*80)
