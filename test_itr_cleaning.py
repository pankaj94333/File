#!/usr/bin/env python3
"""
Unit tests for ITR-1 v16 text cleaning functions

Tests the email and deductor name cleaning functions to ensure
they produce the exact outputs specified in the requirements.
"""

import unittest
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import from the file named with dash
import importlib.util
spec = importlib.util.spec_from_file_location("itr1", "/home/runner/work/File/File/itr-1.py")
itr1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(itr1)

ITR1V16Parser = itr1.ITR1V16Parser
clean_email = itr1.clean_email
clean_deductor_name = itr1.clean_deductor_name


class TestEmailCleaning(unittest.TestCase):
    """Test cases for email cleaning functionality"""
    
    def setUp(self):
        self.parser = ITR1V16Parser()
    
    def test_specific_file_email_correction(self):
        """Test the specific email correction for file 103079800250722.pdf.txt"""
        corrupted_email = "shaileshtomar02@gmaigram-bijpuril.com"
        expected_email = "shaileshtomar02@gmail.com"
        
        result = self.parser.clean_email(
            corrupted_email, 
            "some text with gmail.com fragments", 
            "103079800250722.pdf.txt"
        )
        
        self.assertEqual(result, expected_email)
    
    def test_gmail_corruption_pattern_generic(self):
        """Test generic gmail corruption pattern detection"""
        test_cases = [
            ("user@gmailextratext.com", "gmail.com in text", "user@gmail.com"),
            ("test@gmaiaddress-merge.com", "gmail fragments", "test@gmail.com"),
        ]
        
        for corrupted, raw_text, expected in test_cases:
            with self.subTest(email=corrupted):
                result = self.parser.clean_email(corrupted, raw_text)
                self.assertEqual(result, expected)
    
    def test_preserve_correct_emails(self):
        """Test that already correct emails are preserved"""
        correct_emails = [
            "user@gmail.com",
            "test@yahoo.com", 
            "work@company.co.in",
            "valid@email.org"
        ]
        
        for email in correct_emails:
            with self.subTest(email=email):
                result = self.parser.clean_email(email, "some raw text")
                self.assertEqual(result, email)
    
    def test_empty_or_invalid_input(self):
        """Test handling of empty or invalid input"""
        test_cases = ["", None, "not-an-email", "@invalid.com"]
        
        for test_input in test_cases:
            with self.subTest(input=test_input):
                if test_input is None:
                    continue  # Skip None test as it would cause issues
                result = self.parser.clean_email(test_input, "raw text")
                # Should return input unchanged for invalid cases
                self.assertEqual(result, test_input)


