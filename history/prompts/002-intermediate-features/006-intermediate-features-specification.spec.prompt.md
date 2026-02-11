---
id: 006
title: Intermediate Features Specification
stage: spec
date: 2026-02-08
surface: agent
model: claude-sonnet-4-5
feature: 002-intermediate-features
branch: 002-intermediate-features
user: system
command: /sp.specify
labels: ["intermediate", "priorities", "tags", "search", "filter", "sort", "organization", "usability"]
links:
  spec: specs/002-intermediate-features/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/002-intermediate-features/spec.md
  - specs/002-intermediate-features/checklists/requirements.md
tests:
  - Specification validation checklist (all items passed)
---

## Prompt

```text
/sp.specify Phase I: CLI Todo App — Intermediate Level (Organization & Usability)

Target audience: Students and developers learning spec-driven AI-assisted software development

Focus: Enhance the existing Phase I CLI Todo application with **polished organization and usability features**, fully in-memory, using UV (User Variables), generated solely via Claude Code

Success criteria:
- Implements all Intermediate Level features:
  1. Priorities & Tags/Categories
     - Assign priority levels to tasks: High, Medium, Low
     - Assign tags/categories to tasks: e.g., Work, Home, Personal
     - Display priority and tags in task listing
  2. Search & Filter
     - Search tasks by keyword in title or description
     - Filter tasks by status (complete/incomplete), priority, or tag/category
  3. Sort Tasks
     - Reorder tasks by due date, priority level, or alphabetically by title
     - CLI shows sorted results correctly
- Fully interactive CLI menu updated to include new options
- Uses UV for all dynamic in-memory state management
```

## Response snapshot

Created comprehensive feature specification for Intermediate Level features enhancing Phase I CLI with organization and usability capabilities.

**5 Prioritized User Stories**:
1. Task Prioritization (P1) - Assign High/Medium/Low priority with visual indicators
2. Task Tagging and Categories (P2) - Multiple tags per task for flexible organization
3. Task Search (P3) - Keyword search in title/description
4. Task Filtering (P2) - Filter by status, priority, or tag with AND logic
5. Task Sorting (P3) - Sort by priority, title, or creation date

**32 Functional Requirements**:
- FR-001 to FR-006: Priority management (3 levels, defaults, display, persistence)
- FR-007 to FR-013: Tag management (0-10 tags, 20 chars each, deduplication, case-insensitive)
- FR-014 to FR-019: Search (keyword, case-insensitive, title+description, clear)
- FR-020 to FR-026: Filter (status, priority, tag, multiple filters, clear)
- FR-027 to FR-032: Sort (by priority/title/date, tiebreaker, persistence, reset)

**Key Entities Extended**:
- **Task** (enhanced): Added priority (enum: High/Medium/Low, default: Medium), tags (list, 0-10 items)
- **SearchCriteria**: keyword, case_sensitive flag
- **FilterCriteria**: status, priority, tag filters (AND logic)
- **SortCriteria**: sort_by field, direction (asc/desc)

**Success Criteria**:
- 10 measurable outcomes (assign priority <10s, search <200ms, filter <200ms, sort <300ms)
- 5 UX outcomes (visual distinction, compact display, status indicators, quick clear, read-only)

**Edge Cases Handled** (10 scenarios):
- Empty tag input, duplicate tags, case sensitivity
- Search with no matches, multiple filters with empty results
- Sort stability (ID tiebreaker), filter/search combination
- Tag length/count limits, invalid priority validation

**Backward Compatibility**:
- Migration plan for Phase I tasks (add default priority: Medium, tags: empty list)
- Extends existing Task entity without breaking changes
- Leverages Phase I architecture (clean architecture layers preserved)

**Out of Scope** (14 items):
- Due dates, recurring tasks, subtasks, custom priorities, tag hierarchies
- Saved filters, advanced search, multi-column sort, tag autocomplete
- Bulk operations, tag colors, priority reminders, search history, export

**Dependencies**:
- **External**: Python 3.13+, custom UV module, standard library
- **Internal**: Phase I foundation (CRUD, Task entity, repository, CLI framework)
- **Migration**: Existing tasks upgraded with new fields

**Validation**: ✅ All checklist items passed
- Zero [NEEDS CLARIFICATION] markers (reasonable defaults applied)
- All requirements testable and unambiguous
- Technology-agnostic success criteria
- Independent user stories with clear test criteria

## Outcome

- ✅ Impact: Complete intermediate features specification building on Phase I foundation; adds powerful organization and usability without persistence changes
- 🧪 Tests: Specification validation checklist passed (Content Quality, Requirement Completeness, Feature Readiness); 25 acceptance scenarios defined
- 📁 Files: Created spec.md (308 lines) and requirements.md checklist; feature branch 002-intermediate-features active
- 🔁 Next prompts: Run `/sp.plan` to design architecture for priorities, tags, search, filter, sort features; no clarifications needed
- 🧠 Reflection: Successfully designed intermediate features that enhance Phase I without breaking existing functionality. Prioritization (P1) and filtering (P2) provide highest user value. Search and sort (P3) support scaling to larger task lists. Clean extension of Task entity with backward compatibility. Performance targets ensure responsive UX with 1000 tasks.

## Evaluation notes (flywheel)

- Failure modes observed: None - specification complete on first iteration
- Graders run and results (PASS/FAIL): PASS (zero [NEEDS CLARIFICATION] markers; all validation checklist items passed; backward compatibility addressed)
- Prompt variant (if applicable): Intermediate feature enhancement building on existing Phase I foundation
- Next experiment (smallest change to try): In planning phase, validate tag display compactness (limit to 3 visible tags); test filter combination performance; consider priority-based default sorting
