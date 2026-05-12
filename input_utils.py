"""
Author: CitiAuthor
Version: V1.0
"""

def is_valid_age(age):
    """
    Check if the provided age is a valid positive integer.
    Args:
        age (str or int): Age value to validate.
    Returns:
        bool: True if valid, False otherwise.
    """
    try:
        age = int(age)
        return age > 0
    except ValueError:
        return False

def is_valid_gender(gender):
    """
    Check if the provided gender is valid (male, female, or other).
    Args:
        gender (str): Gender value to validate.
    Returns:
        bool: True if valid, False otherwise.
    """
    return gender.lower() in ["male", "female", "other"]

def is_non_empty_string(value):
    """
    Check if the provided value is a non-empty string.
    Args:
        value (str): String value to validate.
    Returns:
        bool: True if valid, False otherwise.
    """
    return isinstance(value, str) and value.strip() != ""

def is_valid_id(pid):
    """
    Check if the provided patient ID is valid (non-empty string).
    Args:
        pid (str): Patient ID to validate.
    Returns:
        bool: True if valid, False otherwise.
    """
    return is_non_empty_string(pid)

# Summary:
# This file provides utility functions for validating user input such as age, gender, and patient ID.
