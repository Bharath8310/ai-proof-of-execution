import uuid
from datetime import datetime


def create_execution_record(applicant, decision):

    record = {
        "decision_id": str(uuid.uuid4()),
        "input": applicant,
        "model_version": "LoanModel_v1",
        "decision": decision,
        "timestamp": datetime.utcnow().isoformat()
    }

    return record