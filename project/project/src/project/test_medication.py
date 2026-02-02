#!/usr/bin/env python
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from tools.medication_db import MedicationDB


def test_medication_db():
    """Test the MedicationDB tool with verification queries."""
    med_db = MedicationDB()

    # Test 1: Headache should return Ibuprofen/Paracetamol
    print("=== Test 1: Headache ===")
    result1 = med_db._run("headache")
    print(f"Input: 'headache'")
    print(f"Output: {result1}")
    print()

    # Test 2: Cancer should return no recommendation
    print("=== Test 2: Cancer ===")
    result2 = med_db._run("cancer")
    print(f"Input: 'cancer'")
    print(f"Output: {result2}")
    print()

    # Test 3: Fever should return Paracetamol
    print("=== Test 3: Fever ===")
    result3 = med_db._run("fever")
    print(f"Input: 'fever'")
    print(f"Output: {result3}")
    print()

    # Test 4: Symptom mapping test
    print("=== Test 4: Head ache (with space) ===")
    result4 = med_db._run("head ache")
    print(f"Input: 'head ache'")
    print(f"Output: {result4}")
    print()


if __name__ == "__main__":
    test_medication_db()
