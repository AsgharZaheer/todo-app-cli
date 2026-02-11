---

description: "Task list for CLI In-Memory Todo App implementation"
---

# Tasks: CLI In-Memory Todo App

**Input**: Design documents from `/specs/001-cli-todo/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

**Tests**: Tests are included per constitutional requirement (Phase I Testing & Quality Standards). Unit tests for domain/use cases, integration tests for CLI flows.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project structure from plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure (src/, tests/, specs/)
- [X] T002 Initialize Python project with pyproject.toml (Python 3.13+, UV, pytest dependencies)
- [X] T003 [P] Create .gitignore for Python (\_\_pycache\_\_, .pytest_cache, .coverage, *.pyc)
- [X] T004 [P] Create README.md with project overview and setup instructions
- [X] T005 [P] Create empty \_\_init\_\_.py files in src/domain/, src/application/, src/infrastructure/, src/interface/
- [X] T006 [P] Create empty \_\_init\_\_.py files in tests/unit/, tests/integration/

**Checkpoint**: Project structure ready for domain layer implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T007 Create Task entity in src/domain/entities.py with validation (title 1-200 chars, description 0-2000 chars, timestamps, completed status)
- [X] T008 [P] Create custom exceptions in src/application/exceptions.py (TaskNotFoundError, ValidationError)
- [X] T009 [P] Create ITaskRepository abstract interface in src/application/interfaces.py (add, get, get_all, update, delete, toggle_complete, get_next_id methods)
- [X] T010 Implement UVRepository in src/infrastructure/uv_repository.py (UV-based ITaskRepository implementation with dictionary storage)
- [X] T011 [P] Create pytest configuration in tests/conftest.py (fixtures for UV setup/teardown, mock repository)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Core MVP functionality - users can create tasks with title/description and view all tasks in formatted list

**Independent Test**: Launch CLI, add 2-3 tasks with different titles/descriptions, view task list to verify all tasks appear with correct IDs, titles, descriptions, and default incomplete status

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T012 [P] [US1] Unit test for Task entity creation with valid title/description in tests/unit/test_domain.py
- [X] T013 [P] [US1] Unit test for Task entity validation (empty title, title too long, description too long) in tests/unit/test_domain.py
- [X] T014 [P] [US1] Unit test for AddTask use case with mock repository in tests/unit/test_use_cases.py
- [X] T015 [P] [US1] Unit test for ViewTasks use case with mock repository in tests/unit/test_use_cases.py
- [X] T016 [P] [US1] Integration test for UV repository add/get_all operations in tests/unit/test_uv_repository.py

### Implementation for User Story 1

- [X] T017 [P] [US1] Create AddTask use case in src/application/use_cases.py (validates input, creates Task entity, calls repository.add)
- [X] T018 [P] [US1] Create ViewTasks use case in src/application/use_cases.py (calls repository.get_all, returns list)
- [X] T019 [US1] Create task list formatter in src/interface/formatters.py (table display with ID, title, description, status; handles empty list)
- [X] T020 [US1] Implement CLI menu display in src/interface/cli.py (welcome message, 6 menu options, input validation)
- [X] T021 [US1] Implement "Add Task" operation in src/interface/cli.py (prompts for title/description, calls AddTask use case, displays success/error)
- [X] T022 [US1] Implement "View Tasks" operation in src/interface/cli.py (calls ViewTasks use case, formats with formatters.py, handles empty list)
- [X] T023 [US1] Create main.py entry point (instantiates UVRepository, use cases, CLI with dependency injection, starts CLI loop)
- [X] T024 [US1] Integration test for CLI add/view flow in tests/integration/test_cli_flows.py (simulate user adding 3 tasks, viewing list, verify output)

**Checkpoint**: At this point, User Story 1 (MVP) should be fully functional and testable independently. CLI can add and view tasks.

---

## Phase 4: User Story 5 - Interactive CLI Menu Navigation (Priority: P1)

**Goal**: Complete menu system with navigation, error handling, and exit functionality

**Independent Test**: Launch CLI, verify menu displays all 5 operations + exit, select each operation sequentially, confirm proper prompts and navigation flow

**Note**: This story completes the menu infrastructure started in US1. While also P1, it builds on US1's menu foundation.

### Tests for User Story 5 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T025 [P] [US5] Integration test for invalid menu choice handling in tests/integration/test_cli_flows.py (non-numeric, out of range)
- [X] T026 [P] [US5] Integration test for menu loop (operation → return to menu) in tests/integration/test_cli_flows.py
- [X] T027 [P] [US5] Integration test for exit operation with goodbye message in tests/integration/test_cli_flows.py

### Implementation for User Story 5

- [X] T028 [US5] Enhance CLI menu error handling in src/interface/cli.py (validate menu choice 1-6, display error for invalid input)
- [X] T029 [US5] Implement menu loop in src/interface/cli.py (while True, execute operation, return to menu after each operation)
- [X] T030 [US5] Implement "Exit" operation in src/interface/cli.py (goodbye message, data loss warning, graceful termination)
- [X] T031 [US5] Add "Press Enter to continue" prompts after operations in src/interface/cli.py

**Checkpoint**: Menu system complete with full navigation, error handling, and exit. CLI user experience polished for P1 stories.

---

## Phase 5: User Story 2 - Update Task Details (Priority: P2)

**Goal**: Users can update task title and/or description by ID, enabling task refinement

**Independent Test**: Create 2-3 tasks, update one task's title and another task's description, verify changes persist when viewing task list

### Tests for User Story 2 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T032 [P] [US2] Unit test for UpdateTask use case with mock repository in tests/unit/test_use_cases.py (valid updates, task not found, validation errors)
- [X] T033 [P] [US2] Unit test for Task entity update methods in tests/unit/test_domain.py (update_title, update_description, timestamp refresh)
- [X] T034 [P] [US2] Integration test for UV repository update operation in tests/unit/test_uv_repository.py

### Implementation for User Story 2

- [X] T035 [P] [US2] Implement Task.update_title() method in src/domain/entities.py (validates title, refreshes updated_at)
- [X] T036 [P] [US2] Implement Task.update_description() method in src/domain/entities.py (validates description, refreshes updated_at)
- [X] T037 [US2] Create UpdateTask use case in src/application/use_cases.py (validates task exists, updates fields if provided, raises errors)
- [X] T038 [US2] Implement "Update Task" operation in src/interface/cli.py (prompts for ID, new title, new description, calls UpdateTask use case)
- [X] T039 [US2] Integration test for CLI update flow in tests/integration/test_cli_flows.py (add task, update title, verify change)

**Checkpoint**: Update functionality complete and independently testable. Users can now refine task details.

---

## Phase 6: User Story 3 - Mark Tasks Complete (Priority: P3)

**Goal**: Users can toggle task completion status by ID for progress tracking

**Independent Test**: Create 3 tasks, mark 2 as complete, view list to verify status changed, mark one incomplete again to verify toggle behavior

### Tests for User Story 3 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T040 [P] [US3] Unit test for MarkComplete use case with mock repository in tests/unit/test_use_cases.py (toggle complete, task not found)
- [X] T041 [P] [US3] Unit test for Task.toggle_complete() method in tests/unit/test_domain.py (toggle True↔False, timestamp refresh)
- [X] T042 [P] [US3] Integration test for UV repository toggle_complete operation in tests/unit/test_uv_repository.py

### Implementation for User Story 3

- [X] T043 [P] [US3] Implement Task.toggle_complete() method in src/domain/entities.py (inverts completed status, refreshes updated_at)
- [X] T044 [US3] Create MarkComplete use case in src/application/use_cases.py (validates task exists, calls toggle_complete, returns updated task)
- [X] T045 [US3] Enhance task list formatter in src/interface/formatters.py (clear completion indicators: ✓ for complete, ○ for incomplete)
- [X] T046 [US3] Implement "Mark as Complete" operation in src/interface/cli.py (prompts for ID, calls MarkComplete use case, displays new status)
- [X] T047 [US3] Integration test for CLI mark complete flow in tests/integration/test_cli_flows.py (add task, mark complete, verify toggle)

**Checkpoint**: Completion tracking functional and independently testable. Users can track task progress.

---

## Phase 7: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Users can permanently delete tasks by ID for list cleanup

**Independent Test**: Create 5 tasks, delete 2 specific tasks by ID, view list to verify only 3 tasks remain and deleted IDs are gone

### Tests for User Story 4 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T048 [P] [US4] Unit test for DeleteTask use case with mock repository in tests/unit/test_use_cases.py (successful delete, task not found)
- [X] T049 [P] [US4] Integration test for UV repository delete operation in tests/unit/test_uv_repository.py (delete task, verify ID not reused)

### Implementation for User Story 4

- [X] T050 [P] [US4] Create DeleteTask use case in src/application/use_cases.py (validates task exists, calls repository.delete, returns success boolean)
- [X] T051 [US4] Implement "Delete Task" operation in src/interface/cli.py (prompts for ID, calls DeleteTask use case, displays confirmation/error)
- [X] T052 [US4] Integration test for CLI delete flow in tests/integration/test_cli_flows.py (add 5 tasks, delete 2, verify 3 remain)

**Checkpoint**: Delete functionality complete and independently testable. All 5 basic CRUD operations now functional.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final refinements, edge case handling, documentation, and comprehensive testing

- [X] T053 [P] Add edge case handling for empty task list operations in src/interface/cli.py (update/delete/mark complete with no tasks)
- [X] T054 [P] Add input validation for task IDs in src/interface/cli.py (numeric check, positive integer validation)
- [X] T055 [P] Add Unicode fallback for completion indicators in src/interface/formatters.py (✓/○ vs [X]/[ ] based on terminal support)
- [X] T056 [P] Add data loss warning on startup and exit in src/interface/cli.py
- [X] T057 [P] Create comprehensive edge case integration test in tests/integration/test_cli_flows.py (empty title, ID not found, invalid ID format, Unicode titles)
- [X] T058 [P] Create 1000-task stress test in tests/integration/test_cli_flows.py (add 1000 tasks, verify responsive operations)
- [X] T059 [P] Update README.md with installation instructions, usage examples, and quickstart guide
- [X] T060 Run full test suite with coverage (pytest tests/ -v --cov=src), verify >90% coverage
- [X] T061 Manual testing of all acceptance scenarios from spec.md (5 user stories, 21 acceptance scenarios)

**Checkpoint**: All features complete, polished, tested, and documented. Phase I ready for approval.

---

## Dependencies & Execution Strategy

### Story Dependency Graph

```
Phase 1: Setup (T001-T006)
   ↓
