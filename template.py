import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] %(message)s")

project_name = "book_recommender"

list_of_files = [
    f"{project_name}/__init__.py",

    # Components
    f"{project_name}/components/__init__.py",
    f"{project_name}/components/data_ingestion.py",
     f"{project_name}/components/data_validation.py",
    f"{project_name}/components/data_transformation.py",
    f"{project_name}/components/model_trainer.py",

    # Pipelines
    f"{project_name}/pipeline/__init__.py",
    f"{project_name}/pipeline/training_pipeline.py",

    # Utils
    f"{project_name}/utils/__init__.py",
    f"{project_name}/utils/util.py",

    # Logger
    f"{project_name}/logger/__init__.py",
    f"{project_name}/logger/log.py",

    # Config
    f"{project_name}/config/__init__.py",
    f"{project_name}/config/configuration.py",
    
    f"{project_name}/constant/__init__.py",

    f"{project_name}/entity/config_entity.py",

    #Exception
    f"{project_name}/exception/__init__.py",
    f"{project_name}/exception/exception_handler.py",


    # Notebook
    "notebook/research.ipynb",

    # Application
    "app.py",


    # Project files
    "requirements.txt",
    ".dockerignore",

    "Dockerfile",
    "setup.py",
    ".gitignore",
    "README.md",
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)

    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass
        logging.info(f"Created file: {filepath}")
    else:
        logging.info(f"File already exists: {filepath}")