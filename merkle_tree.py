import hashlib

def merkle_root(hashes):

    if len(hashes) == 0:
        return None

    while len(hashes) > 1:

        # If odd number of hashes, duplicate the last one
        if len(hashes) % 2 == 1:
            hashes.append(hashes[-1])

        new_level = []

        for i in range(0, len(hashes), 2):

            combined = hashes[i] + hashes[i+1]

            new_hash = hashlib.sha256(combined.encode()).hexdigest()

            new_level.append(new_hash)

        hashes = new_level

    return hashes[0]