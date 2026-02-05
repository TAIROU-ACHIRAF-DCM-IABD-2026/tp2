from setuptools import setup
from pathlib import Path

version = Path("VERSION").read_text().strip()

setup(
    name="semantic-versioning-demo",
    version=version,
    description="Demonstration of semantic versioning",
    py_modules=["version", "demo"],
)