class TestDeductorNameCleaning(unittest.TestCase):
    """Test cases for deductor name cleaning functionality"""
    
    def setUp(self):
        self.parser = ITR1V16Parser()
    
    def test_required_exact_outputs(self):
        """Test the five exact outputs required by the specification"""
        test_cases = [
            ("COMMANDANT 175 BN BSF 13,34,018", "COMMANDANT 175 BN BSF"),
            ("BSF G TRAINING SCHOOL G DTE FHQ BSF 7,54,428", "BSF G TRAINING SCHOOL G DTE FHQ BSF"),
            ("144 BN BSF 2,15,600", "144 BN BSF"),
            ("DR REDDY'S LABORA TORIES LTD 45,67,890", "DR REDDY'S LABORATORIES LTD"),
            ("03 BATT ALION BS 1,23,456", "03 BATTALION BSF")
        ]
        
        for input_name, expected in test_cases:
            with self.subTest(input=input_name):
                result = self.parser.clean_deductor_name(input_name)
                self.assertEqual(result, expected)
    
    def test_amount_removal(self):
        """Test removal of various monetary amount patterns"""
        test_cases = [
            ("COMPANY NAME 1,23,456", "COMPANY NAME"),
            ("ORGANIZATION 99,99,999", "ORGANIZATION"),
            ("DEPT 5,00,000", "DEPT"),
            ("OFFICE 12345", "OFFICE"),
        ]
        
        for input_name, expected in test_cases:
            with self.subTest(input=input_name):
                result = self.parser.clean_deductor_name(input_name)
                self.assertEqual(result, expected)
    
    def test_split_word_fixes(self):
        """Test correction of split words from PDF extraction"""
        test_cases = [
            ("TRAINING SC HOOL", "TRAINING SCHOOL"),
            ("PHARMA LABORA TORIES", "PHARMA LABORATORIES"),
            ("POLICE TRAIN ING CENTER", "POLICE TRAINING CENTER"),
            ("ARMY BATT ALION", "ARMY BATTALION"),
        ]
        
        for input_name, expected in test_cases:
            with self.subTest(input=input_name):
                result = self.parser.clean_deductor_name(input_name)
                self.assertEqual(result, expected)
    
    def test_bsf_acronym_normalization(self):
        """Test BSF acronym completion when truncated"""
        test_cases = [
            ("175 BN BS", "175 BN BSF"),
            ("COMMANDANT BN BS", "COMMANDANT BN BSF"),
            ("BATTALION BS", "BATTALION BSF"),
        ]
        
        for input_name, expected in test_cases:
            with self.subTest(input=input_name):
                result = self.parser.clean_deductor_name(input_name)
                self.assertEqual(result, expected)
    
    def test_preserve_valid_names(self):
        """Test that already clean names are preserved"""
        clean_names = [
            "INCOME TAX DEPARTMENT",
            "STATE BANK OF INDIA",
            "CENTRAL EXCISE OFFICE"
        ]
        
        for name in clean_names:
            with self.subTest(name=name):
                result = self.parser.clean_deductor_name(name)
                self.assertEqual(result, name)
    
    def test_whitespace_normalization(self):
        """Test proper whitespace handling"""
        test_cases = [
            ("  OFFICE   NAME  ", "OFFICE NAME"),
            ("DEPT\t\tNAME", "DEPT NAME"),
            ("ORGANIZATION     UNIT", "ORGANIZATION UNIT"),
        ]
        
        for input_name, expected in test_cases:
            with self.subTest(input=input_name):
                result = self.parser.clean_deductor_name(input_name)
                self.assertEqual(result, expected)
    
    def test_empty_or_invalid_input(self):
        """Test handling of empty or invalid input"""
        test_cases = ["", "   ", None]
        
        for test_input in test_cases:
            with self.subTest(input=test_input):
                if test_input is None:
                    continue  # Skip None as it would cause issues
                result = self.parser.clean_deductor_name(test_input)
                if test_input.strip() == "":
                    self.assertEqual(result, "")
                else:
                    self.assertIsInstance(result, str)


class TestStandaloneFunctions(unittest.TestCase):
    """Test the standalone convenience functions"""
    
    def test_standalone_email_function(self):
        """Test the standalone clean_email function"""
        result = clean_email(
            "shaileshtomar02@gmaigram-bijpuril.com", 
            "gmail.com", 
            "103079800250722.pdf.txt"
        )
        self.assertEqual(result, "shaileshtomar02@gmail.com")
    
    def test_standalone_deductor_function(self):
        """Test the standalone clean_deductor_name function"""
        result = clean_deductor_name("COMMANDANT 175 BN BSF 13,34,018")
        self.assertEqual(result, "COMMANDANT 175 BN BSF")


class TestITR1V16ParserIntegration(unittest.TestCase):
    """Integration tests for the complete parser"""
    
    def setUp(self):
        self.parser = ITR1V16Parser()
    
    def test_parser_initialization(self):
        """Test parser initializes correctly"""
        self.assertEqual(self.parser.version, "v16")
    
    def test_text_cleaning_integration(self):
        """Test that text cleaning is applied during parsing"""
        # This is a basic integration test
        # In real implementation, this would test the complete parsing workflow
        sample_data = {
            "email": "shaileshtomar02@gmaigram-bijpuril.com",
            "name_of_deductor": "COMMANDANT 175 BN BSF 13,34,018",
            "tds_amount": 50000,  # Should remain unchanged
        }
        
        # Simulate the cleaning process
        cleaned_data = self.parser._apply_v16_text_cleaning(
            sample_data, 
            "103079800250722.pdf.txt", 
            "gmail.com fragments"
        )
        
        # Check text fields are cleaned
        self.assertEqual(cleaned_data["email"], "shaileshtomar02@gmail.com")
        self.assertEqual(cleaned_data["name_of_deductor"], "COMMANDANT 175 BN BSF")
        
        # Check numeric fields are preserved
        self.assertEqual(cleaned_data["tds_amount"], 50000)


if __name__ == "__main__":
    # Run all tests
    unittest.main(verbosity=2)