from pydantic import BaseModel, Field
from typing import List

class Alternatives(BaseModel):
    A: str
    B: str
    C: str
    D: str
    # Removed E to match the standard Indian 4-option format

class SimulatedQuestion(BaseModel):
    question: str = Field(..., description="The exam question prompt")
    alternatives: Alternatives = Field(..., description="Answer choices A to D")
    correct_answer: str = Field(..., pattern="^[A-D]$", description="Correct answer letter (A, B, C, or D)")
    explanation: str = Field(..., description="Detailed step-by-step justification for the answer")

class SimulatedExamOutput(BaseModel):
    questions: List[SimulatedQuestion] = Field(..., description="List of generated practice questions")