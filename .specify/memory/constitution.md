<!--
Sync Impact Report:
- Version change: 1.0.0 → 1.1.0
- Added sections:
  - Core Principles: V. Type-Aware TDD
- Templates requiring updates:
  - ✅ /Users/alex/dev/wmonkey/.specify/templates/plan-template.md
  - ✅ /Users/alex/dev/wmonkey/.specify/templates/spec-template.md
  - ✅ /Users/alex/dev/wmonkey/.specify/templates/tasks-template.md
-->
# WMonkey Constitution

## Core Principles

### I. Library-First
Every feature starts as a standalone library. Libraries must be self-contained, independently testable, and documented with a clear purpose.

### II. CLI Interface
Every library must expose its functionality via a command-line interface (CLI). The CLI must follow a text-based protocol: standard input and arguments for input, standard output for results, and standard error for errors. It should support both JSON and human-readable output formats.

### III. Test-First (NON-NEGOTIABLE)
Test-Driven Development (TDD) is mandatory. Tests must be written and approved by the user before implementation begins. The Red-Green-Refactor cycle is strictly enforced.

### IV. Integration Testing
Integration tests are required for new library contracts, changes to existing contracts, inter-service communication, and shared schemas.

### V. Type-Aware TDD
Best practice for type-aware test-driven software development is a core principle. All code should be developed with type safety in mind, and tests should be written to enforce type contracts.

## Development Workflow

All development must follow the principles outlined in this constitution. Code reviews are required for all changes, and reviewers must verify compliance with the constitution.

## Governance

This constitution supersedes all other practices. Amendments require documentation, approval, and a migration plan.

**Version**: 1.1.0 | **Ratified**: 2025-10-03 | **Last Amended**: 2025-10-03
