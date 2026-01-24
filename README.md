# proof-of-qualia-neurochain
A prototype blockchain framework for Proof-of-Qualia consensus, simulating neuro-minting via BCI data integration. Includes smart contracts, qualia verification algorithms, and AI training modules to explore human cognition as currency in a post-AI economy.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)](https://docker.com)
[![Python](https://img.shields.io/badge/Python-3.10+-green.svg)](https://python.org)
[![Node.js](https://img.shields.io/badge/Node.js-16+-blue.svg)](https://nodejs.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-red.svg)](https://fastapi.tiangolo.com)
[![Web3](https://img.shields.io/badge/Web3-6.15+-orange.svg)](https://web3js.readthedocs.io)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.10+-orange.svg)](https://tensorflow.org)
[![Coverage](https://codecov.io/gh/KOSASIH/proof-of-qualia-neurochain/branch/main/graph/badge.svg)](https://codecov.io/gh/KOSASIH/proof-of-qualia-neurochain)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python)](https://www.python.org/)
[![Node.js](https://img.shields.io/badge/Node.js-16+-339933?logo=node.js)](https://nodejs.org/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker)](https://www.docker.com/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Web3](https://img.shields.io/badge/Web3-6.15+-F16822?logo=web3.js)](https://web3js.readthedocs.io/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.10+-FF6F00?logo=tensorflow)](https://www.tensorflow.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15+-336791?logo=postgresql)](https://www.postgresql.org/)
[![Redis](https://img.shields.io/badge/Redis-7+-DC382D?logo=redis)](https://redis.io/)
[![Prometheus](https://img.shields.io/badge/Prometheus-Latest-E6522C?logo=prometheus)](https://prometheus.io/)
[![Grafana](https://img.shields.io/badge/Grafana-Latest-F46800?logo=grafana)](https://grafana.com/)
[![Hardhat](https://img.shields.io/badge/Hardhat-Latest-FFDB1A?logo=hardhat)](https://hardhat.org/)
[![Ethereum](https://img.shields.io/badge/Ethereum-Compatible-3C3C3D?logo=ethereum)](https://ethereum.org/)
[![JWT](https://img.shields.io/badge/JWT-IO-000000?logo=json-web-tokens)](https://jwt.io/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0+-D71F00?logo=sqlalchemy)](https://www.sqlalchemy.org/)
[![Playwright](https://img.shields.io/badge/Playwright-1.40+-2EAD33?logo=playwright)](https://playwright.dev/)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-Latest-2088FF?logo=github-actions)](https://github.com/features/actions)
[![Traefik](https://img.shields.io/badge/Traefik-v2.10-24A1C1?logo=traefik)](https://traefik.io/)
[![Nginx](https://img.shields.io/badge/Nginx-Latest-009639?logo=nginx)](https://nginx.org/)
[![React](https://img.shields.io/badge/React-18+-61DAFB?logo=react)](https://reactjs.org/)
[![WebSockets](https://img.shields.io/badge/WebSockets-API-010101?logo=websocket)](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets)

## Related International Institutions

[![World Bank](https://img.shields.io/badge/World%20Bank-Global%20Development-007ACC)](https://www.worldbank.org/)
[![United Nations](https://img.shields.io/badge/United%20Nations-Global%20Policy-009EDB)](https://www.un.org/)
[![IEEE](https://img.shields.io/badge/IEEE-AI%20%26%20Neuroscience-00629B)](https://www.ieee.org/)
[![WHO](https://img.shields.io/badge/WHO-Health%20%26%20Neuroscience-0093D5)](https://www.who.int/)
[![OECD](https://img.shields.io/badge/OECD-AI%20Economy-003366)](https://www.oecd.org/)
[![World Economic Forum](https://img.shields.io/badge/World%20Economic%20Forum-Future%20of%20Work-1F2E3D)](https://www.weforum.org/)
[![UNESCO](https://img.shields.io/badge/UNESCO-AI%20Ethics-0072BC)](https://en.unesco.org/)
[![ITU](https://img.shields.io/badge/ITU-Digital%20Tech-0071BC)](https://www.itu.int/)
[![ISO](https://img.shields.io/badge/ISO-Standards-001F3F)](https://www.iso.org/)
[![European Commission](https://img.shields.io/badge/European%20Commission-AI%20Regulation-003399)](https://ec.europa.eu/)
[![IMF](https://img.shields.io/badge/IMF-Global%20Currency-0074BA)](https://www.imf.org/)

# Proof-of-Qualia-Neurochain

> **Proof-of-Qualia-Neurochain** is a revolutionary decentralized system redefining value through human cognition. In a post-AI world, "qualia" (subjective experiences like emotion and intuition) becomes currency, backed by verified neural data. Mint neuro-tokens via BCI interfaces, train empathetic AI, and transact on a qualia-powered blockchain. This repo provides a full-stack, production-ready implementation with advanced features like real-time WebSockets, AI retraining, monitoring, and scalable orchestration.

## 🌟 Key Features

- **Neuro-Minting**: Generate and verify qualia proofs from BCI data, mint tokens on Ethereum-compatible blockchain.
- **AI Empathy Training**: Use qualia data to train models for ethical AI, with continuous retraining.
- **Real-Time Interactions**: WebSockets for live BCI streaming, async API for high throughput.
- **Full-Stack Orchestration**: Docker Compose with Traefik reverse proxy, PostgreSQL DB, Redis caching, Prometheus/Grafana monitoring.
- **Security & Scalability**: JWT auth, rate limiting, secrets management, GPU-accelerated AI, and horizontal scaling.
- **Developer Tools**: CLI for admin tasks, Makefile for automation, CI/CD with GitHub Actions, e2e tests with Playwright.
- **Live Demo**: Access the dApp at [app.localhost](http://app.localhost) (via Traefik), API docs at [api.localhost/docs](http://api.localhost/docs).

## 🏗️ Architecture Overview

```
+-------------------+     +-------------------+     +-------------------+
|   Frontend dApp   | --> |   Backend API     | --> |   Blockchain      |
|   (React/Nginx)   |     |   (FastAPI)       |     |   (Hardhat)       |
+-------------------+     +-------------------+     +-------------------+
          |                       |                       |
          v                       v                       v
+-------------------+     +-------------------+     +-------------------+
|   AI Worker       |     |   Database        |     |   Monitoring      |
|   (TensorFlow)    |     |   (PostgreSQL)    |     |   (Prom/Grafana)  |
+-------------------+     +-------------------+     +-------------------+
          |                       |                       |
          +-----------------------+-----------------------+
                          |   Redis Cache   |
                          +-------------------+
```

- **Blockchain Layer**: Proof-of-Qualia consensus via Hardhat/Ethereum.
- **API Layer**: REST/WebSocket endpoints for qualia ops, AI inference, and minting.
- **Data Layer**: Persistent storage with ORM, caching for performance.
- **AI Layer**: Continuous model training on qualia data.
- **Monitoring Layer**: Real-time metrics, alerts, and dashboards.
- **Orchestration**: Docker Compose with profiles for dev/prod scaling.

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose (v3.8+)
- Git
- Python 3.10+, Node.js 16+, npm
- (Optional) GPU for AI acceleration

### 1. Clone and Initialize
```bash
git clone https://github.com/KOSASIH/proof-of-Qualia-Neurochain.git
cd proof-of-qualia-neurochain
make init  # Install deps, copy .env
```

### 2. Setup Secrets
Create `./secrets/` and add files (e.g., `echo "secure_pass" > secrets/db_password.txt` for DB, JWT, Grafana).

### 3. Run the Full Stack
```bash
make build  # Build images
make run    # Start all services
```
- **Access Points**:
  - dApp: [http://app.localhost](http://app.localhost) (connect MetaMask to http://blockchain.localhost:8545)
  - API Docs: [http://api.localhost/docs](http://api.localhost/docs)
  - Monitoring: [http://dashboards.localhost](http://dashboards.localhost) (admin/admin)
  - Traefik Dashboard: [http://traefik.localhost](http://traefik.localhost)

### 4. Test Qualia Minting
1. Open dApp, connect wallet.
2. Simulate BCI (grant mic access for audio-based qualia).
3. Generate proof, mint token – watch metrics update in Grafana.

## 📖 Usage Guide

### CLI Commands
Use the CLI for admin tasks:
```bash
pip install -e .
qualia-cli status  # Check system health
qualia-cli get-balance user123  # Query user balance
qualia-cli deploy-contract  # Deploy to blockchain
```

### API Endpoints
- **POST /auth/login**: Authenticate and get JWT.
- **POST /qualia/generate-proof**: Generate qualia proof from BCI data.
- **POST /blockchain/mint-qualia**: Mint token on-chain.
- **WS /ws/bci-stream**: Real-time BCI streaming.
- Full docs at [api.localhost/docs](http://api.localhost/docs).

### Makefile Targets
```bash
make help      # List all commands
make test      # Run unit/e2e tests
make deploy    # Deploy contracts and stack
make ai-train  # Train AI model
make clean     # Cleanup
```

## 🔧 Development

### Local Setup (Without Docker)
```bash
# Backend
cd backend && pip install -r requirements.txt && python api_server.py

# Frontend
cd frontend && python -m http.server 8080

# Contracts
cd contracts && npm install && npx hardhat node
```

### Testing
```bash
make test  # Runs pytest, Hardhat tests, Playwright e2e
pytest e2e_tests/ --browser chromium  # Manual e2e
```

### CI/CD
- Push to `main` triggers GitHub Actions: lint, test, build, deploy.
- View workflows at [Actions](https://github.com/KOSASIH/proof-of-qualia-neurochain/actions).

## 🔒 Security & Best Practices

- **Authentication**: JWT-based with expiration; rate-limited (100 req/min).
- **Data Privacy**: Neural data hashed; no raw storage without consent.
- **Secrets**: Managed via Docker secrets; never commit to repo.
- **Audits**: Run `make lint` for code quality; use tools like Bandit for Python security.
- **Production**: Enable SSL via Traefik, use managed DB/Redis, scale with Kubernetes.

## 📊 Monitoring & Metrics

- **Prometheus**: Scrapes metrics from `/metrics` endpoint.
- **Grafana**: Pre-loaded dashboards for qualia mints, AI accuracy, gas usage.
- **Alerts**: Configured for high mint rates or low AI performance.
- Access at [dashboards.localhost](http://dashboards.localhost).

## 🤝 Contributing

1. Fork the repo.
2. Create a feature branch: `git checkout -b feature/new-qualia-feature`.
3. Commit changes: `git commit -m "Add new qualia endpoint"`.
4. Push and open a PR.
5. Run `make test` before submitting.

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Inspired by qualia philosophy (David Chalmers) and BCI advancements (Neuralink).
- Built with FastAPI, Web3, TensorFlow, and Docker.
- Thanks to the open-source community for tools like Prometheus and Grafana.

---

**Live and Functional**: This README is interactive – try the commands above to experience Proof-of-Qualia in action. For issues, open a [GitHub Issue](https://github.com/KOSASIH/proof-of-qualia-neurochain/issues). 🚀
```
