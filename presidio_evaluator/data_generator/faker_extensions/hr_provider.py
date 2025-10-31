"""
HR (Human Resources) PII Provider for Faker
Generates realistic HR-related PII data including employee IDs, departments, salaries,
benefits, performance reviews, and other employment identifiers.
"""

import random
import string
from datetime import datetime, timedelta
from faker.providers import BaseProvider


class HRProvider(BaseProvider):
    """
    Provider for HR-related PII data.
    Supports generation of employee, payroll, and benefits identifiers.
    """

    # Departments
    departments = [
        "Engineering", "Sales", "Marketing", "Finance", "Human Resources",
        "Operations", "Customer Service", "IT", "Legal", "Product Management",
        "Research & Development", "Quality Assurance", "Supply Chain", "Administration",
        "Business Development", "Analytics", "Security", "Compliance"
    ]

    # Job titles
    job_titles = [
        "Software Engineer", "Senior Software Engineer", "Engineering Manager",
        "Sales Representative", "Account Executive", "Sales Director",
        "Marketing Manager", "Marketing Coordinator", "Brand Manager",
        "Financial Analyst", "Accountant", "CFO", "Controller",
        "HR Manager", "Recruiter", "HR Business Partner",
        "Operations Manager", "Project Manager", "Program Manager",
        "Customer Success Manager", "Support Specialist", "Account Manager",
        "Product Manager", "Senior Product Manager", "VP of Product",
        "Data Scientist", "Data Analyst", "Business Analyst",
        "DevOps Engineer", "Systems Administrator", "Network Engineer",
        "QA Engineer", "Test Automation Engineer", "QA Manager",
        "CEO", "CTO", "COO", "VP of Engineering", "Director"
    ]

    # Employment types
    employment_types = [
        "Full-Time", "Part-Time", "Contract", "Temporary", "Intern",
        "Seasonal", "Per Diem", "Consultant"
    ]

    # Employment status
    employment_statuses = [
        "Active", "On Leave", "Terminated", "Retired", "Resigned",
        "Suspended", "Probation"
    ]

    # Performance ratings
    performance_ratings = [
        "Exceeds Expectations", "Meets Expectations", "Needs Improvement",
        "Outstanding", "Satisfactory", "Unsatisfactory",
        "5 - Exceptional", "4 - Exceeds", "3 - Meets", "2 - Partial", "1 - Does Not Meet"
    ]

    # Benefits
    benefit_types = [
        "Health Insurance", "Dental Insurance", "Vision Insurance",
        "401(k)", "Life Insurance", "Disability Insurance",
        "HSA", "FSA", "Commuter Benefits", "Stock Options",
        "Employee Stock Purchase Plan", "Tuition Reimbursement",
        "Gym Membership", "Wellness Program", "PTO"
    ]

    # Professional certifications
    certifications = [
        "PMP", "CISSP", "CPA", "PHR", "SPHR", "SHRM-CP", "SHRM-SCP",
        "AWS Certified", "Google Cloud Certified", "Scrum Master",
        "Six Sigma", "CFA", "Series 7", "CompTIA A+", "CCNA"
    ]

    # Education levels
    education_levels = [
        "High School Diploma", "Associate Degree", "Bachelor's Degree",
        "Master's Degree", "MBA", "PhD", "J.D.", "M.D."
    ]

    def employee_id(self) -> str:
        """Generate an employee ID."""
        prefix = random.choice(['EMP', 'E', 'ID'])
        number = ''.join(random.choices(string.digits, k=random.randint(5, 7)))
        return f"{prefix}{number}"

    def badge_number(self) -> str:
        """Generate a security badge number."""
        return f"BDG{random.randint(10000, 99999)}"

    def payroll_id(self) -> str:
        """Generate a payroll ID."""
        return f"PAY{random.randint(100000, 999999)}"

    def timesheet_id(self) -> str:
        """Generate a timesheet ID."""
        date = datetime.now().strftime('%Y%m')
        emp = random.randint(1000, 9999)
        return f"TS{date}{emp}"

    def performance_review_id(self) -> str:
        """Generate a performance review ID."""
        year = datetime.now().year
        quarter = random.choice(['Q1', 'Q2', 'Q3', 'Q4'])
        emp = random.randint(1000, 9999)
        return f"PR{year}{quarter}{emp}"

    def department_name(self) -> str:
        """Generate a department name."""
        return random.choice(self.departments)

    def job_title(self) -> str:
        """Generate a job title."""
        return random.choice(self.job_titles)

    def employment_type(self) -> str:
        """Generate an employment type."""
        return random.choice(self.employment_types)

    def employment_status(self) -> str:
        """Generate an employment status."""
        return random.choice(self.employment_statuses)

    def hire_date(self) -> str:
        """Generate a hire date."""
        days_ago = random.randint(0, 3650)  # Up to 10 years ago
        hire_date = datetime.now() - timedelta(days=days_ago)
        return hire_date.strftime('%Y-%m-%d')

    def termination_date(self) -> str:
        """Generate a termination date."""
        days_ago = random.randint(0, 365)  # Within last year
        term_date = datetime.now() - timedelta(days=days_ago)
        return term_date.strftime('%Y-%m-%d')

    def base_salary(self) -> str:
        """Generate a base salary."""
        salary = random.randint(40000, 250000)
        salary = round(salary, -3)  # Round to nearest thousand
        return f"${salary:,}"

    def hourly_wage(self) -> str:
        """Generate an hourly wage."""
        wage = round(random.uniform(15.0, 85.0), 2)
        return f"${wage}/hour"

    def bonus_amount(self) -> str:
        """Generate a bonus amount."""
        bonus = random.randint(1000, 50000)
        bonus = round(bonus, -2)  # Round to nearest hundred
        return f"${bonus:,}"

    def commission_amount(self) -> str:
        """Generate a commission amount."""
        return self.bonus_amount()

    def stock_options(self) -> str:
        """Generate stock options grant."""
        shares = random.randint(100, 50000)
        shares = round(shares, -2)
        return f"{shares:,} shares"

    def pto_balance(self) -> str:
        """Generate PTO (Paid Time Off) balance."""
        days = round(random.uniform(0, 30), 1)
        return f"{days} days"

    def sick_leave_balance(self) -> str:
        """Generate sick leave balance."""
        days = round(random.uniform(0, 15), 1)
        return f"{days} days"

    def performance_rating(self) -> str:
        """Generate a performance rating."""
        return random.choice(self.performance_ratings)

    def manager_name(self) -> str:
        """Generate a manager name."""
        return self.generator.name()

    def emergency_contact_name(self) -> str:
        """Generate an emergency contact name."""
        return self.generator.name()

    def emergency_contact_phone(self) -> str:
        """Generate an emergency contact phone."""
        return self.generator.phone_number()

    def emergency_contact_relationship(self) -> str:
        """Generate emergency contact relationship."""
        relationships = [
            "Spouse", "Parent", "Sibling", "Child", "Partner",
            "Friend", "Relative", "Other"
        ]
        return random.choice(relationships)

    def benefit_plan_id(self) -> str:
        """Generate a benefits plan ID."""
        prefix = random.choice(['BEN', 'PLN', 'BP'])
        number = ''.join(random.choices(string.digits, k=8))
        return f"{prefix}{number}"

    def benefit_type(self) -> str:
        """Generate a benefit type."""
        return random.choice(self.benefit_types)

    def insurance_policy_number(self) -> str:
        """Generate an insurance policy number."""
        prefix = ''.join(random.choices(string.ascii_uppercase, k=2))
        number = ''.join(random.choices(string.digits, k=10))
        return f"{prefix}{number}"

    def w2_form_id(self) -> str:
        """Generate a W-2 form ID."""
        year = datetime.now().year - 1
        emp = random.randint(100000, 999999)
        return f"W2-{year}-{emp}"

    def i9_form_id(self) -> str:
        """Generate an I-9 employment verification form ID."""
        emp = random.randint(100000, 999999)
        return f"I9-{emp}"

    def direct_deposit_account(self) -> str:
        """Generate a direct deposit account number."""
        return ''.join(random.choices(string.digits, k=random.randint(8, 12)))

    def work_permit_number(self) -> str:
        """Generate a work permit/visa number."""
        prefix = random.choice(['H1B', 'L1', 'OPT', 'TN', 'E3'])
        number = ''.join(random.choices(string.digits + string.ascii_uppercase, k=10))
        return f"{prefix}{number}"

    def certification(self) -> str:
        """Generate a professional certification."""
        return random.choice(self.certifications)

    def certification_number(self) -> str:
        """Generate a certification number."""
        return ''.join(random.choices(string.digits + string.ascii_uppercase, k=12))

    def education_level(self) -> str:
        """Generate an education level."""
        return random.choice(self.education_levels)

    def university_name(self) -> str:
        """Generate a university name."""
        city = self.generator.city()
        types = ["University", "College", "Institute of Technology", "State University"]
        return f"{city} {random.choice(types)}"

    def degree(self) -> str:
        """Generate a degree."""
        degrees = [
            "B.S. in Computer Science", "B.A. in Business",
            "M.S. in Engineering", "MBA", "Ph.D. in Physics",
            "B.S. in Mathematics", "M.A. in Psychology",
            "J.D.", "M.D.", "B.A. in Economics"
        ]
        return random.choice(degrees)

    def background_check_id(self) -> str:
        """Generate a background check ID."""
        return f"BGC{random.randint(100000, 999999)}"

    def drug_test_id(self) -> str:
        """Generate a drug test ID."""
        return f"DT{random.randint(100000, 999999)}"

    def training_course_id(self) -> str:
        """Generate a training course ID."""
        return f"TRN{random.randint(1000, 9999)}"

    def training_completion_date(self) -> str:
        """Generate a training completion date."""
        days_ago = random.randint(0, 730)  # Up to 2 years ago
        completion_date = datetime.now() - timedelta(days=days_ago)
        return completion_date.strftime('%Y-%m-%d')

    def expense_report_id(self) -> str:
        """Generate an expense report ID."""
        date = datetime.now().strftime('%Y%m')
        seq = random.randint(1000, 9999)
        return f"EXP{date}{seq}"

    def reimbursement_amount(self) -> str:
        """Generate a reimbursement amount."""
        amount = round(random.uniform(10.0, 2000.0), 2)
        return f"${amount:,.2f}"

    def disciplinary_action_id(self) -> str:
        """Generate a disciplinary action ID."""
        return f"DA{random.randint(100000, 999999)}"

    def workers_comp_claim_number(self) -> str:
        """Generate a workers' compensation claim number."""
        year = datetime.now().year
        claim = random.randint(100000, 999999)
        return f"WC{year}{claim}"

    def unemployment_claim_number(self) -> str:
        """Generate an unemployment claim number."""
        return f"UC{random.randint(10000000, 99999999)}"

    def eeoc_case_number(self) -> str:
        """Generate an EEOC (Equal Employment Opportunity Commission) case number."""
        year = random.randint(2015, 2024)
        case = random.randint(10000, 99999)
        return f"{year}-{case}"

    def office_location(self) -> str:
        """Generate an office location."""
        city = self.generator.city()
        state = self.generator.state_abbr()
        return f"{city}, {state}"

    def desk_number(self) -> str:
        """Generate a desk/cubicle number."""
        floor = random.randint(1, 20)
        desk = random.randint(1, 99)
        return f"{floor}{desk:02d}"

    def parking_spot(self) -> str:
        """Generate a parking spot number."""
        level = random.choice(['A', 'B', 'C', 'P1', 'P2', 'P3'])
        spot = random.randint(1, 250)
        return f"{level}-{spot}"

    def access_card_number(self) -> str:
        """Generate a building access card number."""
        return ''.join(random.choices(string.digits, k=12))

    def laptop_serial_number(self) -> str:
        """Generate a laptop serial number."""
        prefix = ''.join(random.choices(string.ascii_uppercase, k=2))
        number = ''.join(random.choices(string.digits + string.ascii_uppercase, k=10))
        return f"{prefix}{number}"

    def equipment_id(self) -> str:
        """Generate an equipment ID."""
        prefix = random.choice(['EQ', 'AST', 'DEV'])
        number = ''.join(random.choices(string.digits, k=6))
        return f"{prefix}{number}"
