# End-to-End Tests for Proof-of-Qualia: Simulates user interactions from wallet connect to token minting.

import pytest
from playwright.sync_api import expect

def test_full_qualia_minting_flow(page, base_url):
    # Navigate to dApp
    page.goto(base_url)
    expect(page.locator("h1")).to_contain_text("Proof-of-Qualia Neurochain")

    # Mock MetaMask connection (in real tests, use extension or wallet emulator)
    page.add_init_script("""
        window.ethereum = {
            request: async (args) => {
                if (args.method === 'eth_requestAccounts') return ['0xMockAccount123'];
                if (args.method === 'eth_accounts') return ['0xMockAccount123'];
                return null;
            },
            isMetaMask: true,
            selectedAddress: '0xMockAccount123'
        };
    """)

    # Click connect wallet
    page.locator("#connectWallet").click()
    expect(page.locator("#status")).to_contain_text("Wallet connected")

    # Simulate BCI and generate proof
    page.locator("#simulateBCI").click()
    page.wait_for_timeout(2000)  # Wait for simulation
    expect(page.locator("#proofDisplay")).to_be_visible()
    proof = page.locator("#proofValue").text_content()

    # Mint qualia (mock blockchain interaction)
    page.add_init_script(f"""
        window.originalSend = window.ethereum.request;
        window.ethereum.request = async (args) => {{
            if (args.method === 'eth_sendTransaction') {{
                return '0xMockTxHash{args.params[0].data.slice(-10)}';  // Mock tx
            }}
            return window.originalSend(args);
        }};
    """)
    page.locator("#mintQualia").click()
    expect(page.locator("#status")).to_contain_text("Qualia minted successfully")
    expect(page.locator("#balanceValue")).to_contain_text("1")  # Balance updated

def test_api_integration_via_frontend(page, base_url):
    # Test backend API calls through frontend
    page.goto(base_url)
    # Simulate API fetch (e.g., for proof generation)
    result = page.evaluate("""
        fetch('/api/qualia/generate-proof', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ user_id: 'test', neural_data: [1,2,3] })
        }).then(r => r.json());
    """)
    assert "proof" in result

def test_visual_regression(page, base_url):
    # Capture screenshot for visual diff
    page.goto(base_url)
    page.screenshot(path="screenshots/homepage.png")
    # In CI, compare with baseline using tools like Percy or Playwright's to_match_snapshot

def test_error_handling(page, base_url):
    # Test invalid actions
    page.goto(base_url)
    page.locator("#mintQualia").click()  # Without proof
    expect(page.locator("#status")).to_contain_text("No proof available")
