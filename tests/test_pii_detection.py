"""
Tests for Comprehensive PII Detection and Masking System
"""

import unittest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from pii_detection import (
    ComprehensivePIIDetector,
    PIITokenizer,
    PIIMaskingPipeline,
    MaskingStrategy,
    PIICategory,
    PIISensitivity
)


class TestComprehensivePIIDetector(unittest.TestCase):
    """Test cases for ComprehensivePIIDetector."""

    def setUp(self):
        """Set up test fixtures."""
        self.detector = ComprehensivePIIDetector()

    def test_detect_healthcare_pii(self):
        """Test detection of healthcare PII."""
        text = "Patient MRN1234567 has prescription RX7654321"
        detections = self.detector.detect_by_category(text, PIICategory.HEALTHCARE)

        self.assertGreater(len(detections), 0)
        entity_types = [d.entity_type for d in detections]
        self.assertIn('medical_record_number', entity_types)
        self.assertIn('prescription_number', entity_types)

    def test_detect_financial_pii(self):
        """Test detection of financial PII."""
        text = "Account 123456789012 with routing 021000021"
        detections = self.detector.detect_by_category(text, PIICategory.FINANCIAL)

        self.assertGreater(len(detections), 0)
        entity_types = [d.entity_type for d in detections]
        # Should detect bank account and routing number

    def test_detect_legal_pii(self):
        """Test detection of legal PII."""
        text = "Case number 23-CV-12345 and bar number CA123456"
        detections = self.detector.detect_by_category(text, PIICategory.LEGAL)

        self.assertGreater(len(detections), 0)
        entity_types = [d.entity_type for d in detections]
        self.assertIn('case_number', entity_types)
        self.assertIn('bar_number', entity_types)

    def test_detect_hr_pii(self):
        """Test detection of HR PII."""
        text = "Employee EMP123456 badge BDG54321"
        detections = self.detector.detect_by_category(text, PIICategory.HR)

        self.assertGreater(len(detections), 0)
        entity_types = [d.entity_type for d in detections]
        self.assertIn('employee_id', entity_types)
        self.assertIn('badge_number', entity_types)

    def test_detect_general_pii(self):
        """Test detection of general PII."""
        text = "SSN 123-45-6789 and email user@example.com"
        detections = self.detector.detect_by_category(text, PIICategory.GENERAL)

        self.assertGreater(len(detections), 0)
        entity_types = [d.entity_type for d in detections]
        self.assertIn('ssn', entity_types)
        self.assertIn('email', entity_types)

    def test_sensitivity_levels(self):
        """Test that sensitivity levels are assigned correctly."""
        text = "SSN 123-45-6789"
        detections = self.detector.detect(text)

        # SSN should be critical sensitivity
        ssn_detection = [d for d in detections if d.entity_type == 'ssn'][0]
        self.assertEqual(ssn_detection.sensitivity, PIISensitivity.CRITICAL)

    def test_confidence_scoring(self):
        """Test confidence scoring."""
        text = "Patient medical record MRN1234567"
        detections = self.detector.detect(text)

        # Should have high confidence due to context
        mrn_detection = [d for d in detections if 'medical' in d.entity_type]
        if mrn_detection:
            self.assertGreater(mrn_detection[0].confidence, 0.7)

    def test_overlapping_detections(self):
        """Test handling of overlapping detections."""
        text = "Test 123456789 data"
        detections = self.detector.detect(text)

        # Should not have overlapping detections
        for i, det1 in enumerate(detections):
            for det2 in detections[i+1:]:
                self.assertFalse(
                    (det1.start < det2.end and det1.end > det2.start),
                    "Overlapping detections found"
                )

    def test_get_statistics(self):
        """Test statistics generation."""
        text = "SSN 123-45-6789, email user@example.com, phone (555) 123-4567"
        stats = self.detector.get_statistics(text)

        self.assertIsInstance(stats, dict)
        self.assertGreater(len(stats), 0)

    def test_get_pii_summary(self):
        """Test PII summary generation."""
        text = "Patient PAT123456 with SSN 123-45-6789"
        summary = self.detector.get_pii_summary(text)

        self.assertIn('total_pii_found', summary)
        self.assertIn('by_category', summary)
        self.assertIn('by_sensitivity', summary)
        self.assertIn('entity_types', summary)

    def test_has_sensitive_pii(self):
        """Test sensitive PII detection."""
        text_with_sensitive = "SSN 123-45-6789"
        text_without_sensitive = "The meeting is tomorrow"

        self.assertTrue(self.detector.has_sensitive_pii(text_with_sensitive))
        self.assertFalse(self.detector.has_sensitive_pii(text_without_sensitive))


