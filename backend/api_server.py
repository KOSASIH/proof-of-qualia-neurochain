# Advanced Backend API for Proof-of-Qualia: Handles BCI data, proof generation, AI inference, and blockchain integration.

from fastapi import FastAPI, File, UploadFile, HTTPException, Depends, WebSocket, WebSocketDisconnect
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
import hashlib
import json
import numpy as np
import tensorflow as tf
from web3 import Web3
import jwt
import datetime
import asyncio
from simulations.qualia_simulator import simulate_bci_data, generate_qualia_proof
from ai_training.empathy_trainer import generate_training_data  # For AI inference

# Config
SECRET_KEY = "super_secret_qualia_key"  # In production, use env vars
ALGORITHM = "HS256"
CONTRACT_ADDRESS = "0xYourDeployedContractAddress"  # Update after deployment
WEB3_PROVIDER = "http://127.0.0.1:8545"  # Local Hardhat
web3 = Web3(Web3.HTTPProvider(WEB3_PROVIDER))
# Load AI model (assume trained)
try:
    empathy_model = tf.keras.models.load_model('ai_training/empathy_model.h5')
except:
    empathy_model = None  # Fallback if not trained

app = FastAPI(title="Proof-of-Qualia API", version="1.0.0")
security = HTTPBearer()

# Pydantic models
class QualiaRequest(BaseModel):
    user_id: str
    neural_data: list  # List of floats from BCI

class AuthRequest(BaseModel):
    username: str
    password: str  # Simple demo; use hashed in prod

# JWT helpers
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.datetime.utcnow() + datetime.timedelta(hours=1)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        return payload["sub"]
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

# Auth endpoint
@app.post("/auth/login")
async def login(auth: AuthRequest):
    # Demo: Hardcoded user; in prod, check DB
    if auth.username == "qualia_user" and auth.password == "secure_pass":
        token = create_access_token({"sub": auth.username})
        return {"access_token": token, "token_type": "bearer"}
    raise HTTPException(status_code=401, detail="Invalid credentials")

# Generate qualia proof
@app.post("/qualia/generate-proof")
async def generate_proof(request: QualiaRequest, user: str = Depends(verify_token)):
    if request.user_id != user:
        raise HTTPException(status_code=403, detail="User mismatch")
    proof = generate_qualia_proof(request.user_id, request.neural_data)
    return {"proof": proof, "user": user}

# Upload BCI file (e.g., EEG data)
@app.post("/qualia/upload-bci")
async def upload_bci(file: UploadFile = File(...), user: str = Depends(verify_token)):
    if not file.filename.endswith(('.json', '.txt')):
        raise HTTPException(status_code=400, detail="Invalid file type")
    content = await file.read()
    try:
        data = json.loads(content)  # Assume JSON array of floats
        proof = generate_qualia_proof(user, data)
        return {"proof": proof, "data_length": len(data)}
    except:
        raise HTTPException(status_code=400, detail="Invalid data format")

# AI empathy inference
@app.post("/ai/empathy-score")
async def empathy_score(request: QualiaRequest, user: str = Depends(verify_token)):
    if not empathy_model:
        return {"score": 0.5, "note": "Model not loaded"}
    # Prepare data for model
    X = np.array(request.neural_data).flatten().reshape(1, -1)
    if X.shape[1] != 240:  # Match training shape (adjust as needed)
        X = np.pad(X, (0, 240 - X.shape[1]), 'constant')[:, :240]
    prediction = empathy_model.predict(X)[0][0]
    return {"empathy_score": float(prediction), "emotion": "joy" if prediction > 0.5 else "sadness"}

# Blockchain mint via oracle
@app.post("/blockchain/mint-qualia")
async def mint_qualia(proof: str, user: str = Depends(verify_token)):
    if not web3.is_connected():
        raise HTTPException(status_code=500, detail="Blockchain not connected")
    # Load contract ABI (simplified)
    abi = [...]  # Copy from NeuroMint.sol ABI
    contract = web3.eth.contract(address=CONTRACT_ADDRESS, abi=abi)
    # In prod, use a signer account
    tx = contract.functions.mintQualia(proof).build_transaction({
        'from': web3.eth.accounts[0],  # Demo; use user wallet
        'nonce': web3.eth.get_transaction_count(web3.eth.accounts[0])
    })
    # Sign and send (omitted for demo; add private key handling)
    return {"tx_hash": "0x..." + proof[:10], "status": "pending"}  # Mock

# WebSocket for real-time BCI streaming
@app.websocket("/ws/bci-stream")
async def bci_websocket(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            # Process incoming BCI data (e.g., JSON)
            parsed = json.loads(data)
            proof = generate_qualia_proof("websocket_user", parsed["data"])
            await websocket.send_text(json.dumps({"proof": proof, "timestamp": datetime.datetime.utcnow().isoformat()}))
            await asyncio.sleep(1)  # Simulate processing delay
    except WebSocketDisconnect:
        print("WebSocket disconnected")

# Health check
@app.get("/health")
async def health():
    return {"status": "alive", "blockchain_connected": web3.is_connected()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001, reload=True)
