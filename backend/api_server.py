# Super Advanced Backend API for Proof-of-Qualia: Full FastAPI server with auth, qualia, AI, blockchain, WebSockets, DB, metrics, and more.

from fastapi import FastAPI, File, UploadFile, HTTPException, Depends, WebSocket, WebSocketDisconnect, BackgroundTasks, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, validator
from sqlalchemy.orm import Session
from prometheus_client import Counter, Gauge, generate_latest, CollectorRegistry
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
import jwt
import datetime
import json
import hashlib
import numpy as np
import tensorflow as tf
from web3 import Web3
import asyncio
import logging
import os
from dotenv import load_dotenv
from database import get_db, engine
from models import User, QualiaProof, AITrainingLog
from simulations.qualia_simulator import simulate_bci_data, generate_qualia_proof

# Load environment
load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY", "super_secret_qualia_key")
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://qualia_user:secure_qualia_pass@db:5432/qualia_db")
WEB3_PROVIDER = os.getenv("WEB3_PROVIDER", "http://blockchain:8545")
CONTRACT_ADDRESS = os.getenv("CONTRACT_ADDRESS", "0xYourDeployedAddress")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")
ALGORITHM = "HS256"

# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Web3 setup
web3 = Web3(Web3.HTTPProvider(WEB3_PROVIDER))

# AI model
try:
    empathy_model = tf.keras.models.load_model('/app/empathy_model.h5')
except:
    empathy_model = None

# Prometheus metrics
registry = CollectorRegistry()
qualia_mints = Counter('qualia_mints_total', 'Total qualia tokens minted', registry=registry)
ai_accuracy = Gauge('ai_empathy_accuracy', 'AI empathy model accuracy', registry=registry)
api_requests = Counter('api_requests_total', 'Total API requests', registry=registry)

# FastAPI app
app = FastAPI(
    title="Proof-of-Qualia API",
    version="2.0.0",
    description="Advanced API for qualia minting, AI, and blockchain integration."
)

# Middleware
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["*"])  # Restrict in prod
limiter = Limiter(key_func=get_remote_address, default_limits=["100/minute"])
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)

# Security
security = HTTPBearer()

# Pydantic models
class QualiaRequest(BaseModel):
    user_id: str
    neural_data: list

    @validator('neural_data')
    def validate_data(cls, v):
        if len(v) > 1000:
            raise ValueError('Neural data too large')
        return v

class AuthRequest(BaseModel):
    username: str
    password: str

class QualiaLog(BaseModel):
    user_id: str
    proof_hash: str
    neural_data: list
    tx_hash: str = None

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

# Background tasks
def log_qualia_async(proof: QualiaProof, db: Session):
    db.add(proof)
    db.commit()
    logger.info(f"Qualia logged: {proof.proof_hash}")

def retrain_ai_async():
    # Simulate retraining
    if empathy_model:
        # Fetch data from DB and retrain (simplified)
        logger.info("AI retraining started")
        # ... retrain logic ...
        ai_accuracy.set(0.95)
        logger.info("AI retrained")

# Auth endpoints
@app.post("/auth/login")
@limiter.limit("5/minute")
async def login(request: Request, auth: AuthRequest):
    api_requests.inc()
    if auth.username == "qualia_user" and auth.password == "secure_pass":
        token = create_access_token({"sub": auth.username})
        return {"access_token": token, "token_type": "bearer"}
    raise HTTPException(status_code=401, detail="Invalid credentials")

# Qualia endpoints
@app.post("/qualia/generate-proof")
async def generate_proof(request: QualiaRequest, user: str = Depends(verify_token), background_tasks: BackgroundTasks = BackgroundTasks()):
    api_requests.inc()
    if request.user_id != user:
        raise HTTPException(status_code=403, detail="User mismatch")
    proof = generate_qualia_proof(request.user_id, request.neural_data)
    # Log to DB async
    db = next(get_db())
    proof_obj = QualiaProof(user_id=request.user_id, proof_hash=proof, neural_data=request.neural_data)
    background_tasks.add_task(log_qualia_async, proof_obj, db)
    return {"proof": proof, "user": user}

@app.post("/qualia/upload-bci")
async def upload_bci(file: UploadFile = File(...), user: str = Depends(verify_token)):
    api_requests.inc()
    if not file.filename.endswith(('.json', '.txt')):
        raise HTTPException(status_code=400, detail="Invalid file type")
    content = await file.read()
    try:
        data = json.loads(content)
        proof = generate_qualia_proof(user, data)
        return {"proof": proof, "data_length": len(data)}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/qualia/history/{user_id}")
async def get_history(user_id: str, db: Session = Depends(get_db), user: str = Depends(verify_token)):
    api_requests.inc()
    if user_id != user:
        raise HTTPException(status_code=403, detail="Access denied")
    proofs = db.query(QualiaProof).filter(QualiaProof.user_id == user_id).all()
    return [{"proof_hash": p.proof_hash, "minted": p.minted, "created_at": p.created_at.isoformat()} for p in proofs]

# AI endpoints
@app.post("/ai/empathy-score")
async def empathy_score(request: QualiaRequest, user: str = Depends(verify_token)):
    api_requests.inc()
    if not empathy_model:
        return {"score": 0.5, "note": "Model not loaded"}
    X = np.array(request.neural_data).flatten().reshape(1, -1)
    if X.shape[1] != 240:
        X = np.pad(X, (0, 240 - X.shape[1]), 'constant')[:, :240]
    prediction = empathy_model.predict(X)[0][0]
    return {"empathy_score": float(prediction), "emotion": "joy" if prediction > 0.5 else "sadness"}

@app.post("/ai/retrain")
async def retrain_ai(background_tasks: BackgroundTasks, user: str = Depends(verify_token)):
    api_requests.inc()
    background_tasks.add_task(retrain_ai_async)
    return {"message": "Retraining started"}

# Blockchain endpoints
@app.post("/blockchain/mint-qualia")
async def mint_qualia(proof: str, user: str = Depends(verify_token), background_tasks: BackgroundTasks = BackgroundTasks()):
    api_requests.inc()
    if not web3.is_connected():
        raise HTTPException(status_code=500, detail="Blockchain not connected")
    # Simplified minting (add signer in prod)
    qualia_mints.inc()
    # Update DB
    db = next(get_db())
    proof_obj = db.query(QualiaProof).filter(QualiaProof.proof_hash == proof).first()
    if proof_obj:
        proof_obj.minted = True
        proof_obj.tx_hash = "0xMockTx" + proof[:10]
        db.commit()
    return {"tx_hash": "0xMockTx" + proof[:10], "status": "success"}

# WebSocket for real-time BCI
@app.websocket("/ws/bci-stream")
async def bci_websocket(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            parsed = json.loads(data)
            proof = generate_qualia_proof("websocket_user", parsed["data"])
            await websocket.send_text(json.dumps({"proof": proof, "timestamp": datetime.datetime.utcnow().isoformat()}))
            await asyncio.sleep(1)
    except WebSocketDisconnect:
        logger.info("WebSocket disconnected")

# Metrics endpoint
@app.get("/metrics")
async def metrics():
    return JSONResponse(content=generate_latest(registry))

# Health check
@app.get("/health")
async def health():
    return {
        "status": "alive",
        "blockchain_connected": web3.is_connected(),
        "db_connected": engine.execute("SELECT 1").fetchone() is not None
    }

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled error: {exc}")
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001, reload=True)