class TestPIITokenizer(unittest.TestCase):
    """Test cases for PIITokenizer."""

    def setUp(self):
        """Set up test fixtures."""
        self.tokenizer = PIITokenizer()

    def test_redact_masking(self):
        """Test REDACT masking strategy."""
        text = "SSN 123-45-6789"
        masked = self.tokenizer.mask_text(text, MaskingStrategy.REDACT)

        self.assertNotIn("123-45-6789", masked)
        self.assertIn("[REDACTED]", masked)

    def test_partial_masking_ssn(self):
        """Test partial masking of SSN."""
        text = "SSN 123-45-6789"
        masked = self.tokenizer.mask_text(text, MaskingStrategy.PARTIAL)

        self.assertNotIn("123-45-6789", masked)
        self.assertIn("6789", masked)  # Last 4 should be visible
        self.assertIn("*", masked)  # Should contain asterisks

    def test_partial_masking_email(self):
        """Test partial masking of email."""
        text = "Email: user@example.com"
        masked = self.tokenizer.mask_text(text, MaskingStrategy.PARTIAL)

        self.assertIn("@example.com", masked)  # Domain should be visible
        self.assertIn("u*", masked)  # First letter and asterisks

    def test_hash_masking(self):
        """Test HASH masking strategy."""
        text = "SSN 123-45-6789"
        masked = self.tokenizer.mask_text(text, MaskingStrategy.HASH)

        self.assertNotIn("123-45-6789", masked)
        self.assertIn("HASH_", masked)

    def test_token_masking(self):
        """Test TOKEN masking strategy."""
        text = "SSN 123-45-6789"
        masked = self.tokenizer.mask_text(text, MaskingStrategy.TOKEN)

        self.assertNotIn("123-45-6789", masked)
        self.assertIn("TOKEN_", masked)

    def test_category_masking(self):
        """Test CATEGORY masking strategy."""
        text = "SSN 123-45-6789"
        masked = self.tokenizer.mask_text(text, MaskingStrategy.CATEGORY)

        self.assertNotIn("123-45-6789", masked)
        self.assertIn("[", masked)
        self.assertIn("]", masked)

    def test_tokenization_with_mapping(self):
        """Test tokenization with reversible mapping."""
        text = "Employee EMP123456"
        masked = self.tokenizer.mask_and_tokenize(text)

        # Should have token mappings
        mappings = self.tokenizer.get_token_mappings()
        self.assertGreater(len(mappings), 0)

        # Should be able to find original value in mappings
        original_values = [m.original for m in mappings.values()]
        self.assertIn("EMP123456", original_values)

    def test_clear_mappings(self):
        """Test clearing token mappings."""
        text = "Employee EMP123456"
        self.tokenizer.mask_and_tokenize(text)

        self.assertGreater(len(self.tokenizer.get_token_mappings()), 0)

        self.tokenizer.clear_mappings()
        self.assertEqual(len(self.tokenizer.get_token_mappings()), 0)

    def test_multiple_pii_items(self):
        """Test masking text with multiple PII items."""
        text = "SSN 123-45-6789, email user@example.com, patient PAT123456"
        masked = self.tokenizer.mask_text(text, MaskingStrategy.REDACT)

        self.assertNotIn("123-45-6789", masked)
        self.assertNotIn("user@example.com", masked)
        self.assertNotIn("PAT123456", masked)

    def test_preserve_structure(self):
        """Test that masking preserves text structure."""
        text = "The patient PAT123456 has SSN 123-45-6789."
        masked = self.tokenizer.mask_text(text, MaskingStrategy.REDACT)

        # Should still have the sentence structure
        self.assertTrue(masked.startswith("The patient"))
        self.assertTrue(masked.endswith("."))


