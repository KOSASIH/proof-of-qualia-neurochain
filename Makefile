# Makefile for Proof-of-Qualia-Neurochain: Automates build, run, test, and deploy tasks.

.PHONY: help build run test clean deploy lint format init db-migrate ai-train cli status logs

# Default target
help:
	@echo "Available commands:"
	@echo "  init        - Initialize the project (install deps, setup env)"
	@echo "  build       - Build Docker images"
	@echo "  run         - Start the full stack with Docker Compose"
	@echo "  test        - Run all tests (unit, e2e)"
	@echo "  lint        - Lint code"
	@echo "  format      - Format code"
	@echo "  deploy      - Deploy contracts and stack"
	@echo "  ai-train    - Train AI model"
	@echo "  cli         - Run CLI tool"
	@echo "  status      - Check system status"
	@echo "  logs        - View logs"
	@echo "  clean       - Clean up containers and volumes"
	@echo "  db-migrate  - Run database migrations"

# Initialize project
init:
	@echo "Initializing Proof-of-Qualia..."
	pip install -r requirements.txt
	npm install --prefix contracts
	cp .env.example .env  # Copy example env
	@echo "Project initialized. Edit .env as needed."

# Build Docker images
build:
	docker-compose build --parallel

# Run the stack
run:
	docker-compose up -d
	@echo "Stack running. Access frontend at http://localhost:8080"

# Run tests
test:
	pytest tests/ --tb=short
	npx hardhat test --prefix contracts
	pytest e2e_tests/ --browser chromium --headed=false

# Lint code
lint:
	flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics --exclude=.git,__pycache__,build,dist
	npx eslint contracts/ --ext .js,.ts

# Format code
format:
	black . --exclude=.git
	npx prettier --write contracts/

# Deploy contracts and stack
deploy:
	npx hardhat run scripts/deploy.js --network localhost
	docker-compose up -d
	qualia-cli deploy-contract --network localhost

# Train AI model
ai-train:
	python ai_training/empathy_trainer.py
	@echo "AI model trained."

# Run CLI
cli:
	python cli/cli_tool.py $(filter-out $@,$(MAKECMDGOALS))

# Check status
status:
	python cli/cli_tool.py status
	docker-compose ps

# View logs
logs:
	docker-compose logs -f $(service)

# Clean up
clean:
	docker-compose down -v
	docker system prune -f
	rm -rf __pycache__ node_modules

# Database migration (if using Alembic)
db-migrate:
	alembic upgrade head  # Assuming Alembic is set up

# Catch-all for CLI args
%:
	@:
