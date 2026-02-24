import os
import json
import numpy as np
from pathlib import Path
from typing import List, Dict, Optional
import pickle

try:
    import faiss
    FAISS_AVAILABLE = True
except ImportError:
    FAISS_AVAILABLE = False
    print("Warning: FAISS not available. Using fallback search.")

try:
    from sentence_transformers import SentenceTransformer
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False
    print("Warning: SentenceTransformers not available. Using fallback search.")


class SemanticSearch:
    def __init__(self):
        self.model = None
        self.index = None
        self.papers = []
        self.embeddings = None
        
        # Initialize model and index
        self._load_model()
        self._load_papers()
        self._build_index()
    
    def _load_model(self):
        """Load the sentence transformer model"""
        if TRANSFORMERS_AVAILABLE:
            try:
                # Try to load from local path first
                model_path = Path("models/miniLM_model.bin")
                if model_path.exists():
                    self.model = SentenceTransformer(str(model_path))
                else:
                    # Use a lightweight model
                    self.model = SentenceTransformer('all-MiniLM-L6-v2')
                print("Model loaded successfully")
            except Exception as e:
                print(f"Error loading model: {e}")
                self.model = None
        else:
            self.model = None
    
    def _load_papers(self):
        """Load research papers from data directory"""
        papers_file = Path("data/sample_papers.json")
        
        # Sample papers if file doesn't exist
        sample_papers = [
            {
                "title": "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding",
                "abstract": "We introduce BERT, a method for pre-training language representations which obtains state-of-the-art results on a wide array of natural language processing tasks.",
                "authors": "Devlin et al.",
                "year": 2019,
                "url": "https://arxiv.org/abs/1810.04805"
            },
            {
                "title": "Attention Is All You Need",
                "abstract": "The dominant sequence transduction models are based on complex recurrent or convolutional neural networks. We propose a new simple network architecture, the Transformer, based solely on attention mechanisms.",
                "authors": "Vaswani et al.",
                "year": 2017,
                "url": "https://arxiv.org/abs/1706.03762"
            },
            {
                "title": "GPT-3: Language Models are Few-Shot Learners",
                "abstract": "We train GPT-3, an autoregressive language model with 175 billion parameters, and test its performance in the few-shot setting.",
                "authors": "Brown et al.",
                "year": 2020,
                "url": "https://arxiv.org/abs/2005.14165"
            },
            {
                "title": "Machine Learning in Healthcare: A Comprehensive Review",
                "abstract": "This paper reviews the application of machine learning techniques in healthcare, including diagnosis, treatment, and patient care.",
                "authors": "Smith et al.",
                "year": 2021,
                "url": "https://example.com/ml-healthcare"
            },
            {
                "title": "Deep Learning for Computer Vision: A Survey",
                "abstract": "We survey the recent advances in deep learning for computer vision tasks, including image classification, object detection, and semantic segmentation.",
                "authors": "Johnson et al.",
                "year": 2022,
                "url": "https://example.com/dl-cv-survey"
            },
            {
                "title": "Reproducibility in Machine Learning Research",
                "abstract": "This paper discusses the importance of reproducibility in ML research and proposes guidelines for ensuring reproducible experiments.",
                "authors": "Williams et al.",
                "year": 2021,
                "url": "https://example.com/reproducibility"
            },
            {
                "title": "Neural Architecture Search: A Survey",
                "abstract": "We survey recent work on neural architecture search, which automates the design of neural network architectures.",
                "authors": "Chen et al.",
                "year": 2021,
                "url": "https://example.com/nas-survey"
            },
            {
                "title": "Transformers for Natural Language Processing",
                "abstract": "A comprehensive overview of transformer architectures and their applications in natural language processing tasks.",
                "authors": "Lee et al.",
                "year": 2022,
                "url": "https://example.com/transformers-nlp"
            }
        ]
        
        if papers_file.exists():
            try:
                with open(papers_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    if isinstance(data, list):
                        self.papers = data
                    else:
                        self.papers = sample_papers
            except Exception as e:
                print(f"Error loading papers: {e}")
                self.papers = sample_papers
        else:
            # Create sample papers file
            os.makedirs("data", exist_ok=True)
            with open(papers_file, 'w', encoding='utf-8') as f:
                json.dump(sample_papers, f, indent=2)
            self.papers = sample_papers
    
    def _build_index(self):
        """Build FAISS index from paper embeddings"""
        if not self.papers:
            return
        
        if self.model is None:
            print("Model not available, using fallback search")
            return
        
        try:
            # Generate embeddings
            texts = [f"{p.get('title', '')} {p.get('abstract', '')}" for p in self.papers]
            self.embeddings = self.model.encode(texts, show_progress_bar=False)
            
            # Build FAISS index
            if FAISS_AVAILABLE:
                dimension = self.embeddings.shape[1]
                self.index = faiss.IndexFlatL2(dimension)
                self.index.add(self.embeddings.astype('float32'))
                print(f"FAISS index built with {len(self.papers)} papers")
            else:
                print("FAISS not available, using cosine similarity")
        except Exception as e:
            print(f"Error building index: {e}")
            self.index = None
    
    def search(self, query: str, k: int = 5) -> List[Dict]:
        """Search for similar papers"""
        if not self.papers:
            return []
        
        if self.model is None or self.embeddings is None:
            # Fallback: simple keyword matching
            return self._fallback_search(query, k)
        
        try:
            # Encode query
            query_embedding = self.model.encode([query], show_progress_bar=False)
            
            if FAISS_AVAILABLE and self.index is not None:
                # Search using FAISS
                distances, indices = self.index.search(query_embedding.astype('float32'), k)
                
                results = []
                for i, idx in enumerate(indices[0]):
                    if idx < len(self.papers):
                        paper = self.papers[idx].copy()
                        # Convert L2 distance to similarity score (higher is better)
                        score = 1 / (1 + distances[0][i])
                        paper['score'] = float(score)
                        results.append(paper)
                
                return results
            else:
                # Use cosine similarity
                from sklearn.metrics.pairwise import cosine_similarity
                similarities = cosine_similarity(query_embedding, self.embeddings)[0]
                top_indices = np.argsort(similarities)[::-1][:k]
                
                results = []
                for idx in top_indices:
                    paper = self.papers[idx].copy()
                    paper['score'] = float(similarities[idx])
                    results.append(paper)
                
                return results
        except Exception as e:
            print(f"Error during search: {e}")
            return self._fallback_search(query, k)
    
    def _fallback_search(self, query: str, k: int) -> List[Dict]:
        """Fallback search using keyword matching"""
        query_lower = query.lower()
        results = []
        
        for paper in self.papers:
            title = paper.get('title', '').lower()
            abstract = paper.get('abstract', '').lower()
            
            # Simple scoring based on keyword matches
            score = 0
            for word in query_lower.split():
                if word in title:
                    score += 2
                if word in abstract:
                    score += 1
            
            if score > 0:
                paper_copy = paper.copy()
                paper_copy['score'] = score / 10.0  # Normalize
                results.append(paper_copy)
        
        # Sort by score and return top k
        results.sort(key=lambda x: x['score'], reverse=True)
        return results[:k]
    
    def add_paper(self, paper: Dict):
        """Add a new paper to the index"""
        self.papers.append(paper)
        self._build_index()
