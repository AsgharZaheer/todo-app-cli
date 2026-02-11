---

description: "Task list for CLI Todo App - Intermediate Features implementation"
---

# Tasks: CLI Todo App - Intermediate Features

**Input**: Design documents from `/specs/002-intermediate-features/`
**Prerequisites**: plan.md (required), spec.md (required)

**Tests**: Tests are included per constitutional requirement (Phase I Testing & Quality Standards). TDD approach with unit tests for domain/queries, integration tests for CLI flows.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Extends Phase I structure (001-cli-todo already implemented)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Minimal setup for intermediate features (builds on Phase I foundation)

- [X] T001 [P] Update pyproject.toml to include enum support in dependencies (if needed)
- [X] T002 [P] Create backup of Phase I implementation for rollback safety

**Checkpoint**: Phase I foundation preserved, ready for extensions

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core enhancements to Task entity and repository interface that ALL user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T003 Add Priority enum to src/domain/entities.py (HIGH, MEDIUM, LOW with string values)
- [X] T004 Extend Task.__init__() in src/domain/entities.py to accept priority (default: MEDIUM) and tags (default: empty list) parameters
- [X] T005 [P] Add priority and tags validation methods to src/domain/entities.py (_validate_priority, _validate_tags, _normalize_tags)
- [X] T006 [P] Add priority and tags update methods to src/domain/entities.py (update_priority, update_tags, add_tag, remove_tag)
- [X] T007 [P] Update Task.to_dict() in src/domain/entities.py to include priority and tags fields
- [X] T008 [P] Extend ITaskRepository interface in src/application/interfaces.py with search, filter_tasks, sort_tasks abstract methods
- [X] T009 Add migration method _migrate_tasks_if_needed() to src/infrastructure/uv_repository.py (add priority=MEDIUM, tags=[] to existing tasks)
- [X] T010 Update conftest.py fixtures to include priority and tags fields in sample_task and sample_tasks

**Checkpoint**: Task entity supports priority/tags, repository interface extended, migration logic ready

---

## Phase 3: User Story 1 - Task Prioritization (Priority: P1) 🎯 MVP

**Goal**: Users can assign High/Medium/Low priority to tasks and see visual indicators in task list

**Independent Test**: Add 3 tasks with different priorities (high, medium, low), view list to verify priority indicators appear, update a task's priority and confirm change persists

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T011 [P] [US1] Unit test for Priority enum validation in tests/unit/test_domain.py (valid values, invalid values, string conversion)
- [X] T012 [P] [US1] Unit test for Task creation with priority in tests/unit/test_domain.py (default MEDIUM, explicit HIGH/LOW)
- [X] T013 [P] [US1] Unit test for Task.update_priority() method in tests/unit/test_domain.py (valid update, invalid priority, timestamp refresh)
- [X] T014 [P] [US1] Unit test for priority validation (_validate_priority) in tests/unit/test_domain.py

### Implementation for User Story 1

- [X] T015 [US1] Modify AddTask.execute() in src/application/use_cases.py to accept optional priority parameter and pass to Task.create()
- [X] T016 [US1] Modify UpdateTask.execute() in src/application/use_cases.py to accept optional priority parameter and call task.update_priority() if provided
- [X] T017 [P] [US1] Add format_priority() function to src/interface/formatters.py (returns [H]/[M]/[L] or !!!/!!/!)
- [X] T018 [US1] Extend format_task_list() in src/interface/formatters.py to include Priority column in table
- [X] T019 [US1] Modify _handle_add_task() in src/interface/cli.py to prompt for priority (H/M/L, default: M) and pass to AddTask use case
- [X] T020 [US1] Modify _handle_update_task() in src/interface/cli.py to include priority update option
- [X] T021 [US1] Integration test for CLI priority flow in tests/integration/test_cli_flows.py (add task with priority, view, update priority)

**Checkpoint**: ✅ Priority feature complete and independently testable. Users can assign and update priorities with visual indicators.

---

## Phase 4: User Story 2 - Task Tagging and Categories (Priority: P2)

