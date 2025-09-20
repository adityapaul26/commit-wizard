from setuptools import setup, find_packages

setup(
    name="commitwizard",
    version="0.1",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "commitwizard=commitwizard.cli:main",
        ],
    },
    install_requires=[],
    python_requires=">=3.7",
)

