from setuptools import setup, find_packages

setup(
    name="miftah-tea-web3",
    version="1.0.0",
    author="Miftah",
    description="A professional open-source utility package for Web3 and Airdrop developers",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/elvisuzana/tea-web3-tools",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
    install_requires=[],
)
