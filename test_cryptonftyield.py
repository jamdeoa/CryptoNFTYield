# test_cryptonftyield.py
"""
Tests for CryptoNFTYield module.
"""

import unittest
from cryptonftyield import CryptoNFTYield

class TestCryptoNFTYield(unittest.TestCase):
    """Test cases for CryptoNFTYield class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoNFTYield()
        self.assertIsInstance(instance, CryptoNFTYield)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoNFTYield()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
