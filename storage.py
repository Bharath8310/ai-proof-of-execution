import json


def save_record(record, record_hash):

    try:
        with open("records.json", "r") as file:
            data = json.load(file)
    except:
        data = []

    new_entry = {
        "decision_id": record["decision_id"],
        "execution_record": record,
        "hash": record_hash
    }

    data.append(new_entry)

    with open("records.json", "w") as file:
        json.dump(data, file, indent=4)