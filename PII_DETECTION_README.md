# Comprehensive PII Detection and De-Identification System

A complete, production-ready system for detecting and masking Personally Identifiable Information (PII) across multiple domains: Healthcare, Financial, Legal, and HR data.

## Features

### Multi-Domain PII Detection

- **Healthcare (HIPAA Compliance)**
  - Medical Record Numbers (MRN)
  - Patient IDs
  - Health Plan Beneficiary Numbers
  - NPI Numbers
  - DEA Numbers
  - Prescription Numbers
  - Lab Result IDs
  - Encounter Numbers

- **Financial (GLBA, PCI-DSS Compliance)**
  - Bank Account Numbers
  - Routing Numbers
  - SWIFT Codes
  - ACH Numbers
  - EIN Numbers
  - Credit Cards
  - CVV Codes
  - Bitcoin/Ethereum Addresses
  - Investment Account Numbers
  - Loan/Mortgage Numbers

- **Legal**
  - Case Numbers
  - Docket Numbers
  - Bar Numbers
  - Filing Numbers
  - Subpoena Numbers
  - Deposition Numbers
  - Patent/Trademark Numbers
  - Parole/Probation Numbers
  - Inmate Numbers

- **HR (Human Resources)**
  - Employee IDs
  - Badge Numbers
  - Payroll IDs
  - Timesheet IDs
  - Performance Review IDs
  - W-2 Form IDs
  - I-9 Form IDs
  - Background Check IDs
  - Workers Comp Claims

- **General PII**
  - Social Security Numbers (SSN)
  - Email Addresses
  - Phone Numbers
  - IP Addresses
  - Dates of Birth

### Advanced Masking Strategies

1. **REDACT** - Complete replacement with `[REDACTED]`
2. **PARTIAL** - Show partial data (e.g., `***-**-6789`)
3. **HASH** - Replace with hash value
4. **TOKEN** - Reversible tokenization with mapping
5. **SYNTHETIC** - Replace with synthetic but realistic data
6. **CATEGORY** - Replace with category label (e.g., `[SSN]`)
7. **ENCRYPT** - Encrypt the value

### Sensitivity Levels

- **CRITICAL** - SSN, credit cards, medical records
- **HIGH** - DEA numbers, loan numbers, background checks
- **MEDIUM** - Email, phone, case numbers
- **LOW** - Badge numbers, IP addresses

## Installation

### Prerequisites

```bash
pip install faker
```

### Setup

The system is organized into the following structure:

```
presidio-research/
├── pii_detection/
│   ├── __init__.py
│   ├── comprehensive_detector.py
│   └── tokenization_masking.py
├── presidio_evaluator/
│   └── data_generator/
│       └── faker_extensions/
│           ├── healthcare_provider.py
│           ├── financial_provider.py
│           ├── legal_provider.py
│           └── hr_provider.py
├── examples/
│   └── pii_detection_example.py
└── tests/
    └── test_pii_detection.py
```

## Usage

### Basic Detection

```python
from pii_detection import ComprehensivePIIDetector, PIICategory

detector = ComprehensivePIIDetector()

text = "Patient PAT123456 has SSN 123-45-6789"
detections = detector.detect(text)

for detection in detections:
    print(f"{detection.entity_type}: {detection.value}")
    print(f"Sensitivity: {detection.sensitivity.value}")
    print(f"Confidence: {detection.confidence}")
```

### Category-Specific Detection

```python
# Detect only healthcare PII
healthcare_pii = detector.detect_by_category(text, PIICategory.HEALTHCARE)

# Detect only financial PII
financial_pii = detector.detect_by_category(text, PIICategory.FINANCIAL)
```

### Simple Masking

```python
from pii_detection import PIITokenizer, MaskingStrategy

tokenizer = PIITokenizer()

# Complete redaction
masked = tokenizer.mask_text(text, MaskingStrategy.REDACT)
# Result: "Patient [REDACTED] has SSN [REDACTED]"

# Partial masking
masked = tokenizer.mask_text(text, MaskingStrategy.PARTIAL)
# Result: "Patient PAT***456 has SSN ***-**-6789"

# Category labeling
masked = tokenizer.mask_text(text, MaskingStrategy.CATEGORY)
# Result: "Patient [PATIENT_ID] has SSN [SSN]"
```

