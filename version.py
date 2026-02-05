from pathlib import Path

__version__ = "1.0.0"

def get_version():
    """Read version from VERSION file"""
    version_file = Path(__file__).parent / "VERSION"
    return version_file.read_text().strip()

class SemanticVersion:
    def __init__(self, major=0, minor=0, patch=0):
        self.major = major
        self.minor = minor
        self.patch = patch
    
    def bump_major(self):
        self.major += 1
        self.minor = 0
        self.patch = 0
    
    def bump_minor(self):
        self.minor += 1
        self.patch = 0
    
    def bump_patch(self):
        self.patch += 1
    
    def __str__(self):
        return f"{self.major}.{self.minor}.{self.patch}"
