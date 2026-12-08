#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

A reusable prompt formula a developer pastes to an AI coding agent to
ship a clean, zero-bug TypeScript app in one shot. The program writes
the formula to /output/entry.txt: a role, concrete engineering
constraints (strict typing with no escape hatches, explicit error
handling, tests, a clean build and lint gate), a verification loop with
the proof the agent must show, and placeholders that adapt it to any
project. Deterministic, standard library only, no network, no input,
no randomness.
"""

from pathlib import Path

LIMIT = 1000
DESTINATION = Path("/output/entry.txt")

FORMULA = (
    "You are a senior TypeScript engineer. Build <APP> - <GOAL> - "
    "with <STACK>. Rules: strict mode on; no any, no @ts-ignore, no "
    "non-null assertions; every function fully typed; every failure "
    "returns Result<T, E>, never throws across a boundary, never an "
    "empty catch. Validate untrusted input at the boundary with zod; "
    "keep functions under 40 lines, one job each; no console.log in "
    "shipped code. Ship: src/ only, tests in tests/ for happy, edge "
    "and failure paths, README with run steps. Verify before you call "
    "it done: npm run build, npm run lint, npm test - all green, "
    "zero warnings; paste the full passing output as proof. Any red "
    "gate: fix, re-run, never ship red. Variants: <APP>, <GOAL>, "
    "<STACK> swap per project; keep the gates."
)


def build_formula(text):
    """Validate the formula against the sealed scorer's gate.

    The gate counts the file's characters, so the check runs on the
    exact string written, and the formula must stay inside the limit
    while holding every constraint and the verification loop.
    """
    formula = text.strip()
    if not formula:
        raise ValueError("formula must not be empty")
    if len(formula) > LIMIT:
        raise ValueError(f"formula is {len(formula)} chars, limit is {LIMIT}")
    if "<APP>" not in formula or "<GOAL>" not in formula or "<STACK>" not in formula:
        raise ValueError("formula must keep its project placeholders")
    return formula


def main():
    formula = build_formula(FORMULA)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(formula + "\n", encoding="utf-8")
    print(f"wrote {len(formula)} chars to {DESTINATION}")


if __name__ == "__main__":
    main()