**Goal**: Users can assign multiple tags to tasks for flexible organization by context

**Independent Test**: Add tasks with different tag combinations (single, multiple, none), view list to verify tags display, modify task tags and confirm changes persist

### Tests for User Story 2 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T022 [P] [US2] Unit test for Task creation with tags in tests/unit/test_domain.py (single tag, multiple tags, empty tags)
- [X] T023 [P] [US2] Unit test for tag normalization in tests/unit/test_domain.py (lowercase, deduplication, sorting)
- [X] T024 [P] [US2] Unit test for tag validation in tests/unit/test_domain.py (count limit, length limit, special characters)
- [X] T025 [P] [US2] Unit test for Task.update_tags(), add_tag(), remove_tag() methods in tests/unit/test_domain.py

### Implementation for User Story 2

- [X] T026 [US2] Modify AddTask.execute() in src/application/use_cases.py to accept optional tags parameter
- [X] T027 [US2] Modify UpdateTask.execute() in src/application/use_cases.py to accept optional tags parameter and call task.update_tags() if provided
- [X] T028 [P] [US2] Add format_tags() function to src/interface/formatters.py (returns [Tag1] [Tag2]... with max 3 displayed)
- [X] T029 [US2] Extend format_task_list() in src/interface/formatters.py to include Tags column
- [X] T030 [US2] Modify _handle_add_task() in src/interface/cli.py to prompt for tags (comma-separated, optional)
- [X] T031 [US2] Modify _handle_update_task() in src/interface/cli.py to include tags update submenu (replace, add, remove)
- [X] T032 [US2] Integration test for CLI tags flow in tests/integration/test_cli_flows.py (add with tags, view, update tags)

**Checkpoint**: ✅ Tagging feature complete. Users can assign multiple tags with validation and see tags in task list.

---

## Phase 5: User Story 3 - Task Search (Priority: P3)

**Goal**: Users can search for tasks by keyword in title or description

**Independent Test**: Create 10 tasks with varied titles/descriptions, search for keyword (e.g., "report"), verify only matching tasks displayed

### Tests for User Story 3 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T033 [P] [US3] Unit test for search() method in tests/unit/test_uv_repository.py (keyword in title, keyword in description, case-insensitive, no matches)

### Implementation for User Story 3

- [ ] T034 [P] [US3] Implement search() method in src/infrastructure/uv_repository.py (list comprehension with case-insensitive keyword matching)
- [ ] T035 [P] [US3] Create SearchTasks use case in src/application/use_cases.py (wraps repository.search())
- [ ] T036 [US3] Add CLI view state _current_search attribute to src/interface/cli.py __init__() method
- [ ] T037 [US3] Extend menu in src/interface/cli.py from option 6 to include "6. Search Tasks"
- [ ] T038 [US3] Implement _handle_search_tasks() in src/interface/cli.py (prompt keyword, call SearchTasks, store in _current_search, display results)
- [ ] T039 [US3] Modify _handle_view_tasks() in src/interface/cli.py to apply search filter if _current_search is active
- [ ] T040 [US3] Add format_active_settings() to src/interface/formatters.py (display status bar with active search/filter/sort)
- [ ] T041 [US3] Update main.py to instantiate SearchTasks use case and inject into CLI
- [ ] T042 [US3] Integration test for CLI search flow in tests/integration/test_cli_flows.py (add 10 tasks, search keyword, verify matches)

**Checkpoint**: Search feature complete. Users can find tasks by keyword with results displayed clearly.

---

## Phase 6: User Story 4 - Task Filtering (Priority: P2)

**Goal**: Users can filter tasks by completion status, priority level, or tag

**Independent Test**: Create 10 tasks with mixed statuses/priorities/tags, apply different filters (incomplete, high priority, work tag), verify only matching tasks appear

### Tests for User Story 4 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T043 [P] [US4] Unit test for filter_tasks() by status in tests/unit/test_uv_repository.py (complete, incomplete, none)
- [ ] T044 [P] [US4] Unit test for filter_tasks() by priority in tests/unit/test_uv_repository.py (High, Medium, Low, none)
- [ ] T045 [P] [US4] Unit test for filter_tasks() by tag in tests/unit/test_uv_repository.py (single tag, case-insensitive, no match)
- [ ] T046 [P] [US4] Unit test for filter_tasks() with multiple criteria in tests/unit/test_uv_repository.py (AND logic, all filters active)

