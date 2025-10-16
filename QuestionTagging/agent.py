import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

load_dotenv()

MISTAKE_PATTERNS = {
    1: {
        "category": "Misread Quest",
        "description": "Rush, miss keys",
        "impact": "High",
        "prevention": "Read 2x, highlight"
    },
    2: {
        "category": "Calc Errors",
        "description": "Arith mistakes",
        "impact": "Med-High",
        "prevention": "Write steps"
    },
    3: {
        "category": "Time Mgmt",
        "description": "Too much time",
        "impact": "High",
        "prevention": "Set limits"
    },
    4: {
        "category": "Incomplete",
        "description": "Leave midway",
        "impact": "Medium",
        "prevention": "Show all work"
    },
    5: {
        "category": "Units & Sig",
        "description": "Wrong units",
        "impact": "Medium",
        "prevention": "Check units"
    },
    6: {
        "category": "Random Guess",
        "description": "Blind guessing",
        "impact": "High",
        "prevention": "Use elimination"
    },
    7: {
        "category": "Exam Anxiety",
        "description": "Stress panic",
        "impact": "Very High",
        "prevention": "Stay calm"
    },
    8: {
        "category": "Algebra Err",
        "description": "Sign mistakes",
        "impact": "Medium",
        "prevention": "Check signs"
    },
    9: {
        "category": "No Verify",
        "description": "Skip checking",
        "impact": "Medium",
        "prevention": "Double check"
    },
    10: {
        "category": "Pattern Assume",
        "description": "Preconceptions",
        "impact": "Medium",
        "prevention": "Read fresh"
    }
}


class ProbableMistake(BaseModel):
    pattern_id: int = Field(..., description="ID of the mistake pattern (1-10)")
    pattern_category: str = Field(..., description="Category of the mistake")
    likelihood: str = Field(..., description="Likelihood of this mistake: High, Medium, or Low")
    why_probable: str = Field(..., description="Why students are likely to make this mistake on this question")
    typical_error: str = Field(..., description="What the typical error would look like")


class QuestionMistakeTagging(BaseModel):
    question_summary: str = Field(..., description="Brief summary of the question type and topic")
    subject: str = Field(..., description="Subject: Physics, Chemistry, or Mathematics")
    difficulty_level: str = Field(..., description="Question difficulty: Easy, Medium, or Hard")
    probable_mistakes: List[ProbableMistake] = Field(..., description="List of probable mistake patterns for this question")
    most_common_mistake: int = Field(..., description="The most likely mistake pattern ID students will make")
    solution_steps_count: int = Field(..., description="Number of steps required in the solution")
    concepts_required: List[str] = Field(..., description="List of concepts needed to solve this question")


class QuestionMistakeTagger:
    def __init__(self):
        self.agent = Agent(
            model=Groq(id="llama-3.3-70b-versatile"),
            markdown=True,
            description="""
            You are an expert educational analyst specializing in predicting common student mistakes in JEE (Joint Entrance Examination) questions.
            
            Your role is to:
            1. Analyze questions and their solutions
            2. Predict which mistake patterns students are LIKELY to make
            3. Tag questions with probable mistake pattern IDs
            4. Explain why each mistake is probable for this specific question
            
            You have 10 common mistake patterns to consider:
            1. Misread Quest - Rushing and missing key information/keywords
            2. Calc Errors - Arithmetic and calculation mistakes
            3. Time Mgmt - Spending too much time on difficult questions
            4. Incomplete - Leaving solutions incomplete or midway
            5. Units & Sig - Wrong units or significant figures
            6. Random Guess - Blind guessing without proper elimination
            7. Exam Anxiety - Stress-induced panic errors
            8. Algebra Err - Sign mistakes in algebraic manipulations
            9. No Verify - Skipping verification of answers
            10. Pattern Assume - Making assumptions based on preconceptions
            
            Focus on PREDICTING probable mistakes based on question characteristics, not analyzing actual student responses.
            """,
            response_model=QuestionMistakeTagging
        )
        
        self.mistake_patterns = MISTAKE_PATTERNS
    
    def tag_question(self, 
                    question: str,
                    solution: str,
                    subject: Optional[str] = None) -> QuestionMistakeTagging:
        
        # Build subject line separately to avoid f-string backslash issue
        subject_line = f"**SUBJECT:** {subject}\n" if subject else ""
        
        prompt = f"""
        Analyze this JEE question and its solution to identify PROBABLE mistake patterns that students are LIKELY to make.
        
        **QUESTION:**
        {question}
        
        **SOLUTION:**
        {solution}
        
        {subject_line}
        **AVAILABLE MISTAKE PATTERNS:**
        {self._format_mistake_patterns()}
        
        **YOUR TASK:**
        Predict which mistake patterns students are LIKELY to make when attempting this question.
        
        For EACH probable mistake pattern:
        1. Identify the pattern ID (1-10)
        2. Assess the likelihood (High/Medium/Low) of students making this mistake
        3. Explain WHY this mistake is probable for THIS specific question
        4. Describe what the typical error would look like
        
        **ANALYSIS CONSIDERATIONS:**
        - Question complexity and length
        - Number of steps in the solution
        - Presence of tricky wording or hidden information
        - Calculation requirements (simple vs complex)
        - Units and conversions involved
        - Algebraic manipulations needed
        - Time pressure factors
        - Common misconceptions related to the topic
        - Whether answer verification is easy or difficult
        
        **IMPORTANT:**
        - Only tag patterns that are ACTUALLY probable for this question
        - Not every question will have all 10 patterns - be selective
        - Provide specific reasoning tied to question characteristics
        - Consider JEE exam conditions (time pressure, anxiety, etc.)
        - Identify the MOST COMMON mistake students typically make on this type of question
        """
        response = self.agent.run(prompt)
        return response.content
    
    def batch_tag_questions(self, questions_data: List[Dict[str, str]]) -> List[QuestionMistakeTagging]:
        results = []
        
        for idx, data in enumerate(questions_data):
            print(f"Tagging question {idx + 1}/{len(questions_data)}...")
            
            tagging = self.tag_question(
                question=data.get('question', ''),
                solution=data.get('solution', ''),
                subject=data.get('subject')
            )
            
            results.append(tagging)
        
        return results
    
    def _format_mistake_patterns(self) -> str:
        formatted = []
        for pattern_id, pattern_data in self.mistake_patterns.items():
            formatted.append(
                f"{pattern_id}. {pattern_data['category']}: {pattern_data['description']} "
                f"(Impact: {pattern_data['impact']}, Prevention: {pattern_data['prevention']})"
            )
        return "\n".join(formatted)

