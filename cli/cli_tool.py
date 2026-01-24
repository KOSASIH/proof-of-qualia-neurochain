# CLI Tool for Proof-of-Qualia Administration: Commands for deployment, queries, and management.

import click
import requests
import json
import os
from web3 import Web3
from dotenv import load_dotenv
import subprocess

# Load env vars
load_dotenv()
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8001")
WEB3_PROVIDER = os.getenv("WEB3_PROVIDER", "http://localhost:8545")
CONTRACT_ADDRESS = os.getenv("CONTRACT_ADDRESS", "0xYourDeployedAddress")
web3 = Web3(Web3.HTTPProvider(WEB3_PROVIDER))

@click.group()
@click.option('--config', default='.env', help='Path to config file')
def cli(config):
    """Proof-of-Qualia Admin CLI"""
    load_dotenv(config)
    click.echo(f"Using config: {config}")

@cli.command()
@click.option('--network', default='localhost', help='Network to deploy to')
def deploy_contract(network):
    """Deploy NeuroMint contract"""
    try:
        # Simulate deployment (in real, use Hardhat script)
        result = subprocess.run(["npx", "hardhat", "run", "scripts/deploy.js", "--network", network], capture_output=True, text=True)
        if result.returncode == 0:
            click.echo("Contract deployed successfully!")
            click.echo(result.stdout)
        else:
            click.echo("Deployment failed:", result.stderr)
    except Exception as e:
        click.echo(f"Error: {e}")

@cli.command()
@click.argument('user_id')
def get_balance(user_id):
    """Get qualia balance for a user"""
    try:
        response = requests.get(f"{BACKEND_URL}/qualia/history/{user_id}")
        if response.status_code == 200:
            data = response.json()
            balance = len([p for p in data if p['minted']])
            click.echo(f"Balance for {user_id}: {balance} Neuro-Tokens")
        else:
            click.echo("Failed to fetch balance")
    except Exception as e:
        click.echo(f"Error: {e}")

@cli.command()
@click.option('--version', default='v1.0', help='Model version')
def retrain_ai(version):
    """Retrain AI empathy model"""
    try:
        # Trigger retraining via backend or direct
        response = requests.post(f"{BACKEND_URL}/ai/retrain", json={"version": version})
        if response.status_code == 200:
            click.echo("AI model retrained successfully!")
        else:
            click.echo("Retrain failed")
    except Exception as e:
        click.echo(f"Error: {e}")

@cli.command()
@click.argument('user_id')
@click.argument('wallet')
def add_user(user_id, wallet):
    """Add a new user"""
    try:
        response = requests.post(f"{BACKEND_URL}/users/add", json={"user_id": user_id, "wallet_address": wallet})
        if response.status_code == 201:
            click.echo(f"User {user_id} added!")
        else:
            click.echo("Failed to add user")
    except Exception as e:
        click.echo(f"Error: {e}")

@cli.command()
def status():
    """Check system status"""
    try:
        backend_status = requests.get(f"{BACKEND_URL}/health").status_code == 200
        blockchain_status = web3.is_connected()
        click.echo(f"Backend: {'Up' if backend_status else 'Down'}")
        click.echo(f"Blockchain: {'Connected' if blockchain_status else 'Disconnected'}")
    except Exception as e:
        click.echo(f"Error: {e}")

if __name__ == '__main__':
    cli()
