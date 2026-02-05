import unittest
from version import SemanticVersion, get_version
from pathlib import Path


class TestSemanticVersion(unittest.TestCase):
    
    def test_initial_version(self):
        v = SemanticVersion(1, 0, 0)
        self.assertEqual(str(v), "1.0.0")
    
    def test_bump_patch(self):
        v = SemanticVersion(1, 0, 0)
        v.bump_patch()
        self.assertEqual(str(v), "1.0.1")
    
    def test_bump_minor(self):
        v = SemanticVersion(1, 0, 5)
        v.bump_minor()
        self.assertEqual(str(v), "1.1.0")
    
    def test_bump_major(self):
        v = SemanticVersion(1, 5, 3)
        v.bump_major()
        self.assertEqual(str(v), "2.0.0")
    
    def test_multiple_bumps(self):
        v = SemanticVersion(0, 1, 0)
        v.bump_patch()
        v.bump_patch()
        self.assertEqual(str(v), "0.1.2")
        v.bump_minor()
        self.assertEqual(str(v), "0.2.0")
        v.bump_major()
        self.assertEqual(str(v), "1.0.0")
    
    def test_get_version_from_file(self):
        version = get_version()
        self.assertRegex(version, r'^\d+\.\d+\.\d+$')


if __name__ == '__main__':
    unittest.main()