Phase 2: Foundational (T007-T011) ⚠️ BLOCKING
   ↓
   ├─────────────────────────────────────────────────┐
   │                                                  │
   ├─> Phase 3: US1 (T012-T024) 🎯 MVP              │
   │      ↓                                          │
   │   Phase 4: US5 (T025-T031) [Completes P1]      │
   │                                                  │
   ├─> Phase 5: US2 (T032-T039) [Independent]    ←──┤
   │                                                  │
   ├─> Phase 6: US3 (T040-T047) [Independent]    ←──┤
   │                                                  │
   └─> Phase 7: US4 (T048-T052) [Independent]    ←──┘
         ↓
      Phase 8: Polish (T053-T061)
```

**Key Insights**:
- **Phase 2 BLOCKS all user stories** (must complete first)
- **US1 (MVP) → US5**: Sequential (US5 completes P1 menu started in US1)
- **US2, US3, US4**: Independent of each other after Foundational phase
- **Phase 8 requires**: All user stories complete

### Parallel Execution Opportunities

**Within Phase 2 (Foundational)**:
- After T007 (Task entity) completes:
  - T008 (exceptions) ║ T009 (interfaces) can run in parallel
- After T009 completes:
  - T010 (UV repository) must run sequentially
- After T010 completes:
  - T011 (pytest config) can run in parallel

**Within Phase 3 (US1 - MVP)**:
- Tests T012-T016 can ALL run in parallel (different test files, independent)
- After T016 completes:
  - T017 (AddTask use case) ║ T018 (ViewTasks use case) can run in parallel
- After T018 completes:
  - T019 (formatter) must run before T022 (View operation)
- After T019 completes:
  - T020 (CLI menu) → T021 (Add operation) → T022 (View operation) → T023 (main.py) must run sequentially
- After T023 completes:
  - T024 (integration test) runs last

**Within Phase 5 (US2 - Update)**:
- Tests T032-T034 can ALL run in parallel
- After T034 completes:
  - T035 (update_title) ║ T036 (update_description) can run in parallel
- After T036 completes:
  - T037 → T038 → T039 must run sequentially

**Within Phase 6 (US3 - Mark Complete)**:
- Tests T040-T042 can ALL run in parallel
- After T042 completes:
  - T043 → T044 → T045 → T046 → T047 must run sequentially

**Within Phase 7 (US4 - Delete)**:
- Tests T048-T049 can run in parallel
- After T049 completes:
  - T050 → T051 → T052 must run sequentially

**Within Phase 8 (Polish)**:
- T053-T059 can ALL run in parallel (different concerns, independent)
- After T059 completes:
  - T060 → T061 must run sequentially (run tests, then manual validation)

### Independent Testability Per Story

**US1 (Create and View Tasks)** - Checkpoint after T024:
- ✅ Can add tasks with title/description
- ✅ Can view all tasks in formatted list
- ✅ Empty list displays appropriate message
- ✅ Validation errors handled gracefully
- **Test**: Add 3 tasks → View list → Verify all 3 appear with correct data

**US5 (Interactive CLI Menu)** - Checkpoint after T031:
- ✅ Menu displays all 6 options
- ✅ Invalid input handled gracefully
- ✅ Operations return to menu
- ✅ Exit displays warning and terminates
- **Test**: Launch → Select each option → Verify navigation flow

**US2 (Update Task Details)** - Checkpoint after T039:
- ✅ Can update task title by ID
- ✅ Can update task description by ID
- ✅ Can update both or either field
- ✅ Task not found handled gracefully
- **Test**: Add 2 tasks → Update task 1 title → Verify change persists

**US3 (Mark Tasks Complete)** - Checkpoint after T047:
- ✅ Can toggle task completion status
- ✅ Complete tasks display differently
- ✅ Toggle works in both directions (complete↔incomplete)
- ✅ Task not found handled gracefully
- **Test**: Add 3 tasks → Mark 2 complete → View → Verify status indicators

**US4 (Delete Tasks)** - Checkpoint after T052:
- ✅ Can delete task by ID permanently
- ✅ Deleted tasks no longer appear in list
- ✅ IDs not reused after deletion
- ✅ Task not found handled gracefully
- **Test**: Add 5 tasks → Delete tasks 2 and 4 → View → Verify 3 remain

### Suggested MVP Delivery

**MVP Scope (Minimal Viable Product)**:
- Phases 1-4 only (T001-T031)
- Includes: Setup, Foundational, US1 (Create/View), US5 (Menu Navigation)
- **Value**: Functional CLI todo app with add, view, and menu navigation
- **Testing**: US1 and US5 independently testable
- **Estimated**: ~300-400 LOC, ~200-300 test LOC

**Incremental Delivery**:
1. **MVP** (Phases 1-4): Basic add/view with menu
2. **+Update** (Phase 5): Add task editing capability
3. **+Complete** (Phase 6): Add completion tracking
4. **+Delete** (Phase 7): Add cleanup functionality
5. **Polish** (Phase 8): Edge cases, stress testing, documentation

---

## Implementation Strategy

### Test-Driven Development (TDD) Approach

Each user story phase follows Red-Green-Refactor cycle:

1. **Red**: Write tests first (marked with ⚠️), ensure they FAIL
2. **Green**: Implement minimum code to make tests pass
3. **Refactor**: Clean up code while keeping tests passing
4. **Checkpoint**: Verify story independently testable

### Task Execution Order

**Strict Sequential**:
1. Complete ALL of Phase 1 (Setup)
2. Complete ALL of Phase 2 (Foundational) ⚠️ BLOCKING
3. Choose one of these paths:

**Path A (Recommended for learning)**:
- Complete US1 (Phase 3) → Complete US5 (Phase 4) → Complete US2 (Phase 5) → Complete US3 (Phase 6) → Complete US4 (Phase 7) → Polish (Phase 8)

**Path B (Aggressive parallel)**:
- After Phase 2, implement US1+US5 (must be sequential), then US2║US3║US4 in parallel, then Polish

**Path C (MVP first)**:
- Complete US1 (Phase 3) → Complete US5 (Phase 4) → **STOP and validate MVP**
- After MVP approval: US2 → US3 → US4 → Polish

### Success Criteria

**Per-Story Validation** (at each checkpoint):
- [ ] All tests for story pass (pytest tests/unit tests/integration -v)
- [ ] Story independently testable per acceptance scenarios
- [ ] Code coverage >90% for implemented components
- [ ] Manual testing of story-specific acceptance scenarios passes

**Final Validation** (Phase 8 complete):
- [ ] All 61 tasks completed
- [ ] All 5 user stories independently testable
- [ ] pytest tests/ -v --cov=src shows >90% coverage
- [ ] All 21 acceptance scenarios from spec.md pass
- [ ] 1000-task stress test passes (T058)
- [ ] Manual smoke test of complete application passes
- [ ] README.md updated with usage instructions
- [ ] No [NEEDS CLARIFICATION] markers remain in code

---

## Task Summary

**Total Tasks**: 61

**Tasks by Phase**:
- Phase 1 (Setup): 6 tasks (T001-T006)
- Phase 2 (Foundational): 5 tasks (T007-T011) ⚠️ BLOCKING
- Phase 3 (US1): 13 tasks (T012-T024) 🎯 MVP
- Phase 4 (US5): 7 tasks (T025-T031)
- Phase 5 (US2): 8 tasks (T032-T039)
- Phase 6 (US3): 8 tasks (T040-T047)
- Phase 7 (US4): 5 tasks (T048-T052)
- Phase 8 (Polish): 9 tasks (T053-T061)

**Tasks by User Story**:
- US1 (Create and View Tasks): 13 tasks (P1) 🎯
- US5 (Interactive CLI Menu): 7 tasks (P1)
- US2 (Update Task Details): 8 tasks (P2)
- US3 (Mark Tasks Complete): 8 tasks (P3)
- US4 (Delete Tasks): 5 tasks (P4)
- Setup/Foundational/Polish: 20 tasks

**Parallelizable Tasks**: 29 tasks marked with [P] (47.5% of total)

**Critical Path**: Phase 1 (6) → Phase 2 (5) → Phase 3 (13) → Phase 4 (7) → Phase 8 (9) = 40 tasks

**MVP Tasks**: 31 tasks (Phases 1-4: Setup + Foundational + US1 + US5)

---

## Next Steps

1. **Start Implementation**: Begin with Phase 1 (Setup) tasks T001-T006
2. **Follow TDD**: Write tests before implementation for each user story
3. **Validate Checkpoints**: Test story independence at each phase completion
4. **Run Tests Frequently**: `pytest tests/ -v --cov=src` after each task
5. **Update Progress**: Check off completed tasks in this file
6. **Commit Regularly**: Commit after each completed task or logical unit
7. **Final Validation**: Complete Phase 8 polish and run full acceptance test suite

**Ready to begin**: Start with T001 (Create project directory structure)

**Command to run tests**: `pytest tests/ -v --cov=src --cov-report=html`

**Command to run specific story tests**: `pytest tests/ -k "test_us1" -v` (replace us1 with story number)
