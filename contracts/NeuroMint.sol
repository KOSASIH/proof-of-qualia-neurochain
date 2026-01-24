// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract NeuroMint {
    mapping(address => uint256) public qualiaBalance;
    mapping(bytes32 => bool) public usedProofs;  // Prevent replay attacks

    event QualiaMinted(address indexed user, uint256 amount, bytes32 proof);

    function mintQualia(bytes32 proof) public {
        require(!usedProofs[proof], "Proof already used");
        require(proof != 0, "Invalid qualia proof");

        // In a real impl, verify proof via an oracle (e.g., BCI data hash)
        usedProofs[proof] = true;
        qualiaBalance[msg.sender] += 1;  // Mint 1 neuro-token
        emit QualiaMinted(msg.sender, 1, proof);
    }

    function getBalance(address user) public view returns (uint256) {
        return qualiaBalance[user];
    }
}
