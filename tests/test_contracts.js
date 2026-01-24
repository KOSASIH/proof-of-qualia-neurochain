const { expect } = require("chai");

describe("NeuroMint", function () {
  it("Should mint qualia and update balance", async function () {
    const NeuroMint = await ethers.getContractFactory("NeuroMint");
    const neuroMint = await NeuroMint.deploy();

    const proof = ethers.utils.keccak256(ethers.utils.toUtf8Bytes("test_proof"));
    await neuroMint.mintQualia(proof);

    expect(await neuroMint.getBalance(await ethers.provider.getSigner(0).getAddress())).to.equal(1);
  });
});
