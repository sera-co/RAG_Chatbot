"""Tools for StudyMate AI: a study planning assistant."""

import ast
import math
import operator
from datetime import date

from langchain_core.tools import tool

_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.Mod: operator.mod,
}


def _eval(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
        left, right = _eval(node.left), _eval(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("that power is too large")
        return _OPS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_eval(node.operand))
    raise ValueError("only numbers and + - * / ** % are allowed")


@tool
def calculator(expression: str) -> str:
    """Calculate a maths expression such as '12 * (3 + 4)'."""
    try:
        return str(_eval(ast.parse(expression, mode="eval").body))
    except Exception as e:
        return f"Could not calculate: {e}"


@tool
def today() -> str:
    """Return today's date in YYYY-MM-DD format."""
    return date.today().isoformat()


@tool
def days_until(exam_date: str) -> str:
    """Calculate how many days remain until an exam. Input must be YYYY-MM-DD."""
    try:
        exam = date.fromisoformat(exam_date)
        difference = (exam - date.today()).days

        if difference > 0:
            return f"Your exam is in {difference} days."
        if difference == 0:
            return "Your exam is today!"
        return f"Your exam date was {abs(difference)} days ago."

    except ValueError:
        return "Invalid date. Please enter the exam date in YYYY-MM-DD format."


@tool
def split_study_hours(total_hours: float, subjects: str) -> str:
    """Divide total available study hours equally among comma-separated subjects."""
    try:
        if not math.isfinite(total_hours) or total_hours <= 0:
            return "Please enter a study time greater than zero."

        subject_list = [subject.strip() for subject in subjects.split(",") if subject.strip()]

        if not subject_list:
            return "Please provide at least one subject."

        hours_per_subject = total_hours / len(subject_list)

        result = [
            f"Total study time: {total_hours:g} hours",
            f"Number of subjects: {len(subject_list)}",
            "Equal study-time allocation:",
        ]

        for subject in subject_list:
            result.append(f"- {subject}: {hours_per_subject:.2f} hours")

        return "\n".join(result)

    except (TypeError, ValueError):
        return "Please provide a valid number of study hours and subject names."


TOOLS = [calculator, today, days_until, split_study_hours]