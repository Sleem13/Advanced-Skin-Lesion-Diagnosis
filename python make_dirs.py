import os
import sys
from pathlib import Path

def finalize_medical_ai_project():
    base_dir = Path.cwd()
    
    # 1. Target structure incorporating missing operational directories
    directories = [
        "configs",
        "data/raw",
        "data/interim",
        "data/processed",
        "data/reports/audit",
        "data/reports/figures",
        "data/reports/tables",
        "notebooks",
        "src/audit",
        "src/preprocessing",
        "src/datasets",
        "src/models",
        "src/training",
        "src/evaluation",
        "src/explainability",
        "src/utils",
        "outputs/checkpoints",
        "outputs/logs",
        "outputs/predictions",
        "app"
    ]
    
    # 2. Key configuration and root files
    root_files = {
        "configs/base_config.yaml": (
            "# Model & Training Hyperparameters\n"
            "model:\n"
            "  name: 'efficientnet_b0'\n"
            "  pretrained: true\n"
            "  num_classes: 7  # e.g., HAM10000 classes\n\n"
            "dataset:\n"
            "  img_size: 224\n"
            "  batch_size: 32\n"
            "  val_split: 0.2\n"
        ),
        ".gitignore": (
            "# Data exclusions\ndata/raw/\ndata/interim/\ndata/processed/\n\n"
            "# ML Artifacts\noutputs/checkpoints/\noutputs/logs/\n\n"
            "# Environments & OS files\n.venv/\nvenv/\n__pycache__/\n*.pyc\n"
            ".ipynb_checkpoints/\n.DS_Store\n"
        ),
        "Dockerfile": (
            "FROM python:3.10-slim\n"
            "WORKSPACE /workspace\n"
            "COPY requirements.txt .\n"
            "RUN pip install --no-cache-dir -r requirements.txt\n"
            "COPY . .\n"
            "CMD [\"python\", \"train.py\"]\n"
        )
    }
    
    # 3. List of empty Python source modules to initialize
    python_files = [
        # Main execution scripts
        "train.py",
        "evaluate.py",
        
        # src/audit module
        "src/audit/__init__.py",
        "src/audit/discovery.py",
        "src/audit/quality.py",
        "src/audit/duplicates.py",
        "src/audit/statistics.py",
        "src/audit/visualization.py",
        "src/audit/report.py",
        
        # Core architectural layers
        "src/preprocessing/__init__.py",
        "src/preprocessing/filters.py",
        "src/preprocessing/normalization.py",
        
        "src/datasets/__init__.py",
        "src/datasets/loader.py",
        
        "src/models/__init__.py",
        "src/models/classifier.py",
        
        "src/training/__init__.py",
        "src/training/loops.py",
        "src/training/losses.py",
        
        "src/evaluation/__init__.py",
        "src/evaluation/metrics.py",
        
        "src/explainability/__init__.py",
        "src/explainability/gradcam.py",
        
        "src/utils/__init__.py",
        "src/utils/helpers.py",
        
        # User Interface Application entrypoint
        "app/main.py"
    ]
    
    print("🛠️  Validating, patching, and scripting project layout...")
    
    # Create missing directories smoothly
    for d in directories:
        dir_path = base_dir / d
        try:
            dir_path.mkdir(parents=True, exist_ok=True)
            print(f"  [Directory] {d}")
            (dir_path / ".gitkeep").touch(exist_ok=True)
        except Exception as e:
            print(f"  ❌ Error creating directory {d}: {e}", file=sys.stderr)

    # Create root configurations if missing
    for filename, content in root_files.items():
        file_path = base_dir / filename
        try:
            if not file_path.exists():
                file_path.write_text(content, encoding='utf-8')
                print(f"  [Config File] {filename}")
        except Exception as e:
            print(f"  ❌ Error creating file {filename}: {e}", file=sys.stderr)

    # Create empty source code python files cleanly
    for py_file in python_files:
        file_path = base_dir / py_file
        try:
            if not file_path.exists():
                # Creates parent paths if they are somehow missing, then touches the file
                file_path.parent.mkdir(parents=True, exist_ok=True)
                file_path.touch(exist_ok=True)
                print(f"  [Python File] {py_file}")
        except Exception as e:
            print(f"  ❌ Error creating script {py_file}: {e}", file=sys.stderr)
            
    print("\n✅ Scaffold complete! Every data directory and empty module script has been generated.")

if __name__ == "__main__":
    finalize_medical_ai_project()