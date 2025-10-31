"""
Financial PII Provider for Faker
Generates realistic financial PII data including account numbers, routing numbers,
tax IDs, credit scores, and other financial identifiers.
"""

import random
import string
from datetime import datetime, timedelta
from faker.providers import BaseProvider


class FinancialProvider(BaseProvider):
    """
    Provider for financial PII data.
    Supports generation of banking, investment, and tax-related identifiers.
    """

    # Bank names
    bank_names = [
        "Chase Bank", "Bank of America", "Wells Fargo", "Citibank", "US Bank",
        "PNC Bank", "Capital One", "TD Bank", "Fifth Third Bank", "Regions Bank",
        "KeyBank", "Citizens Bank", "Huntington Bank", "BMO Harris", "HSBC"
    ]

    # Investment companies
    investment_firms = [
        "Vanguard", "Fidelity", "Charles Schwab", "TD Ameritrade", "E*TRADE",
        "Merrill Lynch", "Morgan Stanley", "Goldman Sachs", "JP Morgan", "UBS"
    ]

    # Account types
    account_types = [
        "Checking", "Savings", "Money Market", "CD", "IRA", "401k",
        "Brokerage", "Trust", "Business Checking", "Business Savings"
    ]

    # Credit card issuers
    card_issuers = [
        "Visa", "Mastercard", "American Express", "Discover", "Capital One",
        "Chase", "Citi", "Bank of America", "Wells Fargo", "US Bank"
    ]

    def bank_account_number(self, length: int = None) -> str:
        """Generate a bank account number (8-17 digits)."""
        if length is None:
            length = random.randint(8, 12)
        return ''.join(random.choices(string.digits, k=length))

    def routing_number(self) -> str:
        """Generate a 9-digit ABA routing number."""
        # First two digits: 00-12 (Federal Reserve), 21-32 (Thrift), 61-72 (Electronic)
        first_two = random.choice(['01', '02', '03', '04', '05', '06', '07', '08', '09',
                                   '10', '11', '12', '21', '22', '23', '24', '25', '26',
                                   '61', '62', '63', '64', '65'])
        rest = ''.join(random.choices(string.digits, k=7))
        return first_two + rest

    def swift_code(self) -> str:
        """Generate a SWIFT/BIC code (8 or 11 characters)."""
        # Format: AAAA BB CC [DDD]
        bank_code = ''.join(random.choices(string.ascii_uppercase, k=4))
        country_code = random.choice(['US', 'GB', 'CA', 'DE', 'FR', 'JP', 'AU'])
        location_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=2))

        if random.random() > 0.5:
            branch_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=3))
            return f"{bank_code}{country_code}{location_code}{branch_code}"
        return f"{bank_code}{country_code}{location_code}"

    def ach_number(self) -> str:
        """Generate an ACH (Automated Clearing House) transaction number."""
        return ''.join(random.choices(string.digits, k=15))

    def wire_transfer_number(self) -> str:
        """Generate a wire transfer reference number."""
        prefix = random.choice(['WT', 'WR', 'FT'])
        number = ''.join(random.choices(string.digits, k=12))
        return f"{prefix}{number}"

    def check_number(self) -> str:
        """Generate a check number (3-4 digits)."""
        return str(random.randint(1001, 9999))

    def ein_number(self) -> str:
        """Generate an Employer Identification Number (EIN) - XX-XXXXXXX."""
        part1 = ''.join(random.choices(string.digits, k=2))
        part2 = ''.join(random.choices(string.digits, k=7))
        return f"{part1}-{part2}"

    def tin_number(self) -> str:
        """Generate a Tax Identification Number."""
        # Can be SSN or EIN format
        if random.random() > 0.5:
            return self.ein_number()
        else:
            # SSN format
            area = ''.join(random.choices(string.digits, k=3))
            group = ''.join(random.choices(string.digits, k=2))
            serial = ''.join(random.choices(string.digits, k=4))
            return f"{area}-{group}-{serial}"

    def investment_account_number(self) -> str:
        """Generate an investment/brokerage account number."""
        prefix = random.choice(['INV', 'BRK', 'RET', 'IRA'])
        number = ''.join(random.choices(string.digits, k=9))
        return f"{prefix}{number}"

    def portfolio_id(self) -> str:
        """Generate a portfolio ID."""
        return f"PF{random.randint(100000, 999999)}"

    def transaction_id(self) -> str:
        """Generate a financial transaction ID."""
        prefix = random.choice(['TXN', 'TX', 'T'])
        timestamp = datetime.now().strftime('%Y%m%d')
        number = ''.join(random.choices(string.digits + string.ascii_uppercase, k=8))
        return f"{prefix}{timestamp}{number}"

    def credit_score(self, bureau: str = None) -> int:
        """Generate a credit score (300-850)."""
        # Most scores are between 600-750
        return random.randint(580, 820)

    def loan_number(self) -> str:
        """Generate a loan account number."""
        prefix = random.choice(['LN', 'ML', 'AL', 'PL'])
        number = ''.join(random.choices(string.digits, k=10))
        return f"{prefix}{number}"

    def mortgage_number(self) -> str:
        """Generate a mortgage loan number."""
        return f"MTG{random.randint(1000000000, 9999999999)}"

    def safe_deposit_box_number(self) -> str:
        """Generate a safe deposit box number."""
        return f"SDB{random.randint(100, 9999)}"

    def bank_name(self) -> str:
        """Generate a bank name."""
        return random.choice(self.bank_names)

    def investment_firm_name(self) -> str:
        """Generate an investment firm name."""
        return random.choice(self.investment_firms)

    def account_type(self) -> str:
        """Generate an account type."""
        return random.choice(self.account_types)

    def card_issuer(self) -> str:
        """Generate a card issuer name."""
        return random.choice(self.card_issuers)

    def cvv(self) -> str:
        """Generate a CVV/CVC code (3-4 digits)."""
        length = random.choice([3, 4])
        return ''.join(random.choices(string.digits, k=length))

    def pin(self) -> str:
        """Generate a PIN number (4-6 digits)."""
        length = random.choice([4, 6])
        return ''.join(random.choices(string.digits, k=length))

    def monetary_amount(self, min_val: float = 0, max_val: float = 1000000) -> str:
        """Generate a monetary amount."""
        amount = round(random.uniform(min_val, max_val), 2)
        return f"${amount:,.2f}"

    def salary(self) -> str:
        """Generate a salary amount."""
        amount = random.randint(30000, 250000)
        amount = round(amount, -3)  # Round to nearest thousand
        return f"${amount:,}"

    def tax_amount(self) -> str:
        """Generate a tax amount."""
        return self.monetary_amount(0, 100000)

    def stock_symbol(self) -> str:
        """Generate a stock ticker symbol."""
        symbols = [
            "AAPL", "MSFT", "GOOGL", "AMZN", "FB", "TSLA", "BRK.A", "JNJ", "V", "PG",
            "JPM", "MA", "NVDA", "HD", "DIS", "PYPL", "NFLX", "ADBE", "CMCSA", "VZ"
        ]
        return random.choice(symbols)

    def cusip(self) -> str:
        """Generate a CUSIP (Committee on Uniform Securities Identification Procedures) number."""
        # 9 characters: 6 alphanumeric + 2 alphanumeric + 1 check digit
        chars = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
        check = str(random.randint(0, 9))
        return chars + check

    def isin(self) -> str:
        """Generate an ISIN (International Securities Identification Number)."""
        # Format: 2-letter country code + 9-character CUSIP + check digit
        country = random.choice(['US', 'GB', 'CA', 'DE', 'FR', 'JP'])
        cusip = ''.join(random.choices(string.ascii_uppercase + string.digits, k=9))
        check = str(random.randint(0, 9))
        return f"{country}{cusip}{check}"

    def bitcoin_address(self) -> str:
        """Generate a Bitcoin wallet address."""
        # Simplified version (real addresses use base58check encoding)
        prefix = random.choice(['1', '3', 'bc1'])
        if prefix == 'bc1':
            length = random.randint(39, 59)
            chars = ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
            return prefix + chars
        else:
            length = random.randint(26, 34)
            chars = ''.join(random.choices(string.ascii_uppercase + string.ascii_lowercase + string.digits, k=length))
            return prefix + chars

    def ethereum_address(self) -> str:
        """Generate an Ethereum wallet address."""
        # Format: 0x + 40 hexadecimal characters
        hex_chars = ''.join(random.choices('0123456789abcdef', k=40))
        return f"0x{hex_chars}"

    def plaid_access_token(self) -> str:
        """Generate a Plaid access token (for financial API access)."""
        prefix = "access-"
        environment = random.choice(['sandbox', 'development', 'production'])
        token = ''.join(random.choices(string.ascii_lowercase + string.digits, k=32))
        return f"{prefix}{environment}-{token}"

    def financial_institution_id(self) -> str:
        """Generate a financial institution ID."""
        return f"FI{random.randint(10000, 99999)}"

    def merchant_id(self) -> str:
        """Generate a merchant ID."""
        return ''.join(random.choices(string.digits, k=15))

    def payment_reference_number(self) -> str:
        """Generate a payment reference number."""
        date = datetime.now().strftime('%Y%m%d')
        ref = ''.join(random.choices(string.digits + string.ascii_uppercase, k=10))
        return f"PAY{date}{ref}"
