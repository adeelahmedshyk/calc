<!--
---
version_change: "0.0.0 -> 1.0.0"
modified_principles: []
added_sections:
  - "Core Principles"
  - "Development Workflow"
  - "Governance"
removed_sections: []
templates_updated:
  - "✅ .specify/templates/plan-template.md"
  - "✅ .specify/templates/spec-template.md"
  - "✅ .specify/templates/tasks-template.md"
follow_up_todos: []
---
-->
# Calculator Project Constitution

## Core Principles

### I. Correctness First
All calculations must be rigorously tested and produce accurate results. Mathematical operations should handle edge cases, including division by zero and invalid inputs, gracefully.

### II. Simplicity and Clarity
Code must be written to be as simple and clear as possible. Avoid premature optimization or complex design patterns where a simpler solution is sufficient. The goal is maintainability.

### III. Comprehensive Testing
Every feature, bug fix, or refactoring must be accompanied by a comprehensive suite of unit tests. Test-Driven Development (TDD) is strongly encouraged. Code coverage should be maintained at a high level.

## Development Workflow

All code changes must be submitted through a pull request (PR). PRs must be reviewed and approved by at least one other team member before being merged. All tests must pass in the CI/CD pipeline for a PR to be mergeable.

## Governance

This constitution is the supreme governing document for this project. All development practices and project decisions must be in alignment with its principles. Amendments to this constitution require a PR, discussion, and majority approval from the development team.

**Version**: 1.0.0 | **Ratified**: 2025-11-22 | **Last Amended**: 2025-11-22