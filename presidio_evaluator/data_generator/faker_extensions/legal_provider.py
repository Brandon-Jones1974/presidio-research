"""
Legal PII Provider for Faker
Generates realistic legal-related PII data including case numbers, court names,
attorney licenses, bar numbers, and other legal identifiers.
"""

import random
import string
from datetime import datetime, timedelta
from faker.providers import BaseProvider


class LegalProvider(BaseProvider):
    """
    Provider for legal-related PII data.
    Supports generation of court, attorney, and legal document identifiers.
    """

    # Court types
    court_types = [
        "District Court", "Circuit Court", "Superior Court", "Municipal Court",
        "Family Court", "Probate Court", "Bankruptcy Court", "Tax Court",
        "Court of Appeals", "Supreme Court", "Juvenile Court", "Traffic Court"
    ]

    # Legal practice areas
    practice_areas = [
        "Criminal Defense", "Civil Litigation", "Family Law", "Corporate Law",
        "Real Estate", "Personal Injury", "Immigration", "Tax Law",
        "Intellectual Property", "Employment Law", "Estate Planning", "Bankruptcy"
    ]

    # Case types
    case_types = [
        "Civil", "Criminal", "Family", "Probate", "Bankruptcy", "Small Claims",
        "Traffic", "Juvenile", "Appeals", "Class Action"
    ]

    # Document types
    legal_documents = [
        "Complaint", "Answer", "Motion", "Brief", "Affidavit", "Deposition",
        "Subpoena", "Settlement Agreement", "Judgment", "Order", "Pleading",
        "Contract", "Will", "Trust", "Power of Attorney", "Divorce Decree"
    ]

    # US States (for jurisdiction)
    states = [
        "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA",
        "HI", "ID", "IL", "IN", "IA", "KS", "KY", "LA", "ME", "MD",
        "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH", "NJ",
        "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI", "SC",
        "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY"
    ]

    def case_number(self, year: int = None) -> str:
        """Generate a court case number."""
        if year is None:
            year = random.randint(2015, 2024)

        # Format: YY-CV-NNNNN or YY-CR-NNNNN
        case_type = random.choice(['CV', 'CR', 'FA', 'PR', 'BK'])
        number = random.randint(10000, 99999)
        return f"{year % 100:02d}-{case_type}-{number}"

    def docket_number(self) -> str:
        """Generate a docket number."""
        # Format: A-NNNN-YY
        prefix = random.choice(['A', 'B', 'C', 'D'])
        number = random.randint(1000, 9999)
        year = random.randint(15, 24)
        return f"{prefix}-{number}-{year}"

    def bar_number(self, state: str = None) -> str:
        """Generate a state bar attorney number."""
        if state is None:
            state = random.choice(self.states)
        number = random.randint(100000, 999999)
        return f"{state}{number}"

    def attorney_license_number(self) -> str:
        """Generate an attorney license number."""
        return self.bar_number()

    def court_name(self, state: str = None) -> str:
        """Generate a court name."""
        if state is None:
            state = random.choice(self.states)

        court_type = random.choice(self.court_types)

        # Some courts are federal, others state/county
        if random.random() > 0.3:
            # State or county court
            if "District" in court_type or "Circuit" in court_type:
                district_number = random.choice(["First", "Second", "Third", "Fourth", "Fifth"])
                return f"{state} {district_number} {court_type}"
            else:
                county = self.generator.city()
                return f"{county} County {court_type}, {state}"
        else:
            # Federal court
            district = random.choice(["Northern", "Southern", "Eastern", "Western", "Central"])
            return f"U.S. {court_type} for the {district} District of {state}"

    def judge_name(self) -> str:
        """Generate a judge name with title."""
        name = self.generator.name()
        title = random.choice(["Hon.", "Judge", "Justice"])
        return f"{title} {name}"

    def attorney_name(self) -> str:
        """Generate an attorney name with credentials."""
        name = self.generator.name()
        suffix = random.choice(["Esq.", "J.D.", "LL.M.", "Esq., J.D."])
        return f"{name}, {suffix}"

    def law_firm_name(self) -> str:
        """Generate a law firm name."""
        # Common patterns: Smith & Associates, Johnson Law Group, etc.
        patterns = [
            lambda: f"{self.generator.last_name()} & Associates",
            lambda: f"{self.generator.last_name()} Law Group",
            lambda: f"{self.generator.last_name()}, {self.generator.last_name()} & {self.generator.last_name()}",
            lambda: f"{self.generator.last_name()} Legal Services",
            lambda: f"The {self.generator.last_name()} Firm",
            lambda: f"{self.generator.last_name()} {self.generator.last_name()} LLP"
        ]
        return random.choice(patterns)()

    def filing_number(self) -> str:
        """Generate a document filing number."""
        year = random.randint(2015, 2024)
        seq = random.randint(100000, 999999)
        return f"FIL{year}{seq}"

    def matter_number(self) -> str:
        """Generate a legal matter/file number."""
        year = datetime.now().year
        matter = random.randint(1000, 9999)
        client = random.randint(100, 999)
        return f"{year}-{matter}-{client}"

    def statute_citation(self) -> str:
        """Generate a legal statute citation."""
        # Format: Title § Section (e.g., 18 U.S.C. § 1001)
        title = random.randint(1, 50)
        section = random.randint(100, 9999)

        citation_types = [
            f"{title} U.S.C. § {section}",
            f"R.C. § {title}.{section}",
            f"Penal Code § {section}",
            f"Civil Code § {section}"
        ]
        return random.choice(citation_types)

    def case_citation(self) -> str:
        """Generate a legal case citation."""
        # Format: Party v. Party, Volume Reporter Page (Court Year)
        plaintiff = self.generator.last_name()
        defendant = self.generator.last_name()
        volume = random.randint(100, 999)
        page = random.randint(100, 999)
        year = random.randint(1990, 2023)

        reporters = ["F.3d", "F.2d", "U.S.", "S.Ct.", "F.Supp.2d", "P.3d", "N.E.2d"]
        reporter = random.choice(reporters)

        return f"{plaintiff} v. {defendant}, {volume} {reporter} {page} ({year})"

    def legal_document_id(self) -> str:
        """Generate a legal document identifier."""
        prefix = random.choice(['DOC', 'LEG', 'FIL'])
        number = ''.join(random.choices(string.digits, k=10))
        return f"{prefix}{number}"

    def subpoena_number(self) -> str:
        """Generate a subpoena number."""
        return f"SUB{random.randint(100000, 999999)}"

    def deposition_number(self) -> str:
        """Generate a deposition number."""
        return f"DEP{random.randint(100000, 999999)}"

    def exhibit_number(self) -> str:
        """Generate an exhibit number."""
        # Can be numeric or alphabetic
        if random.random() > 0.5:
            return f"Exhibit {random.choice(string.ascii_uppercase)}"
        else:
            return f"Exhibit {random.randint(1, 99)}"

    def settlement_amount(self) -> str:
        """Generate a settlement amount."""
        amount = random.randint(10000, 10000000)
        amount = round(amount, -3)  # Round to nearest thousand
        return f"${amount:,}"

    def damages_amount(self) -> str:
        """Generate a damages amount."""
        return self.settlement_amount()

    def retainer_amount(self) -> str:
        """Generate a legal retainer amount."""
        amount = random.choice([2500, 5000, 7500, 10000, 15000, 20000, 25000])
        return f"${amount:,}"

    def hourly_rate(self) -> str:
        """Generate an attorney hourly rate."""
        rate = random.randint(150, 800)
        rate = round(rate, -1)  # Round to nearest 10
        return f"${rate}/hour"

    def plea_bargain(self) -> str:
        """Generate a plea bargain description."""
        pleas = [
            "Guilty to lesser charge",
            "No contest",
            "Alford plea",
            "Guilty with sentencing recommendation",
            "Deferred adjudication"
        ]
        return random.choice(pleas)

    def verdict(self) -> str:
        """Generate a verdict."""
        verdicts = [
            "Guilty", "Not Guilty", "Liable", "Not Liable",
            "Guilty on Count 1, Not Guilty on Count 2",
            "Liable with damages", "Dismissed with prejudice",
            "Dismissed without prejudice"
        ]
        return random.choice(verdicts)

    def practice_area(self) -> str:
        """Generate a legal practice area."""
        return random.choice(self.practice_areas)

    def case_type(self) -> str:
        """Generate a case type."""
        return random.choice(self.case_types)

    def legal_document_type(self) -> str:
        """Generate a legal document type."""
        return random.choice(self.legal_documents)

    def patent_number(self) -> str:
        """Generate a patent number."""
        # US Patent format: US X,XXX,XXX
        number = random.randint(6000000, 11999999)
        formatted = f"{number:,}"
        return f"US {formatted}"

    def trademark_number(self) -> str:
        """Generate a trademark registration number."""
        # Format: Serial number (8 digits)
        return f"{random.randint(10000000, 99999999)}"

    def copyright_number(self) -> str:
        """Generate a copyright registration number."""
        # Format: TXu 2-xxx-xxx
        num1 = random.randint(100, 999)
        num2 = random.randint(100, 999)
        return f"TXu 2-{num1}-{num2}"

    def parole_number(self) -> str:
        """Generate a parole number."""
        return f"PR{random.randint(100000, 999999)}"

    def probation_number(self) -> str:
        """Generate a probation case number."""
        return f"PB{random.randint(100000, 999999)}"

    def inmate_number(self) -> str:
        """Generate an inmate/prisoner number."""
        return f"#{random.randint(100000, 999999)}"
