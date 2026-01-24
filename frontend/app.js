// Advanced dApp for Proof-of-Qualia: Connects to blockchain, simulates BCI, generates proofs, and mints tokens.

let web3;
let contract;
let userAccount;
const contractAddress = '0xYourDeployedContractAddress'; // Replace with actual address after deployment
const contractABI = [
    {
        "inputs": [{"internalType": "bytes32", "name": "proof", "type": "bytes32"}],
        "name": "mintQualia",
        "outputs": [],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [{"internalType": "address", "name": "user", "type": "address"}],
        "name": "getBalance",
        "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}],
        "stateMutability": "view",
        "type": "function"
    }
];

// Initialize Web3 and contract
async function initWeb3() {
    if (window.ethereum) {
        web3 = new Web3(window.ethereum);
        try {
            await window.ethereum.request({ method: 'eth_requestAccounts' });
            userAccount = (await web3.eth.getAccounts())[0];
            contract = new web3.eth.Contract(contractABI, contractAddress);
            updateBalance();
            document.getElementById('connectWallet').style.display = 'none';
            document.getElementById('simulateBCI').disabled = false;
            showStatus('Wallet connected! Account: ' + userAccount, 'success');
        } catch (error) {
            showStatus('User denied wallet connection.', 'danger');
        }
    } else {
        showStatus('MetaMask not detected. Install it to proceed.', 'warning');
    }
}

// Simulate BCI data using Web Audio API (advanced: captures microphone as "neural" input)
async function simulateBCI() {
    try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        const audioContext = new AudioContext();
        const analyser = audioContext.createAnalyser();
        const source = audioContext.createMediaStreamSource(stream);
        source.connect(analyser);
        analyser.fftSize = 256;
        const bufferLength = analyser.frequencyBinCount;
        const dataArray = new Uint8Array(bufferLength);

        // Capture 1 second of "neural" data
        setTimeout(() => {
            analyser.getByteFrequencyData(dataArray);
            const neuralData = Array.from(dataArray).slice(0, 10); // Take first 10 values as mock qualia
            const proof = web3.utils.keccak256(userAccount + JSON.stringify(neuralData));
            document.getElementById('proofValue').textContent = proof;
            document.getElementById('proofDisplay').style.display = 'block';
            document.getElementById('mintQualia').disabled = false;
            showStatus('BCI simulated! Proof generated.', 'success');
            stream.getTracks().forEach(track => track.stop()); // Stop mic
        }, 1000);
    } catch (error) {
        showStatus('Microphone access denied. Using random simulation.', 'warning');
        // Fallback: Random data
        const neuralData = Array.from({length: 10}, () => Math.floor(Math.random() * 256));
        const proof = web3.utils.keccak256(userAccount + JSON.stringify(neuralData));
        document.getElementById('proofValue').textContent = proof;
        document.getElementById('proofDisplay').style.display = 'block';
        document.getElementById('mintQualia').disabled = false;
    }
}

// Mint qualia token on blockchain
async function mintQualia() {
    const proof = document.getElementById('proofValue').textContent;
    if (!proof) return showStatus('No proof available.', 'danger');
    
    try {
        await contract.methods.mintQualia(proof).send({ from: userAccount });
        showStatus('Qualia minted successfully!', 'success');
        updateBalance();
        document.getElementById('mintQualia').disabled = true;
    } catch (error) {
        showStatus('Minting failed: ' + error.message, 'danger');
    }
}

// Update user balance
async function updateBalance() {
    if (contract && userAccount) {
        const balance = await contract.methods.getBalance(userAccount).call();
        document.getElementById('balanceValue').textContent = balance;
    }
}

// Utility: Show status messages
function showStatus(message, type) {
    const statusEl = document.getElementById('status');
    statusEl.textContent = message;
    statusEl.className = `alert alert-${type}`;
    statusEl.style.display = 'block';
    setTimeout(() => statusEl.style.display = 'none', 5000);
}

// Event listeners
document.getElementById('connectWallet').addEventListener('click', initWeb3);
document.getElementById('simulateBCI').addEventListener('click', simulateBCI);
document.getElementById('mintQualia').addEventListener('click', mintQualia);

// Auto-init if wallet already connected
window.addEventListener('load', async () => {
    if (window.ethereum && window.ethereum.selectedAddress) {
        initWeb3();
    }
});
