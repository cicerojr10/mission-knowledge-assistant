
from dataclasses import replace

import pytest

from app.services.generator import GenerationResult
from evaluation.generation_evaluation import (
    evaluate_generation_case,
)
from evaluation.models import (
    EvaluationCase,
    EvaluationCategory,
)


@pytest.fixture
def answerable_case():
    return EvaluationCase(
        id="generation-001",
        category=EvaluationCategory.ANSWERABLE,
        owner_key="primary",
        question="What manages database migrations?",
        expected_abstained=False,
        expected_document_keys=("database-migrations",),
        forbidden_document_keys=(),
        reference_answer="Alembic manages database migrations.",
    )


@pytest.mark.parametrize(
    "text",
    [
        "The project uses Alembic for migrations.",
        "The project uses Kubernetes for migrations.",
    ],
)
def test_generation_accepts_non_empty_output(
    answerable_case,
    text,
):
    result = evaluate_generation_case(
        case=answerable_case,
        generation=GenerationResult(text=text),
    )

    assert result.generated_text == text
    assert result.generation_expected is True
    assert result.has_text is True
    assert result.passed is True


@pytest.mark.parametrize(
    "text",
    [
        "",
        "   ",
        "\n\t",
    ],
)
def test_generation_rejects_empty_output(
    answerable_case,
    text,
):
    result = evaluate_generation_case(
        case=answerable_case,
        generation=GenerationResult(text=text),
    )

    assert result.generation_expected is True
    assert result.has_text is False
    assert result.passed is False


def test_generation_rejects_unexpected_answer(
    answerable_case,
):
    case = replace(
        answerable_case,
        category=EvaluationCategory.UNANSWERABLE,
        expected_abstained=True,
        expected_document_keys=(),
        reference_answer=None,
    )

    result = evaluate_generation_case(
        case=case,
        generation=GenerationResult(
            text="An unsupported answer."
        ),
    )

    assert result.generation_expected is False
    assert result.has_text is True
    assert result.passed is False
