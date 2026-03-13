import random

def generate_applicant():
    applicant = {
        "credit_score": random.randint(500, 800),
        "income": random.randint(20000, 100000),
        "loan_amount": random.randint(5000, 50000),
        "employment_years": random.randint(0, 10),
        "existing_debt": random.randint(0, 20000)
    }
    
    return applicant

def loan_decision(applicant):
    
    if applicant["credit_score"] > 650 and applicant["existing_debt"] < 10000:
        decision = "Approved"
    else:
        decision = "Rejected"

    return decision