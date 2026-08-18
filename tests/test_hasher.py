from favrecon.hasher import calculate_mmh3, calculate_md5, calculate_hashes


def test_calculate_mmh3():
    data = b"\x00\x00\x01\x00\x01\x00"
    result = calculate_mmh3(data)
    assert isinstance(result, int)


def test_calculate_md5():
    data = b"\x00\x00\x01\x00\x01\x00"
    result = calculate_md5(data)
    assert isinstance(result, str)
    assert len(result) == 32


def test_calculate_hashes():
    data = b"test favicon data"
    result = calculate_hashes(data)
    assert "mmh3" in result
    assert "md5" in result
    assert isinstance(result["mmh3"], int)
    assert isinstance(result["md5"], str)


def test_consistent_hashing():
    data = b"consistent test data"
    h1 = calculate_hashes(data)
    h2 = calculate_hashes(data)
    assert h1["mmh3"] == h2["mmh3"]
    assert h1["md5"] == h2["md5"]
