"""
PII Tokenization and Masking Module
Provides various de-identification strategies for detected PII.
"""

import hashlib
import secrets
import string
from typing import Dict, List, Optional, Callable
from enum import Enum
from dataclasses import dataclass

from .comprehensive_detector import PIIDetection, ComprehensivePIIDetector


class MaskingStrategy(Enum):
    """Available masking strategies."""
    REDACT = "redact"  # Replace with [REDACTED]
    PARTIAL = "partial"  # Show partial data (e.g., ***-**-1234)
    HASH = "hash"  # Replace with hash value
    TOKEN = "token"  # Replace with reversible token
    SYNTHETIC = "synthetic"  # Replace with synthetic but realistic data
    ENCRYPT = "encrypt"  # Encrypt the value
    CATEGORY = "category"  # Replace with category label (e.g., [SSN])


@dataclass
class TokenMapping:
    """Mapping between original value and token."""
    original: str
    token: str
    entity_type: str
    masked_value: str


class PIITokenizer:
    """
    Handles tokenization and de-identification of PII data.
    Supports multiple masking strategies and maintains reversible mappings.
    """

    def __init__(self, secret_key: Optional[str] = None):
        """
        Initialize the tokenizer.

        Args:
            secret_key: Secret key for encryption/hashing (auto-generated if None)
        """
        self.detector = ComprehensivePIIDetector()
        self.secret_key = secret_key or secrets.token_hex(32)
        self.token_mappings: Dict[str, TokenMapping] = {}
        self._token_counter = 0

    def mask_text(self, text: str, strategy: MaskingStrategy = MaskingStrategy.REDACT,
                  preserve_structure: bool = True) -> str:
        """
        Mask PII in text using the specified strategy.

        Args:
            text: Text to mask
            strategy: Masking strategy to use
            preserve_structure: Whether to preserve text structure (length, format)

        Returns:
            Masked text
        """
        detections = self.detector.detect(text)

        # Sort detections in reverse order to replace from end to start
        # (preserves earlier positions)
        detections.sort(key=lambda d: d.start, reverse=True)

        masked_text = text
        for detection in detections:
            masked_value = self._apply_masking_strategy(
                detection, strategy, preserve_structure
            )

            # Replace in text
            masked_text = (
                masked_text[:detection.start] +
                masked_value +
                masked_text[detection.end:]
            )

        return masked_text

    def mask_and_tokenize(self, text: str, strategy: MaskingStrategy = MaskingStrategy.TOKEN) -> str:
        """
        Mask PII and create reversible token mappings.

        Args:
            text: Text to mask
            strategy: Masking strategy to use

        Returns:
            Masked text with token mappings stored
        """
        detections = self.detector.detect(text)
        detections.sort(key=lambda d: d.start, reverse=True)

        masked_text = text
        for detection in detections:
            # Generate token
            token = self._generate_token(detection)

            # Apply masking
            masked_value = self._apply_masking_strategy(detection, strategy, True)

            # Store mapping
            mapping = TokenMapping(
                original=detection.value,
                token=token,
                entity_type=detection.entity_type,
                masked_value=masked_value
            )
            self.token_mappings[token] = mapping

            # Replace in text
            masked_text = (
                masked_text[:detection.start] +
                masked_value +
                masked_text[detection.end:]
            )

        return masked_text

    def unmask_text(self, masked_text: str) -> str:
        """
        Restore original values from masked text using token mappings.

        Args:
            masked_text: Text with masked PII

        Returns:
            Original text with PII restored
        """
        unmasked_text = masked_text

        # Replace masked values with originals
        for token, mapping in self.token_mappings.items():
            unmasked_text = unmasked_text.replace(mapping.masked_value, mapping.original)

        return unmasked_text

    def _apply_masking_strategy(self, detection: PIIDetection,
                               strategy: MaskingStrategy,
                               preserve_structure: bool) -> str:
        """Apply the specified masking strategy to a detection."""
        value = detection.value

        if strategy == MaskingStrategy.REDACT:
            return "[REDACTED]"

        elif strategy == MaskingStrategy.PARTIAL:
            return self._partial_mask(value, detection.entity_type)

        elif strategy == MaskingStrategy.HASH:
            return self._hash_value(value)

        elif strategy == MaskingStrategy.TOKEN:
            return self._generate_token(detection)

        elif strategy == MaskingStrategy.SYNTHETIC:
            return self._generate_synthetic(detection)

        elif strategy == MaskingStrategy.CATEGORY:
            return f"[{detection.entity_type.upper()}]"

        elif strategy == MaskingStrategy.ENCRYPT:
            return self._encrypt_value(value)

        else:
            return "[REDACTED]"

    def _partial_mask(self, value: str, entity_type: str) -> str:
        """
        Create partial mask showing only last few characters.

        Examples:
            123-45-6789 -> ***-**-6789
            account123456 -> account***456
        """
        if len(value) <= 4:
            return "*" * len(value)

        # Different strategies for different entity types
        if entity_type in ['ssn', 'credit_card']:
            # Show last 4 digits
            if '-' in value:
                parts = value.split('-')
                masked_parts = ['*' * len(p) for p in parts[:-1]]
                return '-'.join(masked_parts + [parts[-1]])
            else:
                return '*' * (len(value) - 4) + value[-4:]

        elif entity_type in ['email']:
            # Show first letter and domain
            if '@' in value:
                local, domain = value.split('@', 1)
                return local[0] + '*' * (len(local) - 1) + '@' + domain
            return value

        elif entity_type in ['phone']:
            # Show last 4 digits
            digits = ''.join(c for c in value if c.isdigit())
            if len(digits) >= 4:
                return '*' * (len(value) - 4) + value[-4:]
            return value

        else:
            # Generic: show last 4 characters
            return '*' * (len(value) - 4) + value[-4:]

    def _hash_value(self, value: str) -> str:
        """Create SHA-256 hash of value with secret key."""
        hash_input = f"{self.secret_key}{value}".encode()
        hash_value = hashlib.sha256(hash_input).hexdigest()
        return f"HASH_{hash_value[:16]}"

    def _generate_token(self, detection: PIIDetection) -> str:
        """Generate a unique token for a PII value."""
        self._token_counter += 1
        prefix = detection.entity_type[:3].upper()
        return f"TOKEN_{prefix}_{self._token_counter:06d}"

    def _generate_synthetic(self, detection: PIIDetection) -> str:
        """
        Generate synthetic but realistic replacement data.

        For now, returns a format-preserving placeholder.
        In production, would use the Faker providers to generate realistic data.
        """
        entity_type = detection.entity_type
        value = detection.value

        # Preserve format and length
        if entity_type == 'ssn':
            return "XXX-XX-XXXX"
        elif entity_type == 'email':
            return "user@example.com"
        elif entity_type == 'phone':
            return "(555) 555-5555"
        elif entity_type == 'credit_card':
            return "4111-1111-1111-1111"
        elif entity_type in ['employee_id', 'patient_id']:
            # Preserve prefix, randomize numbers
            prefix = ''.join(c for c in value if c.isalpha())
            number_length = sum(1 for c in value if c.isdigit())
            return prefix + 'X' * number_length
        else:
            # Generic: replace with X's preserving structure
            result = []
            for c in value:
                if c.isalpha():
                    result.append('X')
                elif c.isdigit():
                    result.append('9')
                else:
                    result.append(c)
            return ''.join(result)

    def _encrypt_value(self, value: str) -> str:
        """
        Simple encryption placeholder.

        In production, would use proper encryption like Fernet or AES.
        """
        # For now, use base64-like encoding with hash
        import base64
        encoded = base64.b64encode(value.encode()).decode()
        return f"ENC_{encoded[:32]}"

    def get_token_mappings(self) -> Dict[str, TokenMapping]:
        """Get all token mappings."""
        return self.token_mappings.copy()

    def clear_mappings(self):
        """Clear all token mappings."""
        self.token_mappings.clear()
        self._token_counter = 0

    def export_mappings(self, filepath: str):
        """Export token mappings to a file (JSON format)."""
        import json

        export_data = {
            token: {
                'original': mapping.original,
                'token': mapping.token,
                'entity_type': mapping.entity_type,
                'masked_value': mapping.masked_value
            }
            for token, mapping in self.token_mappings.items()
        }

        with open(filepath, 'w') as f:
            json.dump(export_data, f, indent=2)

    def import_mappings(self, filepath: str):
        """Import token mappings from a file."""
        import json

        with open(filepath, 'r') as f:
            import_data = json.load(f)

        for token, data in import_data.items():
            mapping = TokenMapping(
                original=data['original'],
                token=data['token'],
                entity_type=data['entity_type'],
                masked_value=data['masked_value']
            )
            self.token_mappings[token] = mapping


