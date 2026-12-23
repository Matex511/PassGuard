from passguard import entropy_bits, find_patterns

def test_empty():
    assert entropy_bits("") == 0

def test_weak_common_word():
    assert "Contains a common word" in find_patterns("PASSWORD")

def test_weak_sequence():
    assert "Contains a keyboard or number sequence" in find_patterns("qwerty")

def test_weak_repeat():
    assert "Has repeated characters" in find_patterns("aaa")

def test_weak_year():
    assert "Contains a year" in find_patterns("john2004")

def test_required_example():
    result = find_patterns("Password2024!")
    assert "Contains a common word" in result
    assert "Contains a year" in result

def test_medium():
    assert 40 < entropy_bits("Tk9mPq2x") < 60
    assert find_patterns("Tk9mPq2x") == []

def test_strong():
    assert entropy_bits("vT7#qLz9!mWp4&Rk") > 80
    assert find_patterns("vT7#qLz9!mWp4&Rk") == []
