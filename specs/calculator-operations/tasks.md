# Tasks: Calculator Core Operations

**Input**: Design documents from `specs/calculator-operations/`
**Prerequisites**: plan.md, spec.md

## Phase 1: Setup

**Purpose**: Create the file and directory structure for the calculator feature.

- [ ] T001 Create directory `src/calculator`.
- [ ] T002 Create file `src/calculator/__init__.py`.
- [ ] T003 [P] Create empty file `src/calculator/operations.py`.
- [ ] T004 [P] Create empty file `tests/test_operations.py`.

---

## Phase 2: User Story 1 - Add Two Numbers (Priority: P1)

**Goal**: Implement and test the `add` function.

### Tests for User Story 1
> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T005 [US1] Write failing unit tests for the `add` function in `tests/test_operations.py`. Include tests for positive, negative, zero, and decimal numbers.

### Implementation for User Story 1

- [ ] T006 [US1] Implement the `add` function in `src/calculator/operations.py` to pass the tests.

---

## Phase 3: User Story 2 - Subtract Two Numbers (Priority: P1)

**Goal**: Implement and test the `subtract` function.

### Tests for User Story 2
> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T007 [US2] Write failing unit tests for the `subtract` function in `tests/test_operations.py`.

### Implementation for User Story 2

- [ ] T008 [US2] Implement the `subtract` function in `src/calculator/operations.py` to pass the tests.

---

## Phase 4: User Story 3 - Multiply Two Numbers (Priority: P1)

**Goal**: Implement and test the `multiply` function.

### Tests for User Story 3
> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T009 [US3] Write failing unit tests for the `multiply` function in `tests/test_operations.py`.

### Implementation for User Story 3

- [ ] T010 [US3] Implement the `multiply` function in `src/calculator/operations.py` to pass the tests.

---

## Phase 5: User Story 4 - Divide Two Numbers (Priority: P2)

**Goal**: Implement and test the `divide` function.

### Tests for User Story 4
> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T011 [US4] Write failing unit tests for the `divide` function in `tests/test_operations.py`.

### Implementation for User Story 4

- [ ] T012 [US4] Implement the `divide` function in `src/calculator/operations.py` to pass the tests.

---

## Phase 6: User Story 5 - Handle Division by Zero (Priority: P1)

**Goal**: Ensure the `divide` function gracefully handles attempts to divide by zero.

### Tests for User Story 5
> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T016 [US5] Write failing unit test for `divide` function to raise `ZeroDivisionError` when dividing by zero in `tests/test_operations.py`.

### Implementation for User Story 5

- [ ] T017 [US5] Modify `divide` function in `src/calculator/operations.py` to raise `ZeroDivisionError` when dividing by zero.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Finalize the feature by adding documentation and running checks.

- [ ] T013 [P] Add docstrings and Python 3.12+ type hints to all functions in `src/calculator/operations.py`.
- [ ] T014 Run `mypy src/calculator` to ensure static type checking passes.
- [ ] T015 Run `pytest --cov=src/calculator` to ensure 100% test coverage is achieved.
