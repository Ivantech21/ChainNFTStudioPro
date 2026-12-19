# test_chainnftstudiopro.py
"""
Tests for ChainNFTStudioPro module.
"""

import unittest
from chainnftstudiopro import ChainNFTStudioPro

class TestChainNFTStudioPro(unittest.TestCase):
    """Test cases for ChainNFTStudioPro class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ChainNFTStudioPro()
        self.assertIsInstance(instance, ChainNFTStudioPro)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ChainNFTStudioPro()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
