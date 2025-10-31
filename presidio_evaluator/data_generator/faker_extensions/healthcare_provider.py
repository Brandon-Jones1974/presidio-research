"""
Healthcare PII Provider for Faker
Generates realistic healthcare-related PII data including patient IDs, medical records,
diagnoses, medications, and other HIPAA-protected information.
"""

import random
import string
from faker.providers import BaseProvider


class HealthcareProvider(BaseProvider):
    """
    Provider for healthcare-related PII data.
    Supports HIPAA-compliant entity generation for testing and evaluation.
    """

    # ICD-10 codes (sample)
    icd10_codes = [
        "E11.9", "I10", "J44.9", "F41.9", "M54.5", "K21.9", "N18.3",
        "E78.5", "G89.29", "R50.9", "J06.9", "K59.00", "R51", "M25.50",
        "E66.9", "F32.9", "I48.91", "N39.0", "J45.909", "K76.0"
    ]

    # CPT codes (sample procedure codes)
    cpt_codes = [
        "99213", "99214", "99232", "99233", "99238", "99285", "99291",
        "36415", "80053", "81001", "85025", "93000", "71045", "73030",
        "70450", "76700", "43239", "45378", "29881", "27447"
    ]

    # Common medications
    medications = [
        "Lisinopril", "Metformin", "Amlodipine", "Metoprolol", "Omeprazole",
        "Simvastatin", "Losartan", "Levothyroxine", "Atorvastatin", "Gabapentin",
        "Hydrochlorothiazide", "Albuterol", "Sertraline", "Ibuprofen", "Furosemide",
        "Montelukast", "Escitalopram", "Rosuvastatin", "Pantoprazole", "Clopidogrel"
    ]

    # Medical departments
    departments = [
        "Cardiology", "Emergency Medicine", "Orthopedics", "Neurology", "Oncology",
        "Pediatrics", "Obstetrics", "Radiology", "Pathology", "Surgery",
        "Internal Medicine", "Psychiatry", "Dermatology", "Ophthalmology", "ENT"
    ]

    # Insurance providers
    insurance_providers = [
        "Blue Cross Blue Shield", "UnitedHealthcare", "Aetna", "Cigna", "Humana",
        "Kaiser Permanente", "Anthem", "Centene", "Medicare", "Medicaid"
    ]

    # Diagnosis descriptions
    diagnoses = [
        "Type 2 Diabetes Mellitus", "Hypertension", "COPD", "Anxiety Disorder",
        "Lower Back Pain", "GERD", "Chronic Kidney Disease", "Hyperlipidemia",
        "Chronic Pain", "Fever", "Upper Respiratory Infection", "Constipation",
        "Migraine", "Arthralgia", "Obesity", "Major Depressive Disorder",
        "Atrial Fibrillation", "Urinary Tract Infection", "Asthma", "Fatty Liver"
    ]

    def medical_record_number(self) -> str:
        """Generate a medical record number (MRN)."""
        prefix = random.choice(['MRN', 'MR', 'M'])
        number = ''.join(random.choices(string.digits, k=random.randint(6, 9)))
        return f"{prefix}{number}"

    def patient_id(self) -> str:
        """Generate a patient ID."""
        return f"PAT{random.randint(100000, 999999)}"

    def health_plan_beneficiary_number(self) -> str:
        """Generate a health plan beneficiary number (similar to Medicare)."""
        # Format: 1EG4-TE5-MK73
        part1 = ''.join(random.choices(string.digits + string.ascii_uppercase, k=4))
        part2 = ''.join(random.choices(string.digits + string.ascii_uppercase, k=3))
        part3 = ''.join(random.choices(string.digits + string.ascii_uppercase, k=4))
        return f"{part1}-{part2}-{part3}"

    def icd10_code(self) -> str:
        """Generate an ICD-10 diagnosis code."""
        return random.choice(self.icd10_codes)

    def cpt_code(self) -> str:
        """Generate a CPT procedure code."""
        return random.choice(self.cpt_codes)

    def medication_name(self) -> str:
        """Generate a medication name."""
        return random.choice(self.medications)

    def prescription_number(self) -> str:
        """Generate a prescription number."""
        return f"RX{random.randint(1000000, 9999999)}"

    def npi_number(self) -> str:
        """Generate a National Provider Identifier (NPI) - 10 digits."""
        return ''.join(random.choices(string.digits, k=10))

    def medical_license_number(self) -> str:
        """Generate a medical license number."""
        state = ''.join(random.choices(string.ascii_uppercase, k=2))
        number = ''.join(random.choices(string.digits, k=6))
        return f"{state}{number}"

    def dea_number(self) -> str:
        """Generate a DEA (Drug Enforcement Administration) number."""
        # Format: 2 letters + 7 digits
        prefix = random.choice(['A', 'B', 'F']) + random.choice(string.ascii_uppercase)
        digits = ''.join(random.choices(string.digits, k=6))
        # Last digit is a check digit (simplified)
        check = str(random.randint(0, 9))
        return f"{prefix}{digits}{check}"

    def lab_result_id(self) -> str:
        """Generate a laboratory result ID."""
        return f"LAB{random.randint(100000, 999999)}"

    def encounter_number(self) -> str:
        """Generate a hospital encounter/visit number."""
        return f"ENC{random.randint(10000000, 99999999)}"

    def insurance_policy_number(self) -> str:
        """Generate an insurance policy number."""
        prefix = ''.join(random.choices(string.ascii_uppercase, k=3))
        number = ''.join(random.choices(string.digits, k=9))
        return f"{prefix}{number}"

    def insurance_group_number(self) -> str:
        """Generate an insurance group number."""
        return f"GRP{random.randint(10000, 99999)}"

    def insurance_provider_name(self) -> str:
        """Generate an insurance provider name."""
        return random.choice(self.insurance_providers)

    def medical_department(self) -> str:
        """Generate a medical department name."""
        return random.choice(self.departments)

    def diagnosis(self) -> str:
        """Generate a diagnosis description."""
        return random.choice(self.diagnoses)

    def blood_type(self) -> str:
        """Generate a blood type."""
        return random.choice(['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-'])

    def vital_sign(self, sign_type: str = None) -> str:
        """Generate vital signs."""
        if sign_type == 'bp' or not sign_type:
            systolic = random.randint(90, 160)
            diastolic = random.randint(60, 100)
            return f"{systolic}/{diastolic} mmHg"
        elif sign_type == 'temp':
            temp = round(random.uniform(96.5, 102.0), 1)
            return f"{temp}°F"
        elif sign_type == 'pulse':
            return f"{random.randint(60, 120)} bpm"
        elif sign_type == 'resp':
            return f"{random.randint(12, 24)} breaths/min"
        elif sign_type == 'spo2':
            return f"{random.randint(90, 100)}%"
        return f"{random.randint(90, 140)}/{random.randint(60, 90)} mmHg"

    def hospital_name(self) -> str:
        """Generate a hospital name."""
        prefixes = ["General", "Memorial", "Regional", "Community", "County", "University"]
        suffixes = ["Hospital", "Medical Center", "Health System", "Clinic"]
        city = self.generator.city()
        return f"{city} {random.choice(prefixes)} {random.choice(suffixes)}"

    def physician_name(self) -> str:
        """Generate a physician name with title."""
        name = self.generator.name()
        title = random.choice(["MD", "DO", "DDS", "DPM", "PhD"])
        return f"Dr. {name}, {title}"

    def allergy(self) -> str:
        """Generate a common allergy."""
        allergies = [
            "Penicillin", "Sulfa drugs", "Aspirin", "Ibuprofen", "Codeine",
            "Latex", "Peanuts", "Shellfish", "Eggs", "Milk", "Soy", "Wheat",
            "Pollen", "Dust mites", "Pet dander", "Bee stings"
        ]
        return random.choice(allergies)

    def immunization(self) -> str:
        """Generate an immunization/vaccine name."""
        vaccines = [
            "COVID-19", "Influenza", "Tdap", "MMR", "Varicella", "Hepatitis B",
            "HPV", "Pneumococcal", "Meningococcal", "Shingles", "Polio"
        ]
        return random.choice(vaccines)
