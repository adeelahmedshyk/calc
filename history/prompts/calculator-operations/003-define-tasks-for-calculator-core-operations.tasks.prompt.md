---
id: 003
title: Define Tasks for Calculator Core Operations
stage: tasks
date: 2025-11-22
surface: agent
model: gemini
feature: calculator-operations
branch: main
user: {{USER}}
command: /sp.tasks
labels: ["tasks", "calculator"]
links:
  spec: specs/calculator-operations/spec.md
  plan: specs/calculator-operations/plan.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/calculator-operations/tasks.md
tests:
  null
---

## Prompt

- Add two numbers (positive, negative, zero, decimals)
- Subtract two numbers (all combinations)
- Multiply two numbers (including edge cases)
- Divide two numbers (we'll handle division by zero later)

Acceptance criteria:
- All operations work with whole numbers and decimals
- All operations return correct results
- All operations have full test coverage
- All functions use Python 3.12+ type hints
- All functions have clear docstrings

Success metrics:
- 100% test coverage for all operations
- Type checking passes with mypy
- Code follows our constitution rules

## Response snapshot

I have broken down the work for the calculator feature into a detailed task list, which can be found at `specs/calculator-operations/tasks.md`.

The task list is divided into the following phases:
1.  **Setup**: Creating the necessary files and directories.
2.  **User Stories**: Implementing each of the four operations (add, subtract, multiply, divide) using a test-first approach.
3.  **Polish**: Adding documentation, type hints, and running final checks for test coverage and type safety.

## Outcome

- ✅ Impact: High. Provides a clear, step-by-step guide for implementing the feature.
- 🧪 Tests: None.
- 📁 Files: 
  - specs/calculator-operations/tasks.md
- 🔁 Next prompts: /sp.implement
- 🧠 Reflection: The task breakdown directly follows the user stories and the plan, ensuring a structured and test-driven implementation.

## Evaluation notes (flywheel)

- Failure modes observed: None.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
