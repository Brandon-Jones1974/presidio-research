"""
Comprehensive PII Detector
Multi-domain PII detection for healthcare, financial, legal, and HR data.
"""

import re
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
from enum import Enum


class PIICategory(Enum):
    """Categories of PII."""
    HEALTHCARE = "healthcare"
    FINANCIAL = "financial"
    LEGAL = "legal"
    HR = "hr"
    GENERAL = "general"


class PIISensitivity(Enum):
    """Sensitivity levels for PII."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class PIIDetection:
    """Represents a detected PII entity."""
    entity_type: str
    value: str
    start: int
    end: int
    category: PIICategory
    sensitivity: PIISensitivity
    confidence: float


class ComprehensivePIIDetector:
    """
    Comprehensive PII detector supporting multiple domains:
    - Healthcare (HIPAA compliance)
    - Financial (GLBA, PCI-DSS compliance)
    - Legal (court records, case information)
    - HR (employee records, payroll)
    """

    def __init__(self):
        """Initialize the detector with pattern definitions."""
        self.patterns = self._initialize_patterns()

    def _initialize_patterns(self) -> Dict[str, Dict]:
        """Initialize regex patterns for all PII types."""
        return {
            # Healthcare patterns
            'medical_record_number': {
                'pattern': r'\b(?:MRN|MR|M)\d{6,9}\b',
                'category': PIICategory.HEALTHCARE,
                'sensitivity': PIISensitivity.CRITICAL,
                'name': 'Medical Record Number'
            },
            'patient_id': {
                'pattern': r'\bPAT\d{6}\b',
                'category': PIICategory.HEALTHCARE,
                'sensitivity': PIISensitivity.CRITICAL,
                'name': 'Patient ID'
            },
            'health_plan_id': {
                'pattern': r'\b[A-Z0-9]{4}-[A-Z0-9]{3}-[A-Z0-9]{4}\b',
                'category': PIICategory.HEALTHCARE,
                'sensitivity': PIISensitivity.CRITICAL,
                'name': 'Health Plan Beneficiary Number'
            },
            'npi_number': {
                'pattern': r'\b\d{10}\b',  # National Provider Identifier
                'category': PIICategory.HEALTHCARE,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'NPI Number'
            },
            'dea_number': {
                'pattern': r'\b[ABF][A-Z]\d{7}\b',
                'category': PIICategory.HEALTHCARE,
                'sensitivity': PIISensitivity.CRITICAL,
                'name': 'DEA Number'
            },
            'prescription_number': {
                'pattern': r'\bRX\d{7}\b',
                'category': PIICategory.HEALTHCARE,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Prescription Number'
            },
            'lab_result_id': {
                'pattern': r'\bLAB\d{6}\b',
                'category': PIICategory.HEALTHCARE,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Lab Result ID'
            },
            'encounter_number': {
                'pattern': r'\bENC\d{8}\b',
                'category': PIICategory.HEALTHCARE,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Encounter Number'
            },

            # Financial patterns
            'bank_account_number': {
                'pattern': r'\b\d{8,17}\b',
                'category': PIICategory.FINANCIAL,
                'sensitivity': PIISensitivity.CRITICAL,
                'name': 'Bank Account Number'
            },
            'routing_number': {
                'pattern': r'\b\d{9}\b',
                'category': PIICategory.FINANCIAL,
                'sensitivity': PIISensitivity.CRITICAL,
                'name': 'Routing Number'
            },
            'swift_code': {
                'pattern': r'\b[A-Z]{4}[A-Z]{2}[A-Z0-9]{2}(?:[A-Z0-9]{3})?\b',
                'category': PIICategory.FINANCIAL,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'SWIFT Code'
            },
            'ach_number': {
                'pattern': r'\b\d{15}\b',
                'category': PIICategory.FINANCIAL,
                'sensitivity': PIISensitivity.CRITICAL,
                'name': 'ACH Number'
            },
            'ein_number': {
                'pattern': r'\b\d{2}-\d{7}\b',
                'category': PIICategory.FINANCIAL,
                'sensitivity': PIISensitivity.CRITICAL,
                'name': 'EIN Number'
            },
            'credit_card': {
                'pattern': r'\b(?:\d{4}[-\s]?){3}\d{4}\b',
                'category': PIICategory.FINANCIAL,
                'sensitivity': PIISensitivity.CRITICAL,
                'name': 'Credit Card Number'
            },
            'cvv': {
                'pattern': r'\b\d{3,4}\b',
                'category': PIICategory.FINANCIAL,
                'sensitivity': PIISensitivity.CRITICAL,
                'name': 'CVV'
            },
            'bitcoin_address': {
                'pattern': r'\b(?:1|3|bc1)[a-zA-Z0-9]{25,62}\b',
                'category': PIICategory.FINANCIAL,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Bitcoin Address'
            },
            'ethereum_address': {
                'pattern': r'\b0x[a-fA-F0-9]{40}\b',
                'category': PIICategory.FINANCIAL,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Ethereum Address'
            },
            'investment_account': {
                'pattern': r'\b(?:INV|BRK|RET|IRA)\d{9}\b',
                'category': PIICategory.FINANCIAL,
                'sensitivity': PIISensitivity.CRITICAL,
                'name': 'Investment Account Number'
            },
            'loan_number': {
                'pattern': r'\b(?:LN|ML|AL|PL)\d{10}\b',
                'category': PIICategory.FINANCIAL,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Loan Number'
            },
            'mortgage_number': {
                'pattern': r'\bMTG\d{10}\b',
                'category': PIICategory.FINANCIAL,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Mortgage Number'
            },

            # Legal patterns
            'case_number': {
                'pattern': r'\b\d{2}-(?:CV|CR|FA|PR|BK)-\d{5}\b',
                'category': PIICategory.LEGAL,
                'sensitivity': PIISensitivity.MEDIUM,
                'name': 'Case Number'
            },
            'docket_number': {
                'pattern': r'\b[A-D]-\d{4}-\d{2}\b',
                'category': PIICategory.LEGAL,
                'sensitivity': PIISensitivity.MEDIUM,
                'name': 'Docket Number'
            },
            'bar_number': {
                'pattern': r'\b[A-Z]{2}\d{6}\b',
                'category': PIICategory.LEGAL,
                'sensitivity': PIISensitivity.MEDIUM,
                'name': 'Bar Number'
            },
            'filing_number': {
                'pattern': r'\bFIL\d{10}\b',
                'category': PIICategory.LEGAL,
                'sensitivity': PIISensitivity.MEDIUM,
                'name': 'Filing Number'
            },
            'subpoena_number': {
                'pattern': r'\bSUB\d{6}\b',
                'category': PIICategory.LEGAL,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Subpoena Number'
            },
            'deposition_number': {
                'pattern': r'\bDEP\d{6}\b',
                'category': PIICategory.LEGAL,
                'sensitivity': PIISensitivity.MEDIUM,
                'name': 'Deposition Number'
            },
            'patent_number': {
                'pattern': r'\bUS\s\d{1,3},\d{3},\d{3}\b',
                'category': PIICategory.LEGAL,
                'sensitivity': PIISensitivity.LOW,
                'name': 'Patent Number'
            },
            'trademark_number': {
                'pattern': r'\b\d{8}\b',
                'category': PIICategory.LEGAL,
                'sensitivity': PIISensitivity.LOW,
                'name': 'Trademark Number'
            },
            'parole_number': {
                'pattern': r'\bPR\d{6}\b',
                'category': PIICategory.LEGAL,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Parole Number'
            },
            'probation_number': {
                'pattern': r'\bPB\d{6}\b',
                'category': PIICategory.LEGAL,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Probation Number'
            },
            'inmate_number': {
                'pattern': r'\b#\d{6}\b',
                'category': PIICategory.LEGAL,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Inmate Number'
            },

            # HR patterns
            'employee_id': {
                'pattern': r'\b(?:EMP|E|ID)\d{5,7}\b',
                'category': PIICategory.HR,
                'sensitivity': PIISensitivity.MEDIUM,
                'name': 'Employee ID'
            },
            'badge_number': {
                'pattern': r'\bBDG\d{5}\b',
                'category': PIICategory.HR,
                'sensitivity': PIISensitivity.LOW,
                'name': 'Badge Number'
            },
            'payroll_id': {
                'pattern': r'\bPAY\d{6}\b',
                'category': PIICategory.HR,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Payroll ID'
            },
            'timesheet_id': {
                'pattern': r'\bTS\d{10}\b',
                'category': PIICategory.HR,
                'sensitivity': PIISensitivity.LOW,
                'name': 'Timesheet ID'
            },
            'performance_review_id': {
                'pattern': r'\bPR\d{4}Q[1-4]\d{4}\b',
                'category': PIICategory.HR,
                'sensitivity': PIISensitivity.MEDIUM,
                'name': 'Performance Review ID'
            },
            'w2_form_id': {
                'pattern': r'\bW2-\d{4}-\d{6}\b',
                'category': PIICategory.HR,
                'sensitivity': PIISensitivity.CRITICAL,
                'name': 'W-2 Form ID'
            },
            'i9_form_id': {
                'pattern': r'\bI9-\d{6}\b',
                'category': PIICategory.HR,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'I-9 Form ID'
            },
            'background_check_id': {
                'pattern': r'\bBGC\d{6}\b',
                'category': PIICategory.HR,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Background Check ID'
            },
            'expense_report_id': {
                'pattern': r'\bEXP\d{10}\b',
                'category': PIICategory.HR,
                'sensitivity': PIISensitivity.MEDIUM,
                'name': 'Expense Report ID'
            },
            'workers_comp_claim': {
                'pattern': r'\bWC\d{10}\b',
                'category': PIICategory.HR,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Workers Comp Claim Number'
            },

            # General PII patterns
            'ssn': {
                'pattern': r'\b\d{3}-\d{2}-\d{4}\b',
                'category': PIICategory.GENERAL,
                'sensitivity': PIISensitivity.CRITICAL,
                'name': 'Social Security Number'
            },
            'email': {
                'pattern': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
                'category': PIICategory.GENERAL,
                'sensitivity': PIISensitivity.MEDIUM,
                'name': 'Email Address'
            },
            'phone': {
                'pattern': r'\b(?:\+?1[-.\s]?)?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})\b',
                'category': PIICategory.GENERAL,
                'sensitivity': PIISensitivity.MEDIUM,
                'name': 'Phone Number'
            },
            'ip_address': {
                'pattern': r'\b(?:\d{1,3}\.){3}\d{1,3}\b',
                'category': PIICategory.GENERAL,
                'sensitivity': PIISensitivity.LOW,
                'name': 'IP Address'
            },
            'date_of_birth': {
                'pattern': r'\b(?:0[1-9]|1[0-2])[/-](?:0[1-9]|[12][0-9]|3[01])[/-](?:19|20)\d{2}\b',
                'category': PIICategory.GENERAL,
                'sensitivity': PIISensitivity.HIGH,
                'name': 'Date of Birth'
            },
        }

    def detect(self, text: str, categories: Optional[List[PIICategory]] = None,
               min_confidence: float = 0.5) -> List[PIIDetection]:
        """
        Detect PII in the given text.

        Args:
            text: Text to analyze
            categories: List of PII categories to detect (None = all)
            min_confidence: Minimum confidence threshold (0.0 to 1.0)

        Returns:
            List of PIIDetection objects
        """
        detections = []

        for entity_type, pattern_info in self.patterns.items():
            # Filter by category if specified
            if categories and pattern_info['category'] not in categories:
                continue

            pattern = re.compile(pattern_info['pattern'], re.IGNORECASE)

            for match in pattern.finditer(text):
                # Calculate confidence based on context and pattern specificity
                confidence = self._calculate_confidence(
                    text, match, entity_type, pattern_info
                )

                if confidence >= min_confidence:
                    detection = PIIDetection(
                        entity_type=entity_type,
                        value=match.group(),
                        start=match.start(),
                        end=match.end(),
                        category=pattern_info['category'],
                        sensitivity=pattern_info['sensitivity'],
                        confidence=confidence
                    )
                    detections.append(detection)

        # Remove overlapping detections (keep highest confidence)
        detections = self._remove_overlaps(detections)

        return detections

    def _calculate_confidence(self, text: str, match: re.Match,
                             entity_type: str, pattern_info: Dict) -> float:
        """
        Calculate confidence score for a detection.

        Factors considered:
        - Pattern specificity
        - Context keywords
        - Format validation
        """
        base_confidence = 0.7

        # Boost confidence for highly specific patterns
        if entity_type in ['medical_record_number', 'patient_id', 'employee_id',
                          'case_number', 'dea_number', 'ein_number']:
            base_confidence = 0.9

        # Check for context keywords
        context_start = max(0, match.start() - 50)
        context_end = min(len(text), match.end() + 50)
        context = text[context_start:context_end].lower()

        # Context keywords for different entity types
        context_keywords = {
            'medical_record_number': ['medical', 'patient', 'record', 'mrn', 'hospital'],
            'patient_id': ['patient', 'id', 'medical', 'hospital'],
            'employee_id': ['employee', 'staff', 'worker', 'personnel'],
            'case_number': ['case', 'court', 'lawsuit', 'litigation'],
            'credit_card': ['card', 'credit', 'payment', 'visa', 'mastercard'],
            'ssn': ['social', 'security', 'ssn'],
        }

        if entity_type in context_keywords:
            for keyword in context_keywords[entity_type]:
                if keyword in context:
                    base_confidence = min(1.0, base_confidence + 0.1)
                    break

        return base_confidence

    def _remove_overlaps(self, detections: List[PIIDetection]) -> List[PIIDetection]:
        """Remove overlapping detections, keeping those with highest confidence."""
        if not detections:
            return []

        # Sort by start position
        sorted_detections = sorted(detections, key=lambda d: d.start)
        filtered = [sorted_detections[0]]

        for detection in sorted_detections[1:]:
            last = filtered[-1]

            # Check if overlaps
            if detection.start < last.end:
                # Keep detection with higher confidence
                if detection.confidence > last.confidence:
                    filtered[-1] = detection
            else:
                filtered.append(detection)

        return filtered

    def detect_by_category(self, text: str, category: PIICategory) -> List[PIIDetection]:
        """Detect PII for a specific category."""
        return self.detect(text, categories=[category])

    def get_statistics(self, text: str) -> Dict[str, int]:
        """Get statistics on detected PII types."""
        detections = self.detect(text)
        stats = {}

        for detection in detections:
            if detection.entity_type not in stats:
                stats[detection.entity_type] = 0
            stats[detection.entity_type] += 1

        return stats

    def has_sensitive_pii(self, text: str) -> bool:
        """Check if text contains highly sensitive PII."""
        detections = self.detect(text)
        return any(d.sensitivity in [PIISensitivity.CRITICAL, PIISensitivity.HIGH]
                  for d in detections)

    def get_pii_summary(self, text: str) -> Dict:
        """Get a summary of PII in the text."""
        detections = self.detect(text)

        summary = {
            'total_pii_found': len(detections),
            'by_category': {},
            'by_sensitivity': {},
            'entity_types': set()
        }

        for detection in detections:
            # Count by category
            cat_name = detection.category.value
            if cat_name not in summary['by_category']:
                summary['by_category'][cat_name] = 0
            summary['by_category'][cat_name] += 1

            # Count by sensitivity
            sens_name = detection.sensitivity.value
            if sens_name not in summary['by_sensitivity']:
                summary['by_sensitivity'][sens_name] = 0
            summary['by_sensitivity'][sens_name] += 1

            # Track entity types
            summary['entity_types'].add(detection.entity_type)

        summary['entity_types'] = list(summary['entity_types'])

        return summary
