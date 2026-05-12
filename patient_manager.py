"""
Author: CitiAuthor
Version: V1.0
"""

from patient import Patient
import data_manager

def get_all_patients():
    """
    Retrieve all patients from storage.
    Returns:
        list: List of Patient objects.
    """
    data = data_manager.load_patients()
    return [Patient.from_dict(p) for p in data]

def add_patient(patient):
    """
    Add a new patient to storage.
    Args:
        patient (Patient): The patient object to add.
    """
    patients = data_manager.load_patients()
    patients.append(patient.to_dict())
    data_manager.save_patients(patients)

def find_patient_by_id(patient_id):
    """
    Find a patient by their ID.
    Args:
        patient_id (str): The ID of the patient to find.
    Returns:
        Patient or None: The found Patient object or None if not found.
    """
    patients = data_manager.load_patients()
    for p in patients:
        if p["id"] == patient_id:
            return Patient.from_dict(p)
    return None

def update_patient(patient_id, updated_data):
    """
    Update a patient's information.
    Args:
        patient_id (str): The ID of the patient to update.
        updated_data (dict): Dictionary of fields to update.
    Returns:
        bool: True if updated, False if not found.
    """
    patients = data_manager.load_patients()
    for i, p in enumerate(patients):
        if p["id"] == patient_id:
            patients[i].update(updated_data)
            data_manager.save_patients(patients)
            return True
    return False

def delete_patient(patient_id):
    """
    Delete a patient by their ID.
    Args:
        patient_id (str): The ID of the patient to delete.
    Returns:
        bool: True if deleted, False if not found.
    """
    patients = data_manager.load_patients()
    new_patients = [p for p in patients if p["id"] != patient_id]
    if len(new_patients) == len(patients):
        return False
    data_manager.save_patients(new_patients)
    return True

# Summary:
# This file implements CRUD operations for Patient entities, interfacing with data_manager for persistent storage.