### Tokenization with Reversible Mapping

```python
tokenizer = PIITokenizer()

# Mask with tokenization
masked = tokenizer.mask_and_tokenize(text, MaskingStrategy.TOKEN)

# Get mappings
mappings = tokenizer.get_token_mappings()
for token, mapping in mappings.items():
    print(f"{mapping.masked_value} -> {mapping.original}")

# Restore original
original = tokenizer.unmask_text(masked)

# Export/import mappings
tokenizer.export_mappings("mappings.json")
tokenizer.import_mappings("mappings.json")
```

### Advanced Pipeline with Custom Strategies

```python
from pii_detection import PIIMaskingPipeline, MaskingStrategy

pipeline = PIIMaskingPipeline()

# Set default strategies (by sensitivity)
pipeline.set_default_strategies()

# Or customize per entity type
pipeline.set_category_strategy('ssn', MaskingStrategy.REDACT)
pipeline.set_category_strategy('email', MaskingStrategy.PARTIAL)
pipeline.set_category_strategy('employee_id', MaskingStrategy.CATEGORY)

# Apply masking
masked = pipeline.mask_text(text)

# Get detailed report
report = pipeline.get_masking_report(text)
print(f"Total PII items: {report['total_pii_items']}")
print(f"By strategy: {report['by_strategy']}")
```

### PII Statistics and Analysis

```python
# Get statistics
stats = detector.get_statistics(text)
# Returns: {'ssn': 1, 'patient_id': 1, 'email': 2, ...}

# Get comprehensive summary
summary = detector.get_pii_summary(text)
print(f"Total PII: {summary['total_pii_found']}")
print(f"By category: {summary['by_category']}")
print(f"By sensitivity: {summary['by_sensitivity']}")

# Check for sensitive PII
has_sensitive = detector.has_sensitive_pii(text)
```

## Faker Providers for Data Generation

Generate realistic synthetic PII data for testing:

### Healthcare Provider

```python
from faker import Faker
from presidio_evaluator.data_generator.faker_extensions.healthcare_provider import HealthcareProvider

fake = Faker()
fake.add_provider(HealthcareProvider)

print(fake.medical_record_number())  # MRN1234567
print(fake.patient_id())              # PAT123456
print(fake.prescription_number())     # RX7654321
print(fake.npi_number())              # 1234567890
print(fake.medication_name())         # Lisinopril
print(fake.hospital_name())           # Chicago General Hospital
```

### Financial Provider

```python
from presidio_evaluator.data_generator.faker_extensions.financial_provider import FinancialProvider

fake = Faker()
fake.add_provider(FinancialProvider)

print(fake.bank_account_number())     # 123456789012
print(fake.routing_number())          # 021000021
print(fake.swift_code())              # CHASUS33XXX
print(fake.ein_number())              # 12-3456789
print(fake.bitcoin_address())         # 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa
print(fake.investment_account_number()) # INV987654321
```

### Legal Provider

```python
from presidio_evaluator.data_generator.faker_extensions.legal_provider import LegalProvider

fake = Faker()
fake.add_provider(LegalProvider)

print(fake.case_number())             # 23-CV-12345
print(fake.bar_number())              # CA123456
print(fake.court_name())              # U.S. District Court for the Northern District of CA
print(fake.attorney_name())           # John Smith, Esq.
print(fake.patent_number())           # US 10,123,456
```

### HR Provider

```python
from presidio_evaluator.data_generator.faker_extensions.hr_provider import HRProvider

fake = Faker()
fake.add_provider(HRProvider)

print(fake.employee_id())             # EMP123456
print(fake.badge_number())            # BDG54321
print(fake.payroll_id())              # PAY789012
print(fake.base_salary())             # $125,000
print(fake.department_name())         # Engineering
print(fake.job_title())               # Senior Software Engineer
```

## Running Examples

```bash
# Run comprehensive examples
python examples/pii_detection_example.py
```

This will demonstrate:
- Healthcare data detection and masking
- Financial data detection and masking
- Legal data detection and masking
- HR data detection and masking
- Multi-strategy masking pipeline
- PII statistics and analysis

