"""Five small clinical-data exercises from Module 1.

Run this file directly:
    python scripts/clinical_exercises.py
"""

from dataclasses import dataclass
import json
from medagents.core.exceptions import InvalidValueError

# ---------------------------------------------------------------------------
# Exercise 1 — Variables, Data Types, f-strings
# ---------------------------------------------------------------------------
def exercise_1_patient_summary() -> None:
    patient_id = "P-0001"
    age = 45
    sex = "F"
    temp_c = 39.2
    platelets = 38_000  # underscores make large numbers readable

    print(f"Ex 1: Patient {patient_id} ({age}{sex}) — Temp: {temp_c}°C, Platelets: {platelets:,}/µL")


# ---------------------------------------------------------------------------
# Exercise 2 — Conditionals and Validation
# ---------------------------------------------------------------------------
def exercise_2_validate_platelets(value: float) -> float:
    if value <= 0:
        raise InvalidValueError(f"Platelets must be > 0, got {value}")
    if value > 1_000_000:
        raise InvalidValueError(f"Platelets implausibly high: {value}")
    return value


# ---------------------------------------------------------------------------
# Exercise 3 — Loops and Aggregation
# ---------------------------------------------------------------------------
def exercise_3_mean_platelets(values: list[float]) -> float:
    if not values:
        return 0.0
    valid_values = []
    for v in values:
        try:
            valid_values.append(exercise_2_validate_platelets(v))
        except InvalidValueError as e:
            print(f"  Skipping invalid value: {e}")
    
    if not valid_values:
        return 0.0
    return sum(valid_values) / len(valid_values)


# ---------------------------------------------------------------------------
# Exercise 4 — Dataclasses and Objects
# ---------------------------------------------------------------------------
@dataclass
class VitalSigns:
    temp_c: float
    heart_rate: int
    systolic_bp: int

    def is_febrile(self) -> bool:
        return self.temp_c >= 38.0


# ---------------------------------------------------------------------------
# Exercise 5 — JSON and File Handling
# ---------------------------------------------------------------------------
def exercise_5_load_json() -> None:
    # Simulated JSON payload coming from an API
    raw_json = '{"patient_id": "P-999", "symptoms": ["fever", "headache"]}'
    
    # 1. Parse the string into a Python dictionary
    data = json.loads(raw_json)
    
    # 2. Extract and print
    print(f"Ex 5: Loaded JSON for {data['patient_id']}. Symptoms: {', '.join(data['symptoms'])}")


# ---------------------------------------------------------------------------
# Main execution
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("--- Running Module 1 Exercises ---\n")
    
    # 1
    exercise_1_patient_summary()
    
    # 2
    print("\nEx 2: Validating Platelets...")
    try:
        exercise_2_validate_platelets(-500)
    except InvalidValueError as e:
        print(f"  Caught expected error: {e}")
        
    # 3
    print("\nEx 3: Calculating Mean Platelets...")
    raw_platelets = [25000, 38000, -10, 45000, 2000000]
    mean = exercise_3_mean_platelets(raw_platelets)
    print(f"  Mean valid platelet count: {mean:,.2f}")
    
    # 4
    print("\nEx 4: Checking Vital Signs...")
    vitals = VitalSigns(temp_c=39.2, heart_rate=110, systolic_bp=100)
    print(f"  Patient has fever? {vitals.is_febrile()}")
    
    # 5
    print("\nEx 5: JSON Handling...")
    exercise_5_load_json()
    
    print("\n--- All Exercises Complete ---")
