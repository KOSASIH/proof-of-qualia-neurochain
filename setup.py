from setuptools import setup

setup(
    name="proof-of-qualia-cli",
    version="1.0.0",
    py_modules=["cli.cli_tool"],
    install_requires=[
        "click",
        "requests",
        "web3",
        "python-dotenv"
    ],
    entry_points={
        "console_scripts": [
            "qualia-cli=cli.cli_tool:cli"
        ]
    }
)
