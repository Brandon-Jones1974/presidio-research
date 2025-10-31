"""
Comprehensive PII Detection and De-Identification Example

This script demonstrates how to use the PII detection and masking system
for healthcare, financial, legal, and HR data.
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from pii_detection import (
    ComprehensivePIIDetector,
    PIITokenizer,
    PIIMaskingPipeline,
    MaskingStrategy,
    PIICategory
)


def print_separator():
    """Print a visual separator."""
    print("\n" + "=" * 80 + "\n")


def example_healthcare_data():
    """Example with healthcare data."""
    print("HEALTHCARE DATA EXAMPLE")
    print_separator()

    text = """
    Patient Medical Record
    ======================
    Patient ID: PAT123456
    Medical Record Number: MRN7654321
    Health Plan ID: 1EG4-TE5-MK73

    Patient: John Doe
    DOB: 05/15/1980
    SSN: 123-45-6789
    Phone: (555) 123-4567
    Email: john.doe@email.com

    Provider: Dr. Sarah Smith, MD
    NPI: 1234567890
    DEA Number: AS1234567

    Prescriptions:
    - RX7654321: Lisinopril 10mg
    - RX8765432: Metformin 500mg

    Lab Results: LAB456789
    Encounter Number: ENC12345678
    """

    detector = ComprehensivePIIDetector()
    detections = detector.detect_by_category(text, PIICategory.HEALTHCARE)

    print("Original Text:")
    print(text)

    print("\nDetected Healthcare PII:")
    for detection in detections:
        print(f"  - {detection.entity_type}: {detection.value}")
        print(f"    Sensitivity: {detection.sensitivity.value}")
        print(f"    Confidence: {detection.confidence:.2f}")
        print()

    # Apply masking
    tokenizer = PIITokenizer()
    masked_text = tokenizer.mask_text(text, MaskingStrategy.REDACT)

    print("Masked Text (REDACT strategy):")
    print(masked_text)


def example_financial_data():
    """Example with financial data."""
    print_separator()
    print("FINANCIAL DATA EXAMPLE")
    print_separator()

    text = """
    Financial Account Statement
    ============================
    Account Holder: Jane Smith
    SSN: 987-65-4321
    Email: jane.smith@email.com

    Bank Account: 123456789012
    Routing Number: 021000021
    SWIFT: CHASUS33XXX

    Credit Card: 4532-1234-5678-9010
    CVV: 123

    Investment Account: INV987654321
    Loan Number: LN1234567890
    Mortgage: MTG9876543210

    EIN: 12-3456789
    Bitcoin Wallet: 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa
    Ethereum Wallet: 0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb2

    Transaction ID: TXN202410310000ABCD
    """

    detector = ComprehensivePIIDetector()
    detections = detector.detect_by_category(text, PIICategory.FINANCIAL)

    print("Original Text:")
    print(text)

    print("\nDetected Financial PII:")
    for detection in detections:
        print(f"  - {detection.entity_type}: {detection.value}")
        print(f"    Sensitivity: {detection.sensitivity.value}")

    # Apply partial masking
    tokenizer = PIITokenizer()
    masked_text = tokenizer.mask_text(text, MaskingStrategy.PARTIAL)

    print("\nMasked Text (PARTIAL strategy):")
    print(masked_text)


def example_legal_data():
    """Example with legal data."""
    print_separator()
    print("LEGAL DATA EXAMPLE")
    print_separator()

    text = """
    Legal Case Summary
    ==================
    Case Number: 23-CV-12345
    Docket Number: A-1234-23

    Attorney: Michael Johnson, Esq.
    Bar Number: CA123456
    Law Firm: Johnson & Associates

    Court: U.S. District Court for the Northern District of CA
    Judge: Hon. Robert Williams

    Filing Number: FIL20231234567
    Subpoena Number: SUB123456
    Deposition Number: DEP654321

    Settlement Amount: $250,000
    Patent Number: US 10,123,456
    Parole Number: PR987654
    """

    detector = ComprehensivePIIDetector()
    detections = detector.detect_by_category(text, PIICategory.LEGAL)

    print("Original Text:")
    print(text)

    print("\nDetected Legal PII:")
    for detection in detections:
        print(f"  - {detection.entity_type}: {detection.value}")
        print(f"    Sensitivity: {detection.sensitivity.value}")

    # Apply category labeling
    tokenizer = PIITokenizer()
    masked_text = tokenizer.mask_text(text, MaskingStrategy.CATEGORY)

    print("\nMasked Text (CATEGORY strategy):")
    print(masked_text)


def example_hr_data():
    """Example with HR data."""
    print_separator()
    print("HR DATA EXAMPLE")
    print_separator()

    text = """
    Employee Personnel Record
    =========================
    Employee ID: EMP123456
    Badge Number: BDG54321
    Payroll ID: PAY789012

    Name: Robert Martinez
    SSN: 456-78-9012
    DOB: 08/22/1985
    Email: robert.martinez@company.com
    Phone: (555) 987-6543

    Department: Engineering
    Job Title: Senior Software Engineer
    Hire Date: 2020-03-15
    Base Salary: $125,000

    Performance Review ID: PR2024Q3456
    Timesheet ID: TS2024101234

    Benefits:
    - Insurance Policy: AB1234567890
    - 401(k) Account: RET456789012

    Emergency Contact: Maria Martinez (555) 111-2222

    Background Check ID: BGC789012
    W-2 Form ID: W2-2023-123456
    I-9 Form ID: I9-654321

    Workers Comp Claim: WC2024123456
    """

    detector = ComprehensivePIIDetector()
    detections = detector.detect_by_category(text, PIICategory.HR)

    print("Original Text:")
    print(text)

    print("\nDetected HR PII:")
    for detection in detections:
        print(f"  - {detection.entity_type}: {detection.value}")
        print(f"    Sensitivity: {detection.sensitivity.value}")

    # Apply tokenization with reversible mapping
    tokenizer = PIITokenizer()
    masked_text = tokenizer.mask_and_tokenize(text, MaskingStrategy.TOKEN)

    print("\nMasked Text (TOKEN strategy with mapping):")
    print(masked_text)

    print("\nToken Mappings:")
    mappings = tokenizer.get_token_mappings()
    for token, mapping in mappings.items():
        print(f"  {mapping.masked_value} -> {mapping.original}")


def example_masking_pipeline():
    """Example using masking pipeline with different strategies."""
    print_separator()
    print("MASKING PIPELINE EXAMPLE")
    print_separator()

    text = """
    Multi-Domain Document
    =====================
    Employee: Sarah Johnson (EMP789012)
    SSN: 123-45-6789
    Email: sarah.johnson@company.com
    Phone: (555) 234-5678

    Medical Info:
    - Patient ID: PAT654321
    - Medical Record: MRN9876543
    - Prescription: RX1234567

    Financial Info:
    - Bank Account: 987654321098
    - Credit Card: 4111-1111-1111-1111
    - Investment Account: INV123456789

    Legal Info:
    - Case Number: 24-CV-56789
    - Bar Number: NY987654
    """

    # Create pipeline with custom strategies
    pipeline = PIIMaskingPipeline()
    pipeline.set_default_strategies()

    # Generate masking report
    report = pipeline.get_masking_report(text)

    print("Original Text:")
    print(text)

    print("\nMasking Report:")
    print(f"Total PII items found: {report['total_pii_items']}")
    print("\nBy Strategy:")
    for strategy, count in report['by_strategy'].items():
        print(f"  {strategy}: {count} items")

    print("\nDetailed Items:")
    for item in report['items']:
        print(f"  - {item['entity_type']}: {item['original_value']}")
        print(f"    Masked as: {item['masked_value']}")
        print(f"    Strategy: {item['strategy']}")
        print(f"    Sensitivity: {item['sensitivity']}")
        print()

    # Apply masking
    masked_text = pipeline.mask_text(text)

    print("Masked Text:")
    print(masked_text)


def example_statistics():
    """Example showing PII statistics."""
    print_separator()
    print("PII STATISTICS EXAMPLE")
    print_separator()

    text = """
    This document contains various PII:
    - SSN: 123-45-6789
    - Email: user@example.com, admin@company.com
    - Phone: (555) 123-4567, (555) 987-6543
    - Patient ID: PAT123456
    - Employee ID: EMP789012
    - Credit Card: 4532-1234-5678-9010
    - Case Number: 23-CV-12345
    """

    detector = ComprehensivePIIDetector()

    # Get statistics
    stats = detector.get_statistics(text)
    summary = detector.get_pii_summary(text)

    print("Text:")
    print(text)

    print("\nPII Statistics:")
    print(f"Total PII found: {summary['total_pii_found']}")

    print("\nBy Category:")
    for category, count in summary['by_category'].items():
        print(f"  {category}: {count}")

    print("\nBy Sensitivity:")
    for sensitivity, count in summary['by_sensitivity'].items():
        print(f"  {sensitivity}: {count}")

    print("\nEntity Type Counts:")
    for entity_type, count in stats.items():
        print(f"  {entity_type}: {count}")

    print(f"\nContains highly sensitive PII: {detector.has_sensitive_pii(text)}")


def main():
    """Run all examples."""
    print("=" * 80)
    print("COMPREHENSIVE PII DETECTION AND DE-IDENTIFICATION EXAMPLES")
    print("=" * 80)

    # Run all examples
    example_healthcare_data()
    example_financial_data()
    example_legal_data()
    example_hr_data()
    example_masking_pipeline()
    example_statistics()

    print_separator()
    print("All examples completed!")
    print_separator()


if __name__ == "__main__":
    main()
