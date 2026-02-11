---
id: 008
title: Intermediate Features Task Generation
stage: tasks
date: 2026-02-08
surface: agent
model: claude-sonnet-4-5
feature: 002-intermediate-features
branch: 002-intermediate-features
user: system
command: /sp.tasks
labels: ["intermediate", "priorities", "tags", "search", "filter", "sort", "tasks", "tdd", "phase-continuity"]
links:
  spec: specs/002-intermediate-features/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/002-intermediate-features/tasks.md
tests:
  - Format validation (all 81 tasks follow checklist format)
  - Story independence validation (5 stories independently testable)
  - Dependency graph validation (clear execution paths)
---

## Prompt

```text
/sp.tasks
```

## Response snapshot

Generated comprehensive implementation tasks for intermediate features (priorities, tags, search, filter, sort) extending Phase I CLI Todo App.

**Task Organization**:

**81 Total Tasks** across 8 phases:
1. **Phase 1 - Setup** (T001-T002): 2 tasks - Minimal prep (enum support, backup)
2. **Phase 2 - Foundational** (T003-T010): 8 tasks ⚠️ BLOCKING - Task entity extensions, interface updates, migration
3. **Phase 3 - US1 Prioritization** (T011-T021): 11 tasks 🎯 MVP - High/Medium/Low priorities with indicators
4. **Phase 4 - US2 Tagging** (T022-T032): 11 tasks - Multiple tags per task (0-10, 20 chars each)
5. **Phase 5 - US3 Search** (T033-T042): 10 tasks - Keyword search in title/description
6. **Phase 6 - US4 Filtering** (T043-T055): 13 tasks - Filter by status/priority/tag with AND logic
7. **Phase 7 - US5 Sorting** (T056-T067): 12 tasks - Sort by priority/title/date with ID tiebreaker
8. **Phase 8 - Polish** (T068-T081): 14 tasks - Menu updates, edge cases, migration tests, documentation

**User Story Mapping**:
- **US1 Prioritization** (P1): 11 tasks - MVP core organizational feature
- **US2 Tagging** (P2): 11 tasks - Flexible multi-tag organization
- **US3 Search** (P3): 10 tasks - Quick find by keyword
- **US4 Filtering** (P2): 13 tasks - Focused views with multiple criteria
- **US5 Sorting** (P3): 12 tasks - Custom display order
- **Setup/Foundational/Polish**: 24 tasks

**Key Features**:

1. **TDD Approach**: Each user story starts with tests (⚠️) before implementation
   - Red: Write failing tests first
   - Green: Implement to pass tests
   - Refactor: Clean up while tests pass
   - Checkpoint: Validate independent testability

2. **Parallelization**: 42 tasks marked [P] (51.9%) can run in parallel
   - Tests within story: Run in parallel
   - Independent formatters/validators: Run in parallel
   - Different files/modules: Run in parallel

3. **Story Independence**:
   - **US1 (Priority)**: Independent, implements first (MVP)
   - **US2 (Tags)**: Builds on US1 display patterns
   - **US3 (Search)**: Independent of other stories
   - **US4 (Filter)**: Benefits from US1+US2 (more options to filter)
   - **US5 (Sort)**: Independent of other stories

4. **Foundational Changes** (Phase 2 - BLOCKING):
   - T003: Priority enum in domain
   - T004: Extend Task.__init__() with priority/tags (default values)
   - T005-T007: Validation, update methods, serialization
   - T008: ITaskRepository interface extensions (search/filter/sort)
   - T009: Migration logic for backward compatibility
   - T010: Update test fixtures

5. **Dependency Graph**:
```
Setup → Foundational ⚠️ BLOCKING
           ↓
    ┌──────┴──────────────────────────────┐
    │                                      │
    ├─> US1 (MVP) → US2 (Tags)            │
    │                                      │
    ├─> US3 (Search) ←──────────────────   │
    │                                      │
    ├─> US4 (Filter - needs US1+US2) ←────┤
    │                                      │
    └─> US5 (Sort) ←─────────────────────  ┘
              ↓
          Polish
```

6. **MVP Definition**: 21 tasks (Phases 1-3)
   - Setup + Foundational + US1 (Prioritization)
   - Delivers: Task priorities with visual indicators in list
   - Estimated: ~150-200 new/modified LOC

7. **Backward Compatibility**:
   - T009: Migration logic detects old-format tasks
   - Adds default priority: MEDIUM, tags: []
   - T075: Integration test validates Phase I compatibility
   - All Phase I operations continue working

**Task Format Validation** ✅:
- All 81 tasks follow strict checklist format: `- [ ] [ID] [P?] [Story?] Description with path`
- Proper labels: [P] for parallel, [US1]-[US5] for user stories
- File paths specified for all implementation tasks
- Sequential IDs (T001-T081) in execution order

**Execution Strategies**:

**Path A (Recommended - MVP first)**:
- US1 → VALIDATE → US2 → US3 → US4 → US5 → Polish
- Best for incremental validation

**Path B (Feature grouping)**:
- US1 → US2 → VALIDATE → (US3 ║ US5) → US4 → Polish
- Balances dependencies and parallelism

**Path C (Aggressive parallel)**:
- Foundational → US1 → Then (US2 ║ US3 ║ US5) → US4 → Polish
- Maximum speed, requires careful coordination

**Performance Targets**:
- Search: <200ms for 1000 tasks (T076 validates)
- Filter: <200ms for 1000 tasks (T076 validates)
- Sort: <300ms for 1000 tasks (T076 validates)

**Testing Strategy**:
- Unit tests: Domain validation (priority enum, tag limits), repository queries (search/filter/sort)
- Integration tests: CLI flows for each story, combined operations, migration
- Edge case tests: Tag limits, case sensitivity, empty results
- Performance tests: 1000 tasks with all features active

**Success Criteria Per Story**:
- All story tests pass
- Independent testability verified
- Coverage >75% maintained
- Acceptance scenarios validated
- Phase I operations unaffected

## Outcome

- ✅ Impact: Complete implementation roadmap with 81 tasks; enables powerful organization features while maintaining Phase I integrity
- 🧪 Tests: TDD approach with 24 test tasks before implementation; 42 parallelizable tasks; independent test criteria for all 5 stories; migration validation
- 📁 Files: Created tasks.md (449 lines) with detailed breakdown, dependency graph, execution strategies, validation criteria
- 🔁 Next prompts: Start with T001 (minimal setup); follow TDD for each story; validate migration (T075); run performance tests (T076)
- 🧠 Reflection: Successfully decomposed intermediate features into executable tasks organized by user stories. Foundational phase (T003-T010) critical for all stories. US1 (Priority) is clean MVP. Dependencies clear: US4 (Filter) needs US1+US2; others independent. 51.9% parallelization enables efficient execution. Migration strategy ensures backward compatibility. Estimated ~600-800 new LOC aligns with plan.

## Evaluation notes (flywheel)

- Failure modes observed: None - tasks organized logically with clear dependencies
- Graders run and results (PASS/FAIL): PASS (Format: 81/81 correct; Independence: 5/5 testable; Dependencies: Clear graph; MVP: 21 tasks defined)
- Prompt variant (if applicable): Extension feature tasks building on existing foundation
- Next experiment (smallest change to try): Track actual LOC vs estimated; measure parallel execution time savings; validate migration with real Phase I data; profile search/filter/sort performance early
