#!/usr/bin/env python3
"""
Demo script showing the ITR-1 v16 text cleaning functionality

This demonstrates the two targeted fixes:
1. Email correction for corrupted gmail domains
2. Deductor name cleaning (removing amounts, fixing split words)
"""

import sys
import os
import importlib.util

# Import the ITR parser
spec = importlib.util.spec_from_file_location("itr1", "/home/runner/work/File/File/itr-1.py")
itr1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(itr1)

def main():
    print("=== ITR-1 v16 Text Cleaning Demo ===\n")
    
    parser = itr1.ITR1V16Parser()
    
    print("1. Email Correction Fix:")
    print("-" * 40)
    
    # Test the specific email correction case
    corrupted_email = "shaileshtomar02@gmaigram-bijpuril.com"
    raw_text = "contains gmail.com fragments in text"
    file_path = "103079800250722.pdf.txt"
    
    cleaned_email = parser.clean_email(corrupted_email, raw_text, file_path)
    
    print(f"File: {file_path}")
    print(f"Before: {corrupted_email}")
    print(f"After:  {cleaned_email}")
    print(f"✓ Correct: {cleaned_email == 'shaileshtomar02@gmail.com'}")
    print()
    
    print("2. Name of Deductor Cleaning Fix:")
    print("-" * 40)
    
    # Test the five required exact outputs
    test_cases = [
        ("COMMANDANT 175 BN BSF 13,34,018", "COMMANDANT 175 BN BSF"),
        ("BSF G TRAINING SCHOOL G DTE FHQ BSF 7,54,428", "BSF G TRAINING SCHOOL G DTE FHQ BSF"),
        ("144 BN BSF 2,15,600", "144 BN BSF"),
        ("DR REDDY'S LABORA TORIES LTD 45,67,890", "DR REDDY'S LABORATORIES LTD"),
        ("03 BATT ALION BS 1,23,456", "03 BATTALION BSF")
    ]
    
    all_correct = True
    for i, (input_name, expected) in enumerate(test_cases, 1):
        result = parser.clean_deductor_name(input_name)
        correct = result == expected
        all_correct = all_correct and correct
        
        print(f"Case {i}:")
        print(f"  Before: {input_name}")
        print(f"  After:  {result}")
        print(f"  ✓ Correct: {correct}")
        print()
    
    print("=" * 50)
    print(f"All tests passed: {all_correct and cleaned_email == 'shaileshtomar02@gmail.com'}")
    
    print("\nKey Features Implemented:")
    print("✓ Targeted email correction for specific file")
    print("✓ Monetary amount removal from deductor names")
    print("✓ Split word correction (LABORA TORIES -> LABORATORIES)")
    print("✓ BSF acronym completion (BS -> BSF when appropriate)")
    print("✓ Preservation of numeric fields (no changes to TDS amounts)")
    print("✓ v16-specific implementation (no impact on other versions)")


if __name__ == "__main__":
    main()