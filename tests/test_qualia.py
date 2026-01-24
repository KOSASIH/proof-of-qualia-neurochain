import pytest
from simulations.qualia_simulator import generate_qualia_proof, simulate_bci_data

def test_generate_proof():
    proof = generate_qualia_proof("test_user", [1, 2, 3])
    assert isinstance(proof, str)
    assert len(proof) == 64  # SHA256 length

def test_bci_simulation():
    data = simulate_bci_data("test_user")
    assert len(data) == 60  # 60 seconds
    assert len(data[0]) == 4  # 4 channels
