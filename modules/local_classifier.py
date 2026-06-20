import re

class LocalClassifier:
    
    @staticmethod
    def classify(filename: str, document_text: str) -> dict:
        score = 0
        reasons = []
        
        # 1. Filename Analysis
        filename_lower = filename.lower()
        business_filename_keywords = ['requirement', 'specification', 'proposal', 'policy', 'design', 'report', 'business']
        
        found_filename_kws = [kw for kw in business_filename_keywords if kw in filename_lower]
        if found_filename_kws:
            score += 40
            reasons.append(f"Filename contains business indicators: {', '.join(found_filename_kws)}")
            
        # 2. Document Headings (First 1500 chars)
        first_page_text = document_text[:1500].lower()
        heading_keywords = [
            'business requirements', 
            'software requirements', 
            'system design', 
            'project proposal',
            'annual report'
        ]
        
        found_headings = [hw for hw in heading_keywords if hw in first_page_text]
        if found_headings:
            score += 35
            reasons.append(f"Detected business heading structures: {', '.join(found_headings)}")
            
        # 3. Body Keywords (First 5000 chars)
        body_text = document_text[:5000].lower()
        body_keywords = ['stakeholder', 'compliance', 'roi', 'enterprise', 'architecture', 'user stories', 'workflow', 'system']
        
        found_body_kws = [kw for kw in body_keywords if kw in body_text]
        if len(found_body_kws) >= 2:
            score += 25
            reasons.append(f"Found business terminology: {', '.join(found_body_kws)}")
            
        # Classification Threshold
        is_business = score >= 40
        
        doc_type = "Business Document" if is_business else "General Document"
        strength = "High" if score >= 75 else "Medium" if score >= 40 else "Low"
        
        if is_business:
            recommended_analysis = [
                "business_summary",
                "business_functional_reqs",
                "business_user_stories",
                "business_risks"
            ]
        else:
            recommended_analysis = [
                "general_summary",
                "general_key_points",
                "general_glossary"
            ]
            reasons = ["No strong business indicators found. Defaulting to general analysis."] if not reasons else reasons
            
        return {
            "document_type": doc_type,
            "score": score,
            "detection_strength": strength if is_business else "N/A",
            "classification_reason": reasons,
            "recommended_features": recommended_analysis
        }