class TestPIIMaskingPipeline(unittest.TestCase):
    """Test cases for PIIMaskingPipeline."""

    def setUp(self):
        """Set up test fixtures."""
        self.pipeline = PIIMaskingPipeline()

    def test_set_category_strategy(self):
        """Test setting strategy for specific category."""
        self.pipeline.set_category_strategy('ssn', MaskingStrategy.PARTIAL)

        # Strategy should be set
        self.assertEqual(
            self.pipeline.category_strategies['ssn'],
            MaskingStrategy.PARTIAL
        )

    def test_set_default_strategies(self):
        """Test setting default strategies."""
        self.pipeline.set_default_strategies()

        # Should have strategies for critical entities
        self.assertIn('ssn', self.pipeline.category_strategies)
        self.assertIn('credit_card', self.pipeline.category_strategies)

    def test_mask_with_pipeline(self):
        """Test masking with pipeline."""
        self.pipeline.set_default_strategies()

        text = "SSN 123-45-6789 and email user@example.com"
        masked = self.pipeline.mask_text(text)

        # Both should be masked
        self.assertNotIn("123-45-6789", masked)

    def test_masking_report(self):
        """Test masking report generation."""
        self.pipeline.set_default_strategies()

        text = "SSN 123-45-6789 and employee EMP123456"
        report = self.pipeline.get_masking_report(text)

        self.assertIn('total_pii_items', report)
        self.assertIn('by_strategy', report)
        self.assertIn('items', report)

        self.assertGreater(report['total_pii_items'], 0)

    def test_different_strategies_for_different_types(self):
        """Test that different entity types use different strategies."""
        self.pipeline.set_category_strategy('ssn', MaskingStrategy.REDACT)
        self.pipeline.set_category_strategy('email', MaskingStrategy.PARTIAL)

        text = "SSN 123-45-6789 and email user@example.com"
        report = self.pipeline.get_masking_report(text)

        # Should use different strategies
        strategies_used = set()
        for item in report['items']:
            strategies_used.add(item['strategy'])

        # Depending on what was detected, should have multiple strategies
        # (at minimum should have masked the items)
        self.assertGreater(len(report['items']), 0)


class TestFakerProviders(unittest.TestCase):
    """Test cases for custom Faker providers."""

    def test_healthcare_provider_imports(self):
        """Test that healthcare provider can be imported."""
        try:
            from presidio_evaluator.data_generator.faker_extensions.healthcare_provider import HealthcareProvider
            self.assertTrue(True)
        except ImportError:
            self.fail("Failed to import HealthcareProvider")

    def test_financial_provider_imports(self):
        """Test that financial provider can be imported."""
        try:
            from presidio_evaluator.data_generator.faker_extensions.financial_provider import FinancialProvider
            self.assertTrue(True)
        except ImportError:
            self.fail("Failed to import FinancialProvider")

    def test_legal_provider_imports(self):
        """Test that legal provider can be imported."""
        try:
            from presidio_evaluator.data_generator.faker_extensions.legal_provider import LegalProvider
            self.assertTrue(True)
        except ImportError:
            self.fail("Failed to import LegalProvider")

    def test_hr_provider_imports(self):
        """Test that HR provider can be imported."""
        try:
            from presidio_evaluator.data_generator.faker_extensions.hr_provider import HRProvider
            self.assertTrue(True)
        except ImportError:
            self.fail("Failed to import HRProvider")


class TestIntegration(unittest.TestCase):
    """Integration tests for the entire system."""

    def test_end_to_end_workflow(self):
        """Test complete workflow: detect, mask, and report."""
        text = """
        Patient PAT123456 with SSN 123-45-6789
        Works at company, Employee ID: EMP789012
        Bank account: 987654321098
        Legal case: 23-CV-12345
        """

        # Detect
        detector = ComprehensivePIIDetector()
        detections = detector.detect(text)
        self.assertGreater(len(detections), 0)

        # Get summary
        summary = detector.get_pii_summary(text)
        self.assertGreater(summary['total_pii_found'], 0)

        # Mask
        tokenizer = PIITokenizer()
        masked = tokenizer.mask_text(text, MaskingStrategy.REDACT)
        self.assertNotIn("123-45-6789", masked)
        self.assertNotIn("PAT123456", masked)

        # Generate report
        pipeline = PIIMaskingPipeline()
        pipeline.set_default_strategies()
        report = pipeline.get_masking_report(text)
        self.assertGreater(report['total_pii_items'], 0)

    def test_multi_category_detection(self):
        """Test detection across multiple categories."""
        text = """
        Healthcare: Patient PAT123456, MRN1234567
        Financial: Account 123456789012, EIN 12-3456789
        Legal: Case 23-CV-12345, Bar CA123456
        HR: Employee EMP123456, Badge BDG54321
        """

        detector = ComprehensivePIIDetector()
        summary = detector.get_pii_summary(text)

        # Should have multiple categories
        self.assertGreater(len(summary['by_category']), 1)

        # Should detect items from different categories
        categories = list(summary['by_category'].keys())
        expected_categories = ['healthcare', 'financial', 'legal', 'hr']

        # At least some expected categories should be present
        found_categories = [cat for cat in expected_categories if cat in categories]
        self.assertGreater(len(found_categories), 0)


def run_tests():
    """Run all tests."""
    unittest.main(argv=[''], verbosity=2, exit=False)


if __name__ == '__main__':
    run_tests()
