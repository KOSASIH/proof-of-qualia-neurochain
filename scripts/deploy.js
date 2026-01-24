const hre = require("hardhat");

async function main() {
  const NeuroMint = await hre.ethers.getContractFactory("NeuroMint");
  const neuroMint = await NeuroMint.deploy();

  await neuroMint.deployed();

  console.log("NeuroMint deployed to:", neuroMint.address);
}

main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error(error);
    process.exit(1);
  });
