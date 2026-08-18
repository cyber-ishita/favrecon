import json
import os


def load_fingerprints() -> dict:
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "fingerprints.json")
    with open(data_path) as f:
        return json.load(f)


def identify_technology(mmh3_hash: int, fingerprints: dict) -> list[str]:
    matches = []
    hash_str = str(mmh3_hash)
    for tech, hashes in fingerprints.items():
        if hash_str in [str(h) for h in hashes]:
            matches.append(tech)
    return matches
