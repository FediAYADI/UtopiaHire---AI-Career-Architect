import os
import json
import random
from pathlib import Path
from typing import List, Dict, Optional

class InterviewQuestionGenerator:
    def __init__(self, model_path: str = None):
        """
        Initialize the Interview Question Generator.
        
        Args:
            model_path: Path to the directory containing question data
        """
        self.model_path = model_path or os.path.join(Path(__file__).parent, "models")
        self.questions = self._load_questions()
    
    def _load_questions(self) -> List[Dict]:
        """Load interview questions from the dataset"""
        questions_file = os.path.join(self.model_path, "interview_questions.json")
        
        # If questions file doesn't exist, create a basic one
        if not os.path.exists(questions_file):
            default_questions = [
                {"question": "Tell me about yourself and your experience.", "category": "General", "difficulty": "junior"},
                {"question": "What are your strengths and weaknesses?", "category": "General", "difficulty": "junior"},
                {"question": "Why do you want to work for our company?", "category": "Motivation", "difficulty": "mid"},
                {"question": "Describe a challenging project you worked on and how you handled it.", "category": "Experience", "difficulty": "mid"},
                {"question": "How do you handle conflict in the workplace?", "category": "Behavioral", "difficulty": "senior"},
                {"question": "Where do you see yourself in 5 years?", "category": "Career Goals", "difficulty": "junior"},
            ]
            os.makedirs(self.model_path, exist_ok=True)
            with open(questions_file, 'w', encoding='utf-8') as f:
                json.dump(default_questions, f, indent=2)
            return default_questions
        
        with open(questions_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def get_questions(
        self,
        position: str = "",
        industry: str = "",
        difficulty: str = "mid",
        num_questions: int = 5
    ) -> List[Dict]:
        """
        Get interview questions based on position, industry and difficulty
        
        Args:
            position: Job position (e.g., "Software Engineer")
            industry: Industry (e.g., "Technology")
            difficulty: Difficulty level (junior, mid, senior, executive)
            num_questions: Number of questions to return
            
        Returns:
            List of question dictionaries with 'question' and 'category' keys
        """
        if not self.questions:
            return []
            
        # Filter questions by difficulty if specified
        filtered = [q for q in self.questions 
                   if q.get('difficulty', 'mid').lower() == difficulty.lower()]
        
        # If no questions match the difficulty, use all questions
        if not filtered:
            filtered = self.questions
        
        # Randomly select questions
        selected = random.sample(filtered, min(num_questions, len(filtered)))
        
        return selected

# Singleton instance
question_generator = InterviewQuestionGenerator()