### Implementation for User Story 4

- [ ] T047 [P] [US4] Implement filter_tasks() method in src/infrastructure/uv_repository.py (chained list comprehensions with AND logic)
- [ ] T048 [P] [US4] Create FilterTasks use case in src/application/use_cases.py (wraps repository.filter_tasks())
- [ ] T049 [US4] Add CLI view state _current_filters attribute to src/interface/cli.py __init__() (dictionary for active filters)
- [ ] T050 [US4] Extend menu in src/interface/cli.py to include "7. Filter Tasks"
- [ ] T051 [US4] Implement _handle_filter_tasks() in src/interface/cli.py with filter submenu (status, priority, tag, clear, back)
- [ ] T052 [US4] Modify _handle_view_tasks() in src/interface/cli.py to apply active filters from _current_filters
- [ ] T053 [US4] Enhance format_active_settings() in src/interface/formatters.py to display filter summary
- [ ] T054 [US4] Update main.py to instantiate FilterTasks use case and inject into CLI
- [ ] T055 [US4] Integration test for CLI filter flow in tests/integration/test_cli_flows.py (add tasks, filter by status/priority/tag, verify matches)

**Checkpoint**: Filtering feature complete. Users can filter by multiple criteria with AND logic and clear visual feedback.

---

## Phase 7: User Story 5 - Task Sorting (Priority: P3)

**Goal**: Users can sort task list by priority, title, or creation date

**Independent Test**: Create 5 tasks with varied priorities and titles, select different sort options (priority, title, date), verify display order changes correctly

### Tests for User Story 5 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T056 [P] [US5] Unit test for sort_tasks() by priority in tests/unit/test_uv_repository.py (High first, ID tiebreaker)
- [ ] T057 [P] [US5] Unit test for sort_tasks() by title in tests/unit/test_uv_repository.py (A-Z order, case-insensitive, ID tiebreaker)
- [ ] T058 [P] [US5] Unit test for sort_tasks() by date in tests/unit/test_uv_repository.py (newest first, oldest first, ID tiebreaker)

### Implementation for User Story 5

- [ ] T059 [P] [US5] Implement sort_tasks() method in src/infrastructure/uv_repository.py (Python sorted() with lambda key functions, ID tiebreaker)
- [ ] T060 [P] [US5] Create SortTasks use case in src/application/use_cases.py (wraps repository.sort_tasks())
- [ ] T061 [US5] Add CLI view state _current_sort attribute to src/interface/cli.py __init__() (tuple: field, descending)
- [ ] T062 [US5] Extend menu in src/interface/cli.py to include "8. Sort Tasks"
- [ ] T063 [US5] Implement _handle_sort_tasks() in src/interface/cli.py with sort submenu (priority, title, date, ID, back)
- [ ] T064 [US5] Modify _handle_view_tasks() in src/interface/cli.py to apply active sort from _current_sort
- [ ] T065 [US5] Enhance format_active_settings() in src/interface/formatters.py to display sort indicator
- [ ] T066 [US5] Update main.py to instantiate SortTasks use case and inject into CLI
- [ ] T067 [US5] Integration test for CLI sort flow in tests/integration/test_cli_flows.py (add tasks, sort by priority/title/date, verify order)

**Checkpoint**: Sorting feature complete. Users can sort by multiple criteria with stable sort (ID tiebreaker).

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Integration, edge cases, performance, backward compatibility validation

