from typing import Dict, List
import random


class AIFeatures:
    def __init__(self):
        pass
    
    def summarize_paper(self, text: str, max_length: int = 200) -> str:
        """Generate a summary of a research paper"""
        # In a real implementation, this would use a summarization model
        # For now, we'll provide a simple extractive summary
        
        sentences = text.split('.')
        if len(sentences) <= 3:
            return text
        
        # Simple extractive summary: take first and last sentences
        summary_sentences = sentences[:2] + sentences[-1:]
        summary = '. '.join([s.strip() for s in summary_sentences if s.strip()])
        
        # Truncate if too long
        if len(summary) > max_length:
            summary = summary[:max_length] + "..."
        
        return summary
    
    def calculate_reproducibility_score(self, metadata: Dict) -> float:
        """Calculate reproducibility score based on paper metadata"""
        score = 0.0
        
        # Weight different factors
        weights = {
            'has_code': 30.0,
            'has_data': 25.0,
            'has_methods': 25.0,
            'has_results': 20.0
        }
        
        for key, weight in weights.items():
            if metadata.get(key, False):
                score += weight
        
        return min(score, 100.0)
    
    def get_recommendations(self, interest_area: str, num_recommendations: int = 5) -> List[Dict]:
        """Get paper recommendations based on interest area"""
        # In a real implementation, this would use collaborative filtering or content-based filtering
        # For now, we'll return sample recommendations
        
        sample_recommendations = [
            {
                "title": f"Recent Advances in {interest_area}",
                "reason": f"Highly cited paper in {interest_area} matching your interests",
                "score": 0.95
            },
            {
                "title": f"Machine Learning Applications in {interest_area}",
                "reason": f"Novel approach combining ML with {interest_area}",
                "score": 0.88
            },
            {
                "title": f"Survey of {interest_area} Research",
                "reason": f"Comprehensive overview of current state in {interest_area}",
                "score": 0.82
            },
            {
                "title": f"Deep Learning for {interest_area}",
                "reason": f"State-of-the-art deep learning techniques in {interest_area}",
                "score": 0.79
            },
            {
                "title": f"Future Directions in {interest_area}",
                "reason": f"Forward-looking perspective on {interest_area} research",
                "score": 0.75
            }
        ]
        
        return sample_recommendations[:num_recommendations]
    
    def extract_keywords(self, text: str, num_keywords: int = 10) -> List[str]:
        """Extract keywords from text"""
        from collections import Counter
        
        # Simple keyword extraction (in production, use proper NLP libraries)
        words = text.lower().split()
        # Filter out common stop words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were'}
        keywords = [w for w in words if w not in stop_words and len(w) > 3]
        
        # Count frequency
        word_freq = Counter(keywords)
        
        return [word for word, _ in word_freq.most_common(num_keywords)]
    
    def detect_research_gaps(self, papers: List[Dict]) -> List[str]:
        """Detect research gaps from a collection of papers"""
        # Placeholder for research gap detection
        gaps = [
            "Limited studies on real-world applications",
            "Need for more comprehensive datasets",
            "Lack of comparative analysis with baseline methods",
            "Limited discussion on computational efficiency"
        ]
        return gaps[:3]  # Return top 3 gaps
