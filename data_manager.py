"""
Author: CitiAuthor
Version: V1.0
"""

import json
import os

DATA_FILE = "patients.json"

def load_patients():
    """
    Load patient data from the JSON file.
    Returns:
        list: List of patient dictionaries.
    """
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_patients(patients):
    """
    Save patient data to the JSON file.
    Args:
        patients (list): List of patient dictionaries to save.
    """
    with open(DATA_FILE, "w") as f:
        json.dump(patients, f, indent=4)

# Summary:
# This file provides functions to load and save patient data to a JSON file for persistent storage.
