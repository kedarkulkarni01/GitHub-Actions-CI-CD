import unittest
from pathlib import Path

class RepositorySmokeTests(unittest.TestCase):
    def test_readme_exists(self):
        self.assertTrue(Path("README.md").is_file())

if __name__ == "__main__":
    unittest.main()
