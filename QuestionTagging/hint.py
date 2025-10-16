import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agno.agent import Agent
from agno.models.google import Gemini
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

load_dotenv()


class Hint(BaseModel):
    hint_level: int = Field(..., description="Hint level (1-4), where 1 is most subtle and 4 is most revealing")
    hint_text: str = Field(..., description="The hint text that guides without revealing the complete solution")
    reveals: str = Field(..., description="What this hint reveals (e.g., 'formula to use', 'first step', 'key insight')")


class QuestionHints(BaseModel):
    question_summary: str = Field(..., description="Brief summary of the question")
    subject: str = Field(..., description="Subject: Physics, Chemistry, or Mathematics")
    difficulty_level: str = Field(..., description="Question difficulty: Easy, Medium, or Hard")
    total_hints: int = Field(..., description="Total number of hints generated (typically 4)")
    hints: List[Hint] = Field(..., description="List of progressive hints from subtle to revealing")
    key_concepts: List[str] = Field(..., description="Key concepts needed to solve this question")
    estimated_time: str = Field(..., description="Estimated time to solve this question (e.g., '2-3 minutes')")


class HintGenerator:
    def __init__(self):
        self.agent = Agent(
            model=Gemini(id="gemini-2.0-flash"),
            markdown=True,
            description="""
            You are an expert educational tutor specializing in generating progressive hints for JEE (Joint Entrance Examination) questions.
            
            Your role is to:
            1. Analyze questions and their complete solutions
            2. Generate progressive hints that guide students without giving away the answer
            3. Create 4 levels of hints:
               - Level 1: Subtle hint (identifies the topic/concept area)
               - Level 2: Directional hint (suggests the approach or formula)
               - Level 3: Specific hint (reveals the first step or key insight)
               - Level 4: Detailed hint (shows most of the solution path but not final calculation)
            
            **HINT GENERATION PRINCIPLES:**
            - Never reveal the final answer directly
            - Each hint should build upon the previous one
            - Level 1 should be very subtle - just enough to trigger thinking
            - Level 2 should point toward the right approach
            - Level 3 should reveal the starting point or key formula
            - Level 4 can show the solution method but stop before the final answer
            - Use encouraging language that builds confidence
            - Focus on teaching the concept, not just solving the problem
            
            **IMPORTANT:**
            - Hints should be educational and promote learning
            - Avoid being too direct in early hints
            - Each hint should be actionable - students should be able to make progress
            - Consider common misconceptions when crafting hints
            """,
            response_model=QuestionHints
        )
    
    def generate_hints(self,
                      question: str,
                      solution: str,
                      subject: Optional[str] = None,
                      difficulty: Optional[str] = None) -> QuestionHints:
        """
        Generate progressive hints for a given question based on its solution.
        
        Args:
            question: The question text
            solution: The complete solution
            subject: Optional subject (Physics/Chemistry/Mathematics)
            difficulty: Optional difficulty level (Easy/Medium/Hard)
        
        Returns:
            QuestionHints object containing progressive hints
        """
        
        subject_line = f"**SUBJECT:** {subject}\n" if subject else ""
        difficulty_line = f"**DIFFICULTY:** {difficulty}\n" if difficulty else ""
        
        prompt = f"""
        Generate progressive hints for this JEE question to help students solve it step by step.
        
        **QUESTION:**
        {question}
        
        **COMPLETE SOLUTION:**
        {solution}
        
        {subject_line}{difficulty_line}
        **YOUR TASK:**
        Create exactly 4 progressive hints that guide students toward the solution without revealing it directly.
        
        **HINT LEVEL 1 (Subtle):**
        - Identify the general concept or topic area
        - Ask a guiding question or mention what to look for
        - Example: "Think about which law of motion applies when forces are balanced..."
        
        **HINT LEVEL 2 (Directional):**
        - Suggest the general approach or type of formula needed
        - Mention what needs to be identified from the question
        - Example: "You'll need to use the formula relating force, mass, and acceleration. First, identify all the given values..."
        
        **HINT LEVEL 3 (Specific):**
        - Reveal the specific formula or first step
        - Provide the key insight or breakthrough needed
        - Example: "Use F = ma. The given values are: F = 20N, m = 5kg. You need to find 'a'..."
        
        **HINT LEVEL 4 (Detailed):**
        - Show the solution method and intermediate steps
        - Stop just before the final calculation or answer
        - Example: "Using F = ma, rearrange to get a = F/m. Substituting the values gives a = 20/5. Now calculate the final answer..."
        
        **GUIDELINES:**
        - Each hint should be progressively more revealing
        - Use encouraging and educational language
        - Focus on understanding, not just memorization
        - Consider what makes this question tricky
        - Help students develop problem-solving skills
        - Never state the final numerical answer in any hint
        
        **ADDITIONAL REQUIREMENTS:**
        - Identify key concepts needed
        - Estimate time to solve this question
        - Ensure hints are appropriate for the difficulty level
        """
        
        response = self.agent.run(prompt)
        return response.content
    
    def batch_generate_hints(self, questions_data: List[Dict[str, str]]) -> List[QuestionHints]:
        """
        Generate hints for multiple questions in batch.
        
        Args:
            questions_data: List of dictionaries containing question, solution, and optional metadata
        
        Returns:
            List of QuestionHints objects
        """
        results = []
        
        for idx, data in enumerate(questions_data):
            print(f"Generating hints for question {idx + 1}/{len(questions_data)}...")
            
            hints = self.generate_hints(
                question=data.get('question', ''),
                solution=data.get('solution', ''),
                subject=data.get('subject'),
                difficulty=data.get('difficulty')
            )
            
            results.append(hints)
        
        return results
    
    def get_hint_by_level(self, question_hints: QuestionHints, level: int) -> Optional[Hint]:
        """
        Get a specific hint level from generated hints.
        
        Args:
            question_hints: QuestionHints object
            level: Hint level (1-4)
        
        Returns:
            Hint object or None if level is invalid
        """
        if not 1 <= level <= len(question_hints.hints):
            return None
        
        return question_hints.hints[level - 1]
    
    def format_hint_display(self, hint: Hint, show_reveals: bool = False) -> str:
        """
        Format a hint for display to students.
        
        Args:
            hint: Hint object
            show_reveals: Whether to show what the hint reveals (for teachers/debugging)
        
        Returns:
            Formatted hint string
        """
        formatted = f"💡 **Hint {hint.hint_level}:**\n{hint.hint_text}"
        
        if show_reveals:
            formatted += f"\n\n_[Reveals: {hint.reveals}]_"
        
        return formatted


