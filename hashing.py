import hashlib
import json


def generate_hash(record):

    # Convert record to string
    record_string = json.dumps(record, sort_keys=True)

    # Generate SHA256 hash
    hash_value = hashlib.sha256(record_string.encode()).hexdigest()

    return hash_value