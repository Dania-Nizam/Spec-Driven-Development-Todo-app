---
name: qa-run-quality-gates
description: Executes quality gates to validate implementation against specifications, ensuring code quality, test coverage, and traceability.
agent: todo-spec-manager
---

# qa-run-quality-gates

## Purpose

Executes comprehensive quality gates to validate that implementation work meets specification requirements. This skill ensures code quality standards, test coverage thresholds, and traceability requirements are met before considering implementation complete.

## When to Use

Use this skill when:

- Implementation of tasks is complete and needs verification
- Preparing to commit or create a PR
- Verifying task completion against acceptance criteria
- Running CI/CD quality checks locally
- Validating code-to-spec traceability

## Inputs

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `feature_name` | string | Yes | The name of the feature directory under `specs/` |
| `gate_level` | string | No | `basic`, `standard`, or `strict` (default: `standard`) |
| `run_tests` | boolean | No | Execute test suite (default: true) |
| `check_coverage` | boolean | No | Verify test coverage thresholds (default: true) |
| `validate_traceability` | boolean | No | Verify code-to-spec traceability (default: true) |

## Step-by-Step Process

1. **Initialize Quality Gate Context**
   - Load feature specification and tasks from `specs/{feature_name}/`
   - Identify task files and their completion status
   - Check for corresponding test files

2. **Task Completion Verification**
   - For each task in `tasks.md`, verify:
     - Implementation file exists and contains code
     - Test file exists with test cases
     - Task acceptance criteria are addressed
   - Mark tasks as complete, partial, or missing

3. **Code Quality Gates**
   - **Syntax Validation**: Run Python syntax check (`python -m py_compile`)
   - **Linting**: Run linter (flake8/pylint) if configured
   - **Type Hints**: Verify type annotations are present (Phase-1 requirement)
   - **Documentation**: Check for docstrings on public functions

4. **Test Execution Gates**
   - Execute all tests for the feature
   - Record pass/fail status for each test
   - Identify flaky tests or failures

5. **Coverage Verification**
   - Calculate line/branch coverage
   - Compare against threshold based on gate level:
     - `basic`: 50% line coverage
     - `standard`: 70% line coverage, 50% branch
     - `strict`: 90% line coverage, 75% branch

6. **Traceability Validation**
   - Map each task to implementation code sections
   - Verify each acceptance criterion has corresponding tests
   - Identify gaps in coverage

7. **Generate Quality Report**
   - Compile all gate results
   - Determine overall pass/fail
   - Provide actionable recommendations

## Output

```json
{
  "feature": "string",
  "executed_at": "ISO-8601 timestamp",
  "gate_level": "string",
  "results": {
    "task_completion": {
      "status": "pass" | "fail",
      "total_tasks": number,
      "completed": number,
      "partial": number,
      "missing": number,
      "details": [
        {
          "task_id": "string",
          "status": "complete" | "partial" | "missing",
          "implementation_file": "string",
          "test_file": "string"
        }
      ]
    },
    "code_quality": {
      "status": "pass" | "fail",
      "syntax_valid": boolean,
      "linting_passed": boolean,
      "type_hints_present": boolean,
      "docs_complete": boolean,
      "issues": [
        {
          "severity": "error" | "warning",
          "file": "string",
          "line": number,
          "message": "string"
        }
      ]
    },
    "test_execution": {
      "status": "pass" | "fail",
      "tests_run": number,
      "tests_passed": number,
      "tests_failed": number,
      "tests_skipped": number,
      "failures": [
        {
          "test_id": "string",
          "file": "string",
          "line": number,
          "error": "string"
        }
      ]
    },
    "coverage": {
      "status": "pass" | "fail",
      "line_coverage": number,
      "branch_coverage": number,
      "threshold": number,
      "uncovered_lines": ["string"]
    },
    "traceability": {
      "status": "pass" | "fail",
      "acceptance_criteria_covered": number,
      "total_criteria": number,
      "uncovered_criteria": ["string"]
    }
  },
  "overall_status": "pass" | "fail",
  "quality_score": number,
  "recommendations": ["string"],
  "next_actions": ["string"]
}
```

## Gate Level Thresholds

| Gate | Line Coverage | Branch Coverage | Task Completion | Code Quality |
|------|---------------|-----------------|-----------------|--------------|
| `basic` | 50% | n/a | 80% | Warnings allowed |
| `standard` | 70% | 50% | 90% | No errors |
| `strict` | 90% | 75% | 100% | No warnings |

## Failure Handling

| Failure Mode | Handling |
|--------------|----------|
| Feature directory not found | Error: `Feature '{feature_name}' not found` |
| Implementation files missing | Fail: `Missing implementation files` |
| Test execution failures | Fail: `{n} test(s) failed` |
| Coverage below threshold | Fail: `Coverage {x}% below threshold {y}%` |
| Uncovered acceptance criteria | Fail: `{n} acceptance criteria have no tests` |
| Syntax errors | Fail: `Syntax error in {file}: {details}` |
| Missing type hints (Phase-1) | Fail: `Type hints required for all public functions` |

## Example Usage

```
qa-run-quality-gates feature_name="todo CRUD" gate_level="standard"
```

```json
{
  "feature": "todo CRUD",
  "executed_at": "2025-12-30T10:00:00Z",
  "gate_level": "standard",
  "results": {
    "task_completion": {
      "status": "pass",
      "total_tasks": 12,
      "completed": 11,
      "partial": 1,
      "missing": 0,
      "details": [...]
    },
    "code_quality": {
      "status": "pass",
      "syntax_valid": true,
      "linting_passed": true,
      "type_hints_present": true,
      "docs_complete": true,
      "issues": []
    },
    "test_execution": {
      "status": "pass",
      "tests_run": 24,
      "tests_passed": 24,
      "tests_failed": 0,
      "tests_skipped": 0,
      "failures": []
    },
    "coverage": {
      "status": "pass",
      "line_coverage": 78,
      "branch_coverage": 62,
      "threshold": 70,
      "uncovered_lines": ["src/todo/cli.py:45-48"]
    },
    "traceability": {
      "status": "pass",
      "acceptance_criteria_covered": 8,
      "total_criteria": 8,
      "uncovered_criteria": []
    }
  },
  "overall_status": "pass",
  "quality_score": 85,
  "recommendations": [
    "Consider adding tests for lines 45-48 in src/todo/cli.py"
  ],
  "next_actions": [
    "All quality gates passed - ready for commit",
    "Run 'sp.git.commit_pr' to create commit and PR"
  ]
}
```

## Quality Score Calculation

Quality score is a weighted average:
- Task Completion: 25%
- Code Quality: 20%
- Test Execution: 25%
- Coverage: 20%
- Traceability: 10%

Pass threshold: 70% at standard level

## Integration with CI/CD

This skill can be used in CI pipelines by setting:

```yaml
# .github/workflows/quality-gates.yml
- name: Run Quality Gates
  run: |
    claude --skill qa-run-quality-gates \
      --feature-name "${{ matrix.feature }}" \
      --gate-level "strict"
```
