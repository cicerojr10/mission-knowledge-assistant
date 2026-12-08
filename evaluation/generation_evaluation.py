
from dataclasses import dataclass

from app.services.generator import GenerationResult
from evaluation.models import EvaluationCase


@dataclass(frozen=True)
class GenerationEvaluationResult:
    generated_text: str
    generation_expected: bool
    has_text: bool
    passed: bool


def evaluate_generation_case(
    case: EvaluationCase,
    generation: GenerationResult,
) -> GenerationEvaluationResult:
    generation_expected = not case.expected_abstained

    has_text = bool(generation.text.strip())

    passed = (
        generation_expected
        and has_text
    )

    return GenerationEvaluationResult(
        generated_text=generation.text,
        generation_expected=generation_expected,
        has_text=has_text,
        passed=passed,
    )
