# Simulates an oracle that checks qualia proofs (e.g., via BCI API)
def verify_qualia_proof(proof, expected_hash):
    return proof == expected_hash

# Example: Integrate with simulations
from qualia_simulator import generate_qualia_proof, simulate_bci_data

user_id = "user123"
data = simulate_bci_data(user_id)
proof = generate_qualia_proof(user_id, data)
expected = hashlib.sha256(f"{user_id}-{str(data)}".encode()).hexdigest()
is_valid = verify_qualia_proof(proof, expected)
print(f"Proof valid: {is_valid}")