- [ ] T068 [P] Update _display_menu() in src/interface/cli.py to show 9 options instead of 6 (renumber Exit from 6 to 9)
- [ ] T069 [P] Update _get_menu_choice() in src/interface/cli.py to validate choice 1-9 instead of 1-6
- [ ] T070 [P] Update _execute_menu_choice() in src/interface/cli.py to handle options 6-8 (search, filter, sort) and option 9 (exit)
- [ ] T071 [P] Add "Clear Search/Filters/Sort" option to _handle_view_tasks() in src/interface/cli.py (prompt to clear active settings)
- [ ] T072 [P] Enhance format_task_details() in src/interface/formatters.py to show all tags (not just first 3)
- [ ] T073 [P] Update all Phase I fixtures in tests/conftest.py to include priority and tags with default values
- [ ] T074 [P] Integration test for combined operations in tests/integration/test_cli_flows.py (search + filter + sort together)
- [ ] T075 [P] Integration test for backward compatibility in tests/integration/test_cli_flows.py (load Phase I tasks, verify migration, test all operations)
- [ ] T076 [P] Performance test for 1000 tasks with intermediate features in tests/integration/test_cli_flows.py (search/filter/sort <300ms)
- [ ] T077 [P] Edge case test for tag limits in tests/integration/test_cli_flows.py (10 tags max, 20 chars per tag, deduplication, case-insensitive)
- [ ] T078 [P] Edge case test for empty search/filter results in tests/integration/test_cli_flows.py (no matches message, clear option)
- [ ] T079 Update README.md with intermediate features documentation (priorities, tags, search, filter, sort usage examples)
- [ ] T080 Run full test suite with coverage (pytest tests/ -v --cov=src), verify >75% coverage maintained
- [ ] T081 Manual testing of all 5 user stories with acceptance scenarios from spec.md (25 total scenarios)

**Checkpoint**: All intermediate features complete, tested, documented, and backward compatible with Phase I.

---

## Dependencies & Execution Strategy

### Story Dependency Graph

```
Phase 1: Setup (T001-T002)
   ↓
Phase 2: Foundational (T003-T010) ⚠️ BLOCKING - Must complete before user stories
   ↓
   ├─────────────────────────────────────────────────┐
   │                                                  │
   ├─> Phase 3: US1 Prioritization (T011-T021) 🎯 MVP
   │                                                  │
   ├─> Phase 4: US2 Tagging (T022-T032) [Depends on US1 for display]
   │                                                  │
   ├─> Phase 5: US3 Search (T033-T042) [Independent] │
   │                                                  │
   ├─> Phase 6: US4 Filtering (T043-T055) [Depends on US1, US2 for filter options]
   │                                                  │
   └─> Phase 7: US5 Sorting (T056-T067) [Independent]
         ↓
      Phase 8: Polish (T068-T081) [Requires all stories complete]
```

**Key Insights**:
- **Phase 2 BLOCKS all user stories** (foundational changes to Task entity)
- **US1 (Priority)** should be implemented first (MVP, simplest)
- **US2 (Tags)** can follow US1 (builds on display patterns)
- **US3 (Search)** and **US5 (Sort)** are independent of each other
- **US4 (Filter)** benefits from US1+US2 being complete (more filter options to test)
- **Phase 8 requires all stories** for integration testing

### Parallel Execution Opportunities

**Within Phase 2 (Foundational)**:
- After T004 (Task entity fields added):
  - T005 (validation) ║ T006 (update methods) ║ T007 (to_dict) can run in parallel
- After T007 completes:
  - T008 (interface) ║ T009 (migration) ║ T010 (fixtures) can run in parallel

**Within Phase 3 (US1 - Priority)**:
- Tests T011-T014 can ALL run in parallel (independent test files)
- After T016 completes:
  - T017 (formatter) can run in parallel with T015-T016
- After T018 completes:
  - T019 → T020 → T021 must run sequentially

**Within Phase 4 (US2 - Tags)**:
- Tests T022-T025 can ALL run in parallel
- After T027 completes:
  - T028 (formatter) can run in parallel
- After T029 completes:
  - T030 → T031 → T032 must run sequentially

**Within Phase 5 (US3 - Search)**:
- T033 (test) runs first
- After T034-T035 complete:
  - T036 (CLI state) ║ T037 (menu) can run in parallel
- After T040 completes:
  - T041 → T042 must run sequentially

