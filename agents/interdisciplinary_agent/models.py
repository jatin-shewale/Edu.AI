from pydantic import BaseModel, Field

class Alternatives(BaseModel):
    A: str
    B: str
    C: str
    D: str
    # Removed 'E' to align with standard Indian competitive exams (JEE/NEET/CUET)

class InterdisciplinaryQuestion(BaseModel):
    question: str = Field(..., description="The case-based or conceptual question prompt")
    alternatives: Alternatives = Field(..., description="Answer choices A–D")
    correct_answer: str = Field(..., pattern="^[A-D]$", description="Letter of the correct answer (A, B, C, or D)")
    explanation: str = Field(..., description="Detailed explanation linking concepts from both subjects")