## Running Tests

```bash
# Run all tests
python -m pytest tests/test_pii_detection.py -v

# Or using unittest
python tests/test_pii_detection.py
```

Test coverage includes:
- Detection for all PII categories
- All masking strategies
- Tokenization and reversibility
- Masking pipeline
- Faker provider imports
- Integration tests

## Compliance

### HIPAA (Healthcare)
- Detects all 18 HIPAA identifiers
- Supports de-identification under Safe Harbor method
- Configurable masking strategies for different sensitivity levels

### GLBA (Financial)
- Detects financial account numbers and identifiers
- Supports secure tokenization
- Hash-based de-identification

### PCI-DSS (Payment Cards)
- Credit card number detection
- CVV masking
- Partial masking support (show last 4 digits)

### General Privacy Laws (GDPR, CCPA)
- Comprehensive PII detection
- Right to be forgotten support (complete redaction)
- Data minimization support (partial masking)

## Architecture

### Detection Flow

1. **Text Input** → Comprehensive PII Detector
2. **Pattern Matching** → Regex-based detection with context analysis
3. **Confidence Scoring** → Based on pattern specificity and context
4. **Overlap Resolution** → Remove overlapping detections
5. **Return Detections** → With entity type, position, sensitivity, confidence

### Masking Flow

1. **Text Input** → PII Tokenizer or Masking Pipeline
2. **Detection** → Use Comprehensive Detector
3. **Strategy Selection** → Per entity type or global
4. **Masking Application** → Apply selected strategy
5. **Token Mapping** (optional) → Store reversible mappings
6. **Return Masked Text**

## Best Practices

### For Healthcare Data
```python
pipeline = PIIMaskingPipeline()
pipeline.set_category_strategy('medical_record_number', MaskingStrategy.REDACT)
pipeline.set_category_strategy('patient_id', MaskingStrategy.REDACT)
pipeline.set_category_strategy('ssn', MaskingStrategy.REDACT)
```

### For Financial Data
```python
pipeline.set_category_strategy('credit_card', MaskingStrategy.PARTIAL)
pipeline.set_category_strategy('bank_account_number', MaskingStrategy.REDACT)
pipeline.set_category_strategy('routing_number', MaskingStrategy.REDACT)
```

### For Development/Testing
```python
# Use tokenization for reversibility
tokenizer = PIITokenizer()
masked = tokenizer.mask_and_tokenize(text, MaskingStrategy.TOKEN)

# Export mappings for later restoration
tokenizer.export_mappings("dev_mappings.json")

# Test with synthetic data
from faker import Faker
fake = Faker()
fake.add_provider(HealthcareProvider)
test_data = f"Patient {fake.patient_id()} with MRN {fake.medical_record_number()}"
```

### For Production
```python
# Use secure hashing or complete redaction
pipeline.set_default_strategies()
masked = pipeline.mask_text(sensitive_text)

# Always validate
assert not detector.has_sensitive_pii(masked), "Sensitive PII still present!"
```

## Performance Considerations

- **Detection**: O(n*m) where n = text length, m = number of patterns
- **Optimization**: Category-specific detection reduces pattern matching
- **Caching**: Consider caching detector instances for repeated use
- **Batch Processing**: Process multiple texts in parallel for better throughput

## Limitations and Future Enhancements

### Current Limitations
- Regex-based detection (no ML models)
- English language only
- Limited context understanding
- No OCR or image processing

### Planned Enhancements
- Machine learning-based detection
- Multi-language support
- Named Entity Recognition (NER) integration
- PDF and image processing
- Real-time streaming support
- Database integration

## Contributing

To add new PII types:

1. Add pattern to `comprehensive_detector.py`:
```python
'new_entity_type': {
    'pattern': r'regex_pattern',
    'category': PIICategory.CATEGORY,
    'sensitivity': PIISensitivity.LEVEL,
    'name': 'Display Name'
}
```

2. Add Faker provider method if needed
3. Add tests
4. Update documentation

## License

This project is part of the Presidio Research framework.

## Support

For issues, questions, or contributions, please refer to the main Presidio Research repository.

## Acknowledgments

Built on top of the Microsoft Presidio Research framework for PII detection and anonymization evaluation.
