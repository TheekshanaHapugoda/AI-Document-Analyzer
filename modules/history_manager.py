import os
import json
from datetime import datetime

class HistoryManager:
    def __init__(self, history_dir="data/history"):
        self.history_dir = history_dir
        # Ensure the directory exists
        os.makedirs(self.history_dir, exist_ok=True)
        
    def save_analysis(self, document_name: str, results: dict):
        """Saves the analysis dictionary to a JSON file."""
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        safe_doc_name = "".join([c for c in document_name if c.isalpha() or c.isdigit() or c==' ']).rstrip()
        safe_doc_name = safe_doc_name.replace(" ", "_")
        if not safe_doc_name:
            safe_doc_name = "Document"
            
        filename = f"{timestamp}_{safe_doc_name}.json"
        
        filepath = os.path.join(self.history_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump({
                "document_name": document_name,
                "timestamp": timestamp,
                "results": results
            }, f, ensure_ascii=False, indent=4)
            
    def get_history_list(self) -> list:
        """Returns a list of tuples: (filename, display_name) sorted by newest first."""
        if not os.path.exists(self.history_dir):
            return []
            
        history_files = []
        for file in os.listdir(self.history_dir):
            if file.endswith(".json"):
                filepath = os.path.join(self.history_dir, file)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        # Format timestamp nicely
                        dt = datetime.strptime(data.get('timestamp'), "%Y-%m-%d_%H-%M-%S")
                        nice_time = dt.strftime("%b %d, %H:%M")
                        display_name = f"{nice_time} - {data.get('document_name')}"
                        history_files.append((file, display_name))
                except Exception:
                    pass
                    
        # Sort by filename descending (which starts with timestamp, so newest first)
        history_files.sort(key=lambda x: x[0], reverse=True)
        return history_files
        
    def load_analysis(self, filename: str) -> dict:
        """Loads a specific analysis JSON file."""
        filepath = os.path.join(self.history_dir, filename)
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        return None
