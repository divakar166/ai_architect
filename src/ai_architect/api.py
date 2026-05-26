import json
import logging
import os
import re
import uuid

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from ai_architect.models import (
    ClarifyQuestion,
    ClarifyDecision,
    ClarifyRequest,
    ClarifyResponse,
    GenerateRequest,
    GenerateResponse,
)

from dotenv import load_dotenv
load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="AI Architect API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def extract_json(raw: str) -> dict | None:
    text = re.sub(r"```(?:json)?\s*", "", raw.strip())
    text = re.sub(r"```", "", text)
    start = next((i for i, c in enumerate(text) if c == "{"), None)
    if start is None:
        return None
    depth = end = 0
    for i in range(start, len(text)):
        if text[i] == "{": depth += 1
        elif text[i] == "}": depth -= 1
        if depth == 0: end = i; break
    json_str = re.sub(r",\s*([}\]])", r"\1", text[start:end+1])
    try:
        return json.loads(json_str)
    except Exception:
        try:
            return json.loads(json_str.replace("'", '"'))
        except Exception:
            return None


def parse_clarify_decision(raw: str) -> ClarifyDecision:
    data = extract_json(raw)
    if not data:
        logger.warning("Could not extract JSON from clarifier output, skipping clarification")
        return ClarifyDecision(needs_clarification=False, questions=[])

    questions = []
    for q in data.get("questions", []):
        if not isinstance(q, dict):
            continue
        try:
            questions.append(ClarifyQuestion(
                id=q.get("id", f"q{len(questions)+1}"),
                label=q.get("label", q.get("id", "Question")),
                question=q.get("question", ""),
                hint=q.get("hint", ""),
                options=q.get("options", []),
                allow_custom=q.get("allow_custom", True),
            ))
        except Exception as e:
            logger.warning("Skipping malformed question: %s", e)

    return ClarifyDecision(
        needs_clarification=data.get("needs_clarification", False),
        questions=questions,
    )


def build_clarification_context(questions: list[dict], answers: dict[str, str]) -> str:
    if not questions or not answers:
        return "No clarification was needed — proceed with the idea as stated."
    lines = []
    for q in questions:
        qid = q.get("id", "")
        ans = answers.get(qid, "Not answered")
        lines.append(f"Q: {q.get('question', '')}\nA: {ans}")
    return "\n\n".join(lines)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/clarify", response_model=ClarifyResponse)
def clarify(req: ClarifyRequest):
    """
    Run ClarifierCrew on the product idea.
    Returns needs_clarification + questions list (may be empty).
    """
    from ai_architect.crew import ClarifierCrew

    logger.info("Running clarifier for idea: %s", req.product_idea[:80])

    try:
        result = ClarifierCrew().crew().kickoff(
            inputs={"product_idea": req.product_idea}
        )
    except Exception as e:
        logger.error("ClarifierCrew failed: %s", e)
        raise HTTPException(status_code=500, detail=f"Clarifier error: {e}")

    decision = ClarifyDecision.model_validate(
        result.pydantic.model_dump()
    )

    logger.info(
        "Clarifier result: needs_clarification=%s, questions=%d",
        decision.needs_clarification,
        len(decision.questions),
    )

    return ClarifyResponse(
        needs_clarification=decision.needs_clarification,
        questions=decision.questions,
    )


@app.post("/generate", response_model=GenerateResponse)
def generate(req: GenerateRequest):
    """
    Run AiArchitect crew with product_idea + clarification_context.
    Returns requirements doc and architecture doc.
    """
    from ai_architect.crew import AiArchitect

    clarification_context = build_clarification_context(req.questions, req.answers)

    output_dir = os.path.join(os.getcwd(), "outputs", str(uuid.uuid4()))
    os.makedirs(os.path.join(output_dir, "requirements"), exist_ok=True)
    os.makedirs(os.path.join(output_dir, "backend"), exist_ok=True)

    inputs = {
        "product_idea": req.product_idea,
        "clarification_context": clarification_context,
        "output_dir": output_dir,
    }

    logger.info("Running AiArchitect for idea: %s", req.product_idea[:80])
    logger.info("Clarification context: %s", clarification_context[:200])

    try:
        crew_instance = AiArchitect()
        crew_obj = crew_instance.crew()
        result = crew_obj.kickoff(inputs=inputs)
    except Exception as e:
        logger.error("AiArchitect failed: %s", e)
        raise HTTPException(status_code=500, detail=f"Architect error: {e}")
    
    logger.info(f"AiArchitect completed. {type(result)}\n {result}")

    # Extract per-task outputs
    requirements_output = ""
    architecture_output = ""

    try:
        for task in crew_obj.tasks:
            if not (hasattr(task, "output") and task.output):
                continue
            raw = getattr(task.output, "raw", None) or str(task.output)
            agent_role = str(getattr(task.agent, "role", "")).lower()
            task_name  = str(getattr(task,       "name", "")).lower()

            if "requirement" in agent_role or "analyst" in agent_role \
               or "analyze" in task_name or "requirement" in task_name:
                requirements_output = raw
            elif "architect" in agent_role or "backend" in task_name \
                 or "design" in task_name:
                architecture_output = raw
    except Exception as e:
        logger.warning("Could not split task outputs: %s", e)

    # Fallback: use final result for architecture if we couldn't split
    if not architecture_output:
        architecture_output = getattr(result, "raw", None) or str(result)

    logger.info(
        "Generation complete. req_len=%d arch_len=%d",
        len(requirements_output),
        len(architecture_output),
    )

    return GenerateResponse(
        requirements=requirements_output,
        architecture=architecture_output,
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)