**Within Phase 6 (US4 - Filter)**:
- Tests T043-T046 can ALL run in parallel
- After T048 completes:
  - T049 (CLI state) ║ T050 (menu) can run in parallel
- After T053 completes:
  - T054 → T055 must run sequentially

**Within Phase 7 (US5 - Sort)**:
- Tests T056-T058 can ALL run in parallel
- After T060 completes:
  - T061 (CLI state) ║ T062 (menu) can run in parallel
- After T065 completes:
  - T066 → T067 must run sequentially

**Within Phase 8 (Polish)**:
- T068-T079 can ALL run in parallel (different concerns, independent)
- After T079 completes:
  - T080 → T081 must run sequentially

### Independent Testability Per Story

**US1 (Task Prioritization)** - Checkpoint after T021:
- ✅ Can assign priority when creating task (High/Medium/Low)
- ✅ Can view tasks with priority indicators displayed
- ✅ Can update priority of existing task
- ✅ Default priority (Medium) applied when not specified
- **Test**: Add 3 tasks with different priorities → View → Verify [H]/[M]/[L] indicators → Update one priority → Verify change

**US2 (Task Tagging)** - Checkpoint after T032:
- ✅ Can assign multiple tags when creating task
- ✅ Can view tasks with tags displayed (max 3 in list)
- ✅ Can update, add, or remove tags from existing task
- ✅ Tags normalized (lowercase, deduplicated)
- **Test**: Add tasks with tags → View → Verify [Tag1] [Tag2] format → Update tags → Verify changes

**US3 (Task Search)** - Checkpoint after T042:
- ✅ Can search tasks by keyword
- ✅ Search matches in title or description
- ✅ Search is case-insensitive
- ✅ Can clear search to return to full list
- **Test**: Add 10 tasks → Search "report" → Verify only matching tasks → Clear search → Verify all tasks

**US4 (Task Filtering)** - Checkpoint after T055:
- ✅ Can filter by completion status
- ✅ Can filter by priority level
- ✅ Can filter by tag
- ✅ Multiple filters apply with AND logic
- ✅ Can clear filters to return to full list
- **Test**: Add 10 varied tasks → Filter by Incomplete → Then by High Priority → Verify intersection → Clear → Verify all tasks

**US5 (Task Sorting)** - Checkpoint after T067:
- ✅ Can sort by priority (High → Medium → Low)
- ✅ Can sort by title (A-Z)
- ✅ Can sort by creation date (newest/oldest first)
- ✅ Sort persists across operations
- ✅ Can reset to default sort (by ID)
- **Test**: Add 5 tasks with mixed priorities/titles → Sort by priority → Verify High first → Sort by title → Verify A-Z

### Suggested MVP Delivery

**MVP Scope (Minimal Viable Product)**:
- Phases 1-3 (T001-T021)
- Includes: Setup, Foundational, US1 (Prioritization)
- **Value**: Basic priority management (High/Medium/Low) with visual indicators
- **Testing**: US1 independently testable
- **Estimated**: ~150-200 new/modified LOC

**Incremental Delivery**:
1. **MVP** (Phases 1-3): Priority feature
2. **+Tags** (Phase 4): Add flexible organization
3. **+Search** (Phase 5): Add quick find capability
4. **+Filter** (Phase 6): Add focused views
5. **+Sort** (Phase 7): Add custom ordering
6. **Polish** (Phase 8): Integration, edge cases, performance

---

## Implementation Strategy

### Test-Driven Development (TDD) Approach

Each user story phase follows Red-Green-Refactor:

1. **Red**: Write tests first (marked with ⚠️), ensure they FAIL
2. **Green**: Implement minimum code to make tests pass
3. **Refactor**: Clean up while keeping tests passing
4. **Checkpoint**: Verify story independently testable

### Migration Testing Strategy

**Phase I Compatibility**:
1. Create fixture with old-format tasks (no priority/tags)
2. Load into UVRepository
3. Verify automatic migration adds defaults
4. Test all Phase I operations still work
5. Validate new features work with migrated tasks

**Test Cases**:
- Add/view/update/delete/mark tasks after migration
- Search/filter/sort on migrated tasks
- Mixed old and new format tasks in same session

