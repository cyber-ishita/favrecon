import json
import os

from favrecon.fingerprints import load_fingerprints, identify_technology


def test_load_fingerprints():
    fp = load_fingerprints()
    assert isinstance(fp, dict)
    assert len(fp) > 50


def test_identify_known_technology():
    fp = load_fingerprints()
    result = identify_technology(81586312, fp)
    assert "Jenkins" in result


def test_identify_unknown_hash():
    fp = load_fingerprints()
    result = identify_technology(999999999, fp)
    assert result == []


def test_fingerprints_file_valid_json():
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "fingerprints.json")
    with open(data_path) as f:
        data = json.load(f)
    assert isinstance(data, dict)
    for tech, hashes in data.items():
        assert isinstance(tech, str)
        assert isinstance(hashes, list)
