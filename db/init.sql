-- Initial schema for Proof-of-Qualia database

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    user_id VARCHAR(255) UNIQUE NOT NULL,
    wallet_address VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE qualia_proofs (
    id SERIAL PRIMARY KEY,
    user_id VARCHAR(255) REFERENCES users(user_id),
    proof_hash VARCHAR(255) NOT NULL,
    neural_data JSONB,  -- Store BCI data as JSON
    minted BOOLEAN DEFAULT FALSE,
    tx_hash VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE ai_training_logs (
    id SERIAL PRIMARY KEY,
    model_version VARCHAR(50),
    accuracy FLOAT,
    training_data JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for performance
CREATE INDEX idx_qualia_user ON qualia_proofs(user_id);
CREATE INDEX idx_qualia_proof ON qualia_proofs(proof_hash);
