import os
from box.exceptions import BoxValueError
import yaml
from text_summarizer.logging import logger
from ensure import ensure_annotations
from box import config_box
from pathlib import Path
from typing import Any




@ensure_annotations
def read_yaml(path_to_yaml: Path) -> config_box:          
    """Reads a yaml file and returns

    Args:
        path_to_yaml (Path): Path like input
    Raises:
        BoxValueError: Empty yaml file error
        e: Empty yaml file error 
        

    Returns:
        ConfigBox: ConfigBox type
    """
    try:
        with open(path_to_yaml, "r") as yaml_file:
            content = yaml.safe_load(yaml_file)
            logger.info(f"yaml file: {path_to_yaml} loaded successfully")
            return config_box.ConfigBox(content)
    except BoxValueError:
        raise BoxValueError("yaml file is empty")
    except Exception as e:
        logger.exception(f"Error occurred while reading yaml file: {e}")
        raise e
