"""
PII Detection and De-Identification Package

Comprehensive PII detection and masking for:
- Healthcare (HIPAA compliance)
- Financial (GLBA, PCI-DSS compliance)
- Legal (court records)
- HR (employee data)
"""

from .comprehensive_detector import (
    ComprehensivePIIDetector,
    PIIDetection,
    PIICategory,
    PIISensitivity
)
from .tokenization_masking import (
    PIITokenizer,
    PIIMaskingPipeline,
    MaskingStrategy,
    TokenMapping
)

__all__ = [
    'ComprehensivePIIDetector',
    'PIIDetection',
    'PIICategory',
    'PIISensitivity',
    'PIITokenizer',
    'PIIMaskingPipeline',
    'MaskingStrategy',
    'TokenMapping'
]

__version__ = '1.0.0'
