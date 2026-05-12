"""
Author: CitiAuthor
Version: V1.0
"""

class Patient:
    """
    Represents a patient entity with basic information.
    """
    def __init__(self, patient_id, name, age, gender, diagnosis):
        """
        Initialize a Patient object.
        Args:
            patient_id (str): Unique identifier for the patient.
            name (str): Name of the patient.
            age (int): Age of the patient.
            gender (str): Gender of the patient.
            diagnosis (str): Diagnosis information.
        """
        self.id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.diagnosis = diagnosis

    def to_dict(self):
        """
        Convert the Patient object to a dictionary.
        Returns:
            dict: Dictionary representation of the patient.
        """
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "gender": self.gender,
            "diagnosis": self.diagnosis
        }

    @staticmethod
    def from_dict(data):
        """
        Create a Patient object from a dictionary.
        Args:
            data (dict): Dictionary containing patient data.
        Returns:
            Patient: Patient object created from the dictionary.
        """
        return Patient(
            data["id"],
            data["name"],
            data["age"],
            data["gender"],
            data["diagnosis"]
        )

# Summary:
# This file defines the Patient class, which represents a patient entity and provides methods for serialization and deserialization.
