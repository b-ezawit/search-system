import os
import json
from beir import util
from beir.datasets.data_loader import GenericDataLoader

def load_and_save_data():
    # Ensure directories exist
    os.makedirs("data/raw", exist_ok=True)
    os.makedirs("data/processed", exist_ok=True)
    
    # Download and unzip dataset
    url = "https://public.ukp.informatik.tu-darmstadt.de/thakur/BEIR/datasets/scifact.zip"
    data_path = "data/raw"
    data_folder = util.download_and_unzip(url, data_path)
    
    # Load corpus, queries, and relevance labels
    corpus, queries, qrels = GenericDataLoader(data_folder=data_folder).load(split="test")
    
    # Select the first 30 short documents
    sample_corpus = []
    for doc_id, doc in list(corpus.items())[:30]:
        sample_corpus.append({
            "doc_id": doc_id,
            "title": doc.get("title", ""),
            "text": doc.get("text", "")
        })
        
    
    # Save to processed folder
    output_path = "data/processed/corpus_30.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(sample_corpus, f, indent=2)
        
    print(f"Saved {len(sample_corpus)} documents to {output_path}")

if __name__ == "__main__":
    load_and_save_data()
