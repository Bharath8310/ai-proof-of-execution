from hashing import generate_hash


def verify_record(record, stored_hash):

    recalculated_hash = generate_hash(record)

    if recalculated_hash == stored_hash:
        return True
    else:
        return False