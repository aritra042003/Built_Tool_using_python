from mypackage import main

def test_dummy():
    assert 2 + 2 == 4

def test_import():
    assert callable(main.main)