def main():
    
    tagger = QuestionMistakeTagger()
    
    
    
    question1 = """
    A particle moves in a circular path with constant speed v = 10 m/s. 
    The radius of the circle is 5m. Find the centripetal acceleration.
    (Use π = 3.14)
    """
    
    solution1 = """
    Step 1: Identify given values - v = 10 m/s, r = 5m
    Step 2: Use formula for centripetal acceleration: a = v²/r
    Step 3: Substitute values: a = (10)²/5 = 100/5 = 20 m/s²
    Step 4: Answer: 20 m/s²
    """
    
    tagging1 = tagger.tag_question(
        question=question1,
        solution=solution1,
        subject="Physics"
    )
    
    print(f"Question Summary: {tagging1.question_summary}")
    print(f"Subject: {tagging1.subject}")
    print(f"Difficulty: {tagging1.difficulty_level}")
    print(f"Solution Steps: {tagging1.solution_steps_count}")
    print(f"Concepts: {', '.join(tagging1.concepts_required)}")
    print(f"\nMost Common Mistake: Pattern {tagging1.most_common_mistake} ({MISTAKE_PATTERNS[tagging1.most_common_mistake]['category']})")
    print(f"\nProbable Mistakes:")
    for mistake in tagging1.probable_mistakes:
        print(f"\n  Pattern {mistake.pattern_id}: {mistake.pattern_category}")
        print(f"    Likelihood: {mistake.likelihood}")
        print(f"    Why Probable: {mistake.why_probable}")
        print(f"    Typical Error: {mistake.typical_error}")
    
    print("\n" + "=" * 80 + "\n")
    
    # Example 2: Batch tagging
    print("### Example 2: Batch Question Tagging ###\n")
    
    questions_batch = [
        {
            "question": "Solve the equation: (x-3)² - (x-2)² = 0",
            "solution": "Expand: x²-6x+9 - (x²-4x+4) = 0\nSimplify: x²-6x+9-x²+4x-4 = 0\nCombine: -2x+5 = 0\nx = 5/2 or 2.5",
            "subject": "Mathematics"
        },
        {
            "question": "Calculate the molecular weight of Ca(OH)₂. (Given: Ca=40, O=16, H=1)",
            "solution": "Ca(OH)₂ = Ca + 2×(O+H)\n= 40 + 2×(16+1)\n= 40 + 2×17\n= 40 + 34\n= 74 g/mol",
            "subject": "Chemistry"
        },
        {
            "question": "A ball is thrown vertically upward with initial velocity 30 m/s. Calculate the maximum height reached. (g = 10 m/s²)",
            "solution": "At maximum height, v = 0\nUsing v² = u² - 2gh\n0 = (30)² - 2(10)h\n0 = 900 - 20h\n20h = 900\nh = 45 m",
            "subject": "Physics"
        }
    ]
    
    batch_results = tagger.batch_tag_questions(questions_batch)
    
    print(f"Tagged {len(batch_results)} questions\n")
    
    for idx, result in enumerate(batch_results, 1):
        print(f"Question {idx}: {result.question_summary}")
        print(f"  Subject: {result.subject}, Difficulty: {result.difficulty_level}")
        print(f"  Probable Mistakes: {[f'P{m.pattern_id}' for m in result.probable_mistakes]}")
        print(f"  Most Common: Pattern {result.most_common_mistake}")
        print()
    
    print("=" * 80 + "\n")
    

if __name__ == "__main__":
    main()