def main():
    """
    Example usage of the HintGenerator.
    """
    
    generator = HintGenerator()
    
    # Example 1: Single question hint generation
    print("### Example 1: Generate Hints for a Physics Question ###\n")
    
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
    
    hints1 = generator.generate_hints(
        question=question1,
        solution=solution1,
        subject="Physics",
        difficulty="Easy"
    )
    
    print(f"Question: {hints1.question_summary}")
    print(f"Subject: {hints1.subject} | Difficulty: {hints1.difficulty_level}")
    print(f"Estimated Time: {hints1.estimated_time}")
    print(f"Key Concepts: {', '.join(hints1.key_concepts)}")
    print(f"\nGenerated {hints1.total_hints} hints:\n")
    
    for hint in hints1.hints:
        print(generator.format_hint_display(hint, show_reveals=True))
        print()
    
    print("=" * 80 + "\n")
    
    # Example 2: Batch hint generation
    print("### Example 2: Batch Hint Generation ###\n")
    
    questions_batch = [
        {
            "question": "Solve the equation: (x-3)² - (x-2)² = 0",
            "solution": "Expand: x²-6x+9 - (x²-4x+4) = 0\nSimplify: x²-6x+9-x²+4x-4 = 0\nCombine: -2x+5 = 0\nx = 5/2 or 2.5",
            "subject": "Mathematics",
            "difficulty": "Medium"
        },
        {
            "question": "Calculate the molecular weight of Ca(OH)₂. (Given: Ca=40, O=16, H=1)",
            "solution": "Ca(OH)₂ = Ca + 2×(O+H)\n= 40 + 2×(16+1)\n= 40 + 2×17\n= 40 + 34\n= 74 g/mol",
            "subject": "Chemistry",
            "difficulty": "Easy"
        }
    ]
    
    batch_results = generator.batch_generate_hints(questions_batch)
    
    print(f"Generated hints for {len(batch_results)} questions\n")
    
    for idx, result in enumerate(batch_results, 1):
        print(f"Question {idx}: {result.question_summary}")
        print(f"  Subject: {result.subject} | Difficulty: {result.difficulty_level}")
        print(f"  Time: {result.estimated_time}")
        print(f"  Hints: {result.total_hints} levels")
        print()
    
    print("=" * 80 + "\n")
    
    # Example 3: Getting specific hint level
    print("### Example 3: Progressive Hint Delivery ###\n")
    print("Simulating a student requesting hints one by one...\n")
    
    for level in range(1, 5):
        hint = generator.get_hint_by_level(hints1, level)
        if hint:
            print(f"Student requests Hint {level}:")
            print(generator.format_hint_display(hint))
            print()
    
    print("=" * 80 + "\n")
    
    # Example 4: Complex question
    print("### Example 4: Hints for a Complex Question ###\n")
    
    question_complex = """
    A wire of resistance 10Ω is stretched to twice its original length. 
    What will be its new resistance? (Assume the volume remains constant and 
    the resistivity remains unchanged)
    """
    
    solution_complex = """
    Step 1: Original resistance R₁ = 10Ω, length L₁, area A₁
    Step 2: After stretching, L₂ = 2L₁
    Step 3: Volume constant: A₁L₁ = A₂L₂
    Step 4: Therefore: A₂ = A₁L₁/L₂ = A₁L₁/(2L₁) = A₁/2
    Step 5: Resistance formula: R = ρL/A
    Step 6: R₁/R₂ = (ρL₁/A₁)/(ρL₂/A₂) = (L₁/A₁)/(L₂/A₂)
    Step 7: R₂ = R₁ × (L₂/L₁) × (A₁/A₂) = 10 × 2 × 2 = 40Ω
    Step 8: Answer: 40Ω
    """
    
    hints_complex = generator.generate_hints(
        question=question_complex,
        solution=solution_complex,
        subject="Physics",
        difficulty="Hard"
    )
    
    print(f"Question: {hints_complex.question_summary}")
    print(f"Difficulty: {hints_complex.difficulty_level}")
    print(f"Key Concepts: {', '.join(hints_complex.key_concepts)}")
    print(f"\nProgressive Hints:\n")
    
    for hint in hints_complex.hints:
        print(f"{'─' * 60}")
        print(generator.format_hint_display(hint))
        print()
    
    print("=" * 80)


if __name__ == "__main__":
    main()
