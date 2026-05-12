import greeting

def test_greet_with_empty_name():
    assert greeting.greet("") == "Hello!"

def test_greet_with_name():
    assert greeting.greet("Yegor") == "Hello, Yegor!"

def test_greet_with_anomalous_name():
    assert greeting.greet("Anomalous") == "Hello, Anomalous!"