class PIIMaskingPipeline:
    """
    Pipeline for applying different masking strategies to different PII categories.
    """

    def __init__(self):
        """Initialize the masking pipeline."""
        self.tokenizer = PIITokenizer()
        self.category_strategies: Dict[str, MaskingStrategy] = {}

    def set_category_strategy(self, entity_type: str, strategy: MaskingStrategy):
        """Set masking strategy for a specific entity type."""
        self.category_strategies[entity_type] = strategy

    def set_default_strategies(self):
        """Set default masking strategies by sensitivity."""
        # Critical PII: Full redaction or tokenization
        critical_entities = [
            'ssn', 'credit_card', 'medical_record_number', 'patient_id',
            'bank_account_number', 'routing_number', 'ein_number'
        ]
        for entity in critical_entities:
            self.category_strategies[entity] = MaskingStrategy.REDACT

        # High sensitivity: Partial masking
        high_sensitivity = [
            'dea_number', 'npi_number', 'loan_number', 'mortgage_number',
            'employee_id', 'payroll_id'
        ]
        for entity in high_sensitivity:
            self.category_strategies[entity] = MaskingStrategy.PARTIAL

        # Medium sensitivity: Category labels
        medium_sensitivity = [
            'email', 'phone', 'case_number', 'bar_number'
        ]
        for entity in medium_sensitivity:
            self.category_strategies[entity] = MaskingStrategy.CATEGORY

    def mask_text(self, text: str) -> str:
        """
        Mask text using category-specific strategies.

        Args:
            text: Text to mask

        Returns:
            Masked text
        """
        detections = self.tokenizer.detector.detect(text)
        detections.sort(key=lambda d: d.start, reverse=True)

        masked_text = text
        for detection in detections:
            # Get strategy for this entity type
            strategy = self.category_strategies.get(
                detection.entity_type,
                MaskingStrategy.REDACT  # Default
            )

            masked_value = self.tokenizer._apply_masking_strategy(
                detection, strategy, True
            )

            # Replace in text
            masked_text = (
                masked_text[:detection.start] +
                masked_value +
                masked_text[detection.end:]
            )

        return masked_text

    def get_masking_report(self, text: str) -> Dict:
        """
        Get a report of what would be masked.

        Args:
            text: Text to analyze

        Returns:
            Report dictionary with masking details
        """
        detections = self.tokenizer.detector.detect(text)

        report = {
            'total_pii_items': len(detections),
            'by_strategy': {},
            'items': []
        }

        for detection in detections:
            strategy = self.category_strategies.get(
                detection.entity_type,
                MaskingStrategy.REDACT
            )

            strategy_name = strategy.value
            if strategy_name not in report['by_strategy']:
                report['by_strategy'][strategy_name] = 0
            report['by_strategy'][strategy_name] += 1

            masked_value = self.tokenizer._apply_masking_strategy(
                detection, strategy, True
            )

            report['items'].append({
                'entity_type': detection.entity_type,
                'original_value': detection.value,
                'masked_value': masked_value,
                'strategy': strategy_name,
                'sensitivity': detection.sensitivity.value,
                'position': f"{detection.start}-{detection.end}"
            })

        return report