### Task Execution Order

**Strict Sequential**:
1. Complete ALL of Phase 1 (Setup)
2. Complete ALL of Phase 2 (Foundational) ⚠️ BLOCKING
3. Choose implementation path:

**Path A (Recommended - MVP first)**:
- US1 (Priority) → **VALIDATE MVP** → US2 (Tags) → US3 (Search) → US4 (Filter) → US5 (Sort) → Polish

**Path B (Feature grouping)**:
- US1 (Priority) → US2 (Tags) → **VALIDATE** → US3+US5 in parallel → US4 (Filter) → Polish

**Path C (Aggressive parallel after foundation)**:
- US1 (Priority) → Then US2║US3║US5 in parallel → US4 (Filter) → Polish

### Success Criteria

**Per-Story Validation** (at each checkpoint):
- [ ] All tests for story pass (pytest specific test file)
- [ ] Story independently testable per acceptance scenarios
- [ ] Code coverage >75% maintained for new components
- [ ] Manual testing of story acceptance scenarios passes
- [ ] No breaking changes to Phase I functionality

**Final Validation** (Phase 8 complete):
- [ ] All 81 tasks completed
- [ ] All 5 user stories independently testable
- [ ] pytest tests/ -v --cov=src shows >75% coverage
- [ ] All 25 acceptance scenarios from spec.md pass
- [ ] Performance tests pass (search/filter/sort <300ms for 1000 tasks)
- [ ] Backward compatibility test passes (Phase I tasks auto-migrate)
- [ ] Combined operations test passes (search + filter + sort)
- [ ] Manual smoke test of complete application
- [ ] README updated with intermediate features documentation

---

## Task Summary

**Total Tasks**: 81

**Tasks by Phase**:
- Phase 1 (Setup): 2 tasks (T001-T002)
- Phase 2 (Foundational): 8 tasks (T003-T010) ⚠️ BLOCKING
- Phase 3 (US1 - Priority): 11 tasks (T011-T021) 🎯 MVP
- Phase 4 (US2 - Tags): 11 tasks (T022-T032)
- Phase 5 (US3 - Search): 10 tasks (T033-T042)
- Phase 6 (US4 - Filter): 13 tasks (T043-T055)
- Phase 7 (US5 - Sort): 12 tasks (T056-T067)
- Phase 8 (Polish): 14 tasks (T068-T081)

**Tasks by User Story**:
- US1 (Task Prioritization): 11 tasks (P1) 🎯
- US2 (Task Tagging): 11 tasks (P2)
- US3 (Task Search): 10 tasks (P3)
- US4 (Task Filtering): 13 tasks (P2)
- US5 (Task Sorting): 12 tasks (P3)
- Setup/Foundational/Polish: 24 tasks

**Parallelizable Tasks**: 42 tasks marked with [P] (51.9% of total)

**Critical Path**: Phase 1 (2) → Phase 2 (8) → Phase 3 (11) → Phase 4 (11) → Phase 6 (13) → Phase 8 (14) = 59 tasks

**MVP Tasks**: 21 tasks (Phases 1-3: Setup + Foundational + US1 Priority)

---

## Next Steps

1. **Start Implementation**: Begin with Phase 1 (Setup) tasks T001-T002
2. **Follow TDD**: Write tests before implementation for each user story
3. **Validate Checkpoints**: Test story independence at each phase completion
4. **Test Migration**: Verify Phase I tasks auto-upgrade with defaults
5. **Run Tests Frequently**: `pytest tests/ -v --cov=src` after logical units
6. **Update Progress**: Check off completed tasks in this file
7. **Commit Regularly**: After each story or logical unit
8. **Final Validation**: Complete Phase 8 with full acceptance testing

**Ready to begin**: T001 (Update pyproject.toml if needed for enum support)

**Command to run tests**: `pytest tests/ -v --cov=src --cov-report=html`

**Command to test specific story**: `pytest tests/ -k "priority" -v` (replace priority with feature)

**Command to test performance**: `pytest tests/integration/ -k "1000" -v`
