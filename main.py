from ai_model import generate_applicant, loan_decision
from execution_record import create_execution_record
from hashing import generate_hash
from storage import save_record
from merkle_tree import merkle_root
from verification import verify_record
import json

print("\n===== AI Proof of Execution Prototype =====\n")

# STEP 1 — Generate Applicant
print("\nGenerating multiple AI executions...\n")

for i in range(3):

    applicant = generate_applicant()

    print(f"\nApplicant {i+1}:")
    print(applicant)

    decision = loan_decision(applicant)

    print("AI Decision:", decision)

    record = create_execution_record(applicant, decision)

    record_hash = generate_hash(record)

    print("Execution Hash:", record_hash)

    save_record(record, record_hash)
print("STEP 1: Applicant Input")
print(applicant)

# STEP 2 — AI Decision
decision = loan_decision(applicant)
print("\nSTEP 2: AI Decision")
print(decision)

# STEP 3 — Execution Record
record = create_execution_record(applicant, decision)
print("\nSTEP 3: Execution Record")
print(record)

# STEP 4 — Hash Record
record_hash = generate_hash(record)
print("\nSTEP 4: Execution Hash")
print(record_hash)

# STEP 5 — Store Record
save_record(record, record_hash)
print("\nSTEP 5: Record stored in database")

# STEP 6 — Load hashes
with open("records.json", "r") as file:
    data = json.load(file)

hashes = [entry["hash"] for entry in data]

# STEP 7 — Merkle Root
root = merkle_root(hashes)
print("\nSTEP 6: Merkle Root Generated")
print(root)

# STEP 8 — Verification
print("\nSTEP 7: Verification")

latest_record = data[-1]["execution_record"]
stored_hash = data[-1]["hash"]

is_valid = verify_record(latest_record, stored_hash)

if is_valid:
    print("✔ Record verification successful")
else:
    print("❌ Tampering detected")

print("\n===== Execution Completed =====\n")