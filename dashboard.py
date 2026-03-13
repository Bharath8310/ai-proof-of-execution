import streamlit as st
import json
from hashing import generate_hash
from merkle_tree import merkle_root
from verification import verify_record

st.title("AI Proof-of-Execution Audit Dashboard")

# Load stored records
with open("records.json", "r") as file:
    data = json.load(file)

st.subheader("Stored AI Execution Records")

for entry in data:
    record = entry["execution_record"]
    stored_hash = entry["hash"]

    is_valid = verify_record(record, stored_hash)

    st.write("Decision ID:", record["decision_id"])
    st.write("Decision:", record["decision"])
    st.write("Stored Hash:", stored_hash)

    if is_valid:
        st.success("Record Verified")
    else:
        st.error("Tampering Detected")

    st.markdown("---")

# Show Merkle Root
hashes = [entry["hash"] for entry in data]
root = merkle_root(hashes)

st.subheader("Merkle Root")
st.code(root)

st.markdown("---")

# Manual verification section
st.subheader("Manual Record Verification")

record_input = st.text_area("Paste Execution Record JSON here")

if st.button("Verify Record"):

    try:
        user_record = json.loads(record_input)

        user_hash = generate_hash(user_record)

        # check if this hash exists in stored records
        stored_hashes = [entry["hash"] for entry in data]

        if user_hash in stored_hashes:
            st.success("✔ Record Verified")
        else:
            st.error("❌ Tampering Detected")

    except:
        st.error("Invalid JSON format")