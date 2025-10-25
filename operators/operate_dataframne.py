import pandas as pd
import json

def read_json_to_dataframe(file_path):
    """
    Read a JSON file into a DataFrame, intelligently choosing between
    direct read and normalization based on structure.
    
    Args:
        file_path: path to the JSON file
    
    Returns:
        pandas DataFrame
    """
    # Open and inspect the JSON structure
    with open(file_path, 'r') as f:
        data = json.load(f)
    
    # Determine if normalization is needed
    needs_normalization = _check_nested_structure(data)
    
    if needs_normalization:
        # Flatten nested structures
        df = pd.json_normalize(data)
    else:
        # Direct conversion works fine
        df = pd.DataFrame(data)
    
    return df


def _check_nested_structure(data):
    """
    Check if JSON data contains nested dictionaries or lists
    that would benefit from normalization.
    """
    # Handle list of records (most common JSON format)
    if isinstance(data, list) and len(data) > 0:
        sample = data[0]
        return _has_nested_values(sample)
    
    # Handle dictionary-based JSON
    elif isinstance(data, dict):
        return _has_nested_values(data)
    
    return False


def _has_nested_values(obj):
    """
    Recursively check if object contains nested dicts or lists.
    """
    if isinstance(obj, dict):
        for value in obj.values():
            if isinstance(value, (dict, list)):
                return True
    return False
