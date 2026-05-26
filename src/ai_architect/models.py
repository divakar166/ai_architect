from pydantic import BaseModel

class ClarifyQuestion(BaseModel):
    id: str
    label: str
    question: str
    hint: str
    options: list[str]
    allow_custom: bool = True


class ClarifyDecision(BaseModel):
    needs_clarification: bool
    questions: list[ClarifyQuestion]


class ClarifyRequest(BaseModel):
    product_idea: str


class ClarifyResponse(BaseModel):
    needs_clarification: bool
    questions: list[ClarifyQuestion]


class GenerateRequest(BaseModel):
    product_idea: str
    answers: dict[str, str]
    questions: list[dict]


class GenerateResponse(BaseModel):
    requirements: str
    architecture: str