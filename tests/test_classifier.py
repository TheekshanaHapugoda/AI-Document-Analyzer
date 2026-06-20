import unittest
import sys
import os

# Add parent dir to path to import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.local_classifier import LocalClassifier

class TestLocalClassifier(unittest.TestCase):
    
    def test_business_document_by_filename(self):
        filename = "Software_Requirements_Specification.pdf"
        text = "Just some standard text without business keywords."
        result = LocalClassifier.classify(filename, text)
        
        self.assertEqual(result["document_type"], "Business Document")
        self.assertGreaterEqual(result["score"], 40)
        self.assertIn("Filename contains business indicators: requirement, specification", result["classification_reason"][0])
        
    def test_general_document(self):
        filename = "Machine_Learning_Article.pdf"
        text = "This is a general article about artificial intelligence and neural networks."
        result = LocalClassifier.classify(filename, text)
        
        self.assertEqual(result["document_type"], "General Document")
        self.assertEqual(result["score"], 0)
        
    def test_business_document_by_heading_and_body(self):
        filename = "Untitled_Doc.pdf"
        text = "Project Proposal\n\nWe need to align with our stakeholder and ensure compliance with the new system architecture workflow."
        result = LocalClassifier.classify(filename, text)
        
        self.assertEqual(result["document_type"], "Business Document")
        self.assertGreaterEqual(result["score"], 60) # 35 for heading + 25 for body
        self.assertIn("business_user_stories", result["recommended_features"])

if __name__ == '__main__':
    unittest.main()
