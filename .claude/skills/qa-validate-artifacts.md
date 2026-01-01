---
name: qa-validate-artifacts
description: Validates Spec-Driven Development artifacts for consistency, completeness, and traceability across the SDD lifecycle.
agent: todo-spec-manager
---

# qa-validate-artifacts

## Purpose

Validates that all SDD artifacts (spec.md, plan.md, tasks.md) are complete, consistent, and properly linked. This skill ensures traceability from user requirements through implementation tasks, catching gaps before development begins.

## When to Use

Use this skill when:

- A new feature specification is complete and needs validation before planning
- A plan is complete and needs verification before task breakdown
- Tasks need review to ensure testability and traceability
- Cross-artifact consistency needs verification
- Before entering the implementation phase

## Inputs

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `feature_name` | string | Yes | The name of the feature directory under `specs/` |
| `artifact_type` | string | No | Specific artifact to validate: `spec`, `plan`, `tasks`, or `all` (default: `all`) |
| `strict_mode` | boolean | No | If true, fail on minor issues (default: false) |

## Step-by-Step Process

1. **Locate Feature Directory**
   - Verify `specs/{feature_name}/` exists
   - Confirm directory structure matches expected SDD layout

2. **Validate Specification (spec.md)**
   - Check for required sections: Overview, User Stories, Acceptance Criteria, Constraints
   - Verify user stories map to acceptance criteria
   - Ensure constraints are explicit and testable
   - Confirm no placeholder text (`[TODO]`, `{{FIXME}}`, etc.)

3. **Validate Plan (plan.md)**
   - Verify plan exists if spec is complete
   - Check that each user story has corresponding implementation approach
   - Validate interfaces and API contracts are defined
   - Confirm architectural decisions are documented (ADR references)
   - Ensure non-functional requirements are addressed

4. **Validate Tasks (tasks.md)**
   - Verify tasks exist if plan is complete
   - Check that each plan item maps to at least one task
   - Confirm all tasks have unique IDs
   - Validate task descriptions include testable acceptance criteria
   - Ensure tasks reference specific plan sections

5. **Cross-Artifact Traceability Check**
   - Trace every user story through: spec → plan → tasks
   - Confirm no orphaned items (items without parent or children)
   - Verify task count is appropriate for scope

6. **Generate Validation Report**
   - Pass/Fail status for each artifact
   - Specific issues found with line numbers
   - Recommendations for fixes

## Output

```json
{
  "feature": "string",
  "validated_at": "ISO-8601 timestamp",
  "results": {
    "spec": {
      "status": "pass" | "fail" | "warning",
      "sections_present": ["string"],
      "sections_missing": ["string"],
      "issues": [
        {
          "type": "completeness" | "consistency" | "traceability",
          "line": number,
          "message": "string"
        }
      ]
    },
    "plan": {
      "status": "pass" | "fail" | "warning",
      "user_stories_covered": number,
      "user_stories_orphaned": number,
      "issues": []
    },
    "tasks": {
      "status": "pass" | "fail" | "warning",
      "total_tasks": number,
      "tasks_with_tests": number,
      "unlinked_tasks": number,
      "issues": []
    }
  },
  "cross_artifact_traceability": {
    "complete_stories": number,
    "partial_stories": number,
    "orphan_items": number
  },
  "overall_status": "pass" | "fail",
  "recommendations": ["string"]
}
```

## Failure Handling

| Failure Mode | Handling |
|--------------|----------|
| Feature directory not found | Error: `Feature '{feature_name}' not found in specs/` |
| Missing required artifact | Warning with option to continue; fail in strict mode |
| Placeholder text detected | Fail: `Remove all placeholder text before validation` |
| Cross-artifact gaps found | Fail: `Traceability incomplete: {details}` |
| Invalid YAML/JSON structure | Error: `Artifact parse error: {details}` |

## Example Usage

```
qa-validate-artifacts feature_name="todo CRUD" artifact_type="all"
```

```json
{
  "feature": "todo CRUD",
  "validated_at": "2025-12-30T10:00:00Z",
  "results": {
    "spec": {
      "status": "pass",
      "sections_present": ["Overview", "User Stories", "Acceptance Criteria", "Constraints"],
      "sections_missing": [],
      "issues": []
    },
    "plan": {
      "status": "pass",
      "user_stories_covered": 4,
      "user_stories_orphaned": 0,
      "issues": []
    },
    "tasks": {
      "status": "warning",
      "total_tasks": 12,
      "tasks_with_tests": 8,
      "unlinked_tasks": 2,
      "issues": [
        {
          "type": "traceability",
          "line": 45,
          "message": "Task TASK-007 has no corresponding plan item"
        }
      ]
    }
  },
  "cross_artifact_traceability": {
    "complete_stories": 4,
    "partial_stories": 0,
    "orphan_items": 2
  },
  "overall_status": "fail",
  "recommendations": [
    "Link TASK-007 to plan section 3.2 or remove it",
    "Add test cases for TASK-003, TASK-005, TASK-009, TASK-011"
  ]
}
```
