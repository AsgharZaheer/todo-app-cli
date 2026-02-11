---

description: "Task list for CLI Todo App - Advanced Level (Intelligent Features) implementation"
---

# Tasks: CLI Todo App - Advanced Level (Intelligent Features)

**Input**: Design documents from `/specs/003-advanced-features/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md (required), research.md (required), quickstart.md (required)

**Tests**: Tests are included per constitutional requirement (Phase I Testing & Quality Standards). TDD approach with unit tests for domain/date logic, integration tests for CLI flows.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Extends Phase I structure (001-cli-todo, 002-intermediate-features already implemented)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Minimal setup for advanced features (builds on Phase I foundation)

- [X] T001 [P] Verify Python datetime module availability (standard library, no installation needed)
- [X] T002 [P] Create backup of Phase I Intermediate implementation for rollback safety

**Checkpoint**: Phase I Basic & Intermediate features preserved, ready for advanced extensions

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core enhancements to Task entity that ALL user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T003 Add RecurrenceType enum to src/domain/entities.py (DAILY, WEEKLY, MONTHLY with string values)
- [X] T004 Extend Task.__init__() in src/domain/entities.py to accept due_date (Optional[datetime]) and recurrence_type (Optional[str]) parameters
- [X] T005 [P] Add due_date validation method to src/domain/entities.py (_validate_due_date, _validate_recurrence_type)
- [X] T006 [P] Add due date comparison methods to src/domain/entities.py (is_overdue, is_due_today, is_due_tomorrow)
- [X] T007 [P] Add recurrence calculation method to src/domain/entities.py (calculate_next_due_date with daily/weekly/monthly logic)
- [X] T008 [P] Add due date and recurrence update methods to src/domain/entities.py (update_due_date, update_recurrence)
- [X] T009 [P] Update Task.to_dict() in src/domain/entities.py to include due_date and recurrence_type fields (ISO 8601 serialization)
- [X] T010 [P] Update Task.from_dict() in src/domain/entities.py to parse due_date from ISO string and handle backward compatibility (default to None)
- [X] T011 Add migration method _migrate_tasks_if_needed() to src/infrastructure/uv_repository.py (add due_date=None, recurrence_type=None to existing tasks)
- [X] T012 Update conftest.py fixtures to include due_date and recurrence_type fields in sample_task and sample_tasks

**Checkpoint**: Task entity supports due dates and recurrence, repository handles new fields, backward compatibility ensured

---

## Phase 3: User Story 1 - Due Dates and Due Date Sorting (Priority: P1) 🎯 MVP

**Goal**: Users can set due dates (with optional time) for tasks, sort by due date, and see overdue indicators

**Independent Test**: Add 5 tasks with different due dates (today, tomorrow, next week, past due, no due date), view list sorted by due date, verify chronological order and overdue indicators

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T013 [P] [US1] Unit test for due date parsing in tests/unit/test_domain.py (valid YYYY-MM-DD, valid MM/DD/YYYY, invalid formats)
- [X] T014 [P] [US1] Unit test for Task creation with due_date in tests/unit/test_domain.py (with date only, with date and time, without due date)
- [X] T015 [P] [US1] Unit test for is_overdue() method in tests/unit/test_domain.py (past due, due today, future due, no due date)
- [X] T016 [P] [US1] Unit test for is_due_today() and is_due_tomorrow() methods in tests/unit/test_domain.py
- [X] T017 [P] [US1] Unit test for update_due_date() method in tests/unit/test_domain.py (add due date, update due date, remove due date)

### Implementation for User Story 1

- [X] T018 [US1] Modify AddTask.execute() in src/application/use_cases.py to accept optional due_date parameter
- [X] T019 [US1] Modify UpdateTask.execute() in src/application/use_cases.py to accept optional due_date parameter
- [X] T020 [P] [US1] Add format_due_date() function to src/interface/formatters.py (returns "Today"/"Tomorrow"/formatted date/"OVERDUE")
- [X] T021 [P] [US1] Add _parse_due_date_input() helper function to src/interface/cli.py (parse YYYY-MM-DD and MM/DD/YYYY formats)
- [X] T022 [P] [US1] Add _parse_due_time_input() helper function to src/interface/cli.py (parse HH:MM in 12-hour or 24-hour format)
- [X] T023 [US1] Extend format_task_list() in src/interface/formatters.py to include Due Date column
- [X] T024 [US1] Extend format_task_details() in src/interface/formatters.py to display due date and overdue indicator
- [X] T025 [US1] Modify _handle_add_task() in src/interface/cli.py to prompt for due date and time (optional)
- [X] T026 [US1] Modify _handle_update_task() in src/interface/cli.py to include due date update option
- [X] T027 [P] [US1] Add sort_by_due_date() method to src/infrastructure/uv_repository.py (overdue first, then chronological, then no due date)
- [X] T028 [US1] Update _handle_sort_tasks() in src/interface/cli.py to include "Sort by Due Date" option
- [X] T029 [US1] Integration test for CLI due date flow in tests/integration/test_cli_flows.py (add with due date, sort by due date, verify order)

**Checkpoint**: ✅ Due date feature complete and independently testable. Users can set/update due dates, sort by due date, and see overdue indicators.

---

## Phase 4: User Story 2 - Due Date Notifications/Reminders (Priority: P2)

**Goal**: Users receive CLI notifications for overdue and due-today tasks on app startup and after task completion

**Independent Test**: Create tasks due today/tomorrow/overdue, restart CLI app, verify notification banner appears with correct urgency grouping

### Tests for User Story 2 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T030 [P] [US2] Unit test for CheckDueTasks use case in tests/unit/test_use_cases.py (categorize overdue, due today, due tomorrow)
- [X] T031 [P] [US2] Unit test for DueTasksResult filtering in tests/unit/test_use_cases.py (exclude completed tasks, exclude no-due-date tasks)

### Implementation for User Story 2

- [X] T032 [P] [US2] Create DueTasksResult dataclass in src/application/use_cases.py (overdue, due_today, due_tomorrow lists)
- [X] T033 [P] [US2] Implement CheckDueTasks use case in src/application/use_cases.py (categorize tasks by urgency)
- [X] T034 [P] [US2] Add format_notification_summary() function to src/interface/formatters.py (display categorized notifications with emoji)
- [X] T035 [P] [US2] Add format_notification_details() function to src/interface/formatters.py (list individual task titles per category)
- [X] T036 [US2] Implement _display_notifications() method in src/interface/cli.py (check due tasks, display banner if urgent)
- [X] T037 [US2] Update CLI.__init__() in src/interface/cli.py to accept CheckDueTasks use case dependency
- [X] T038 [US2] Modify CLI.start() in src/interface/cli.py to call _display_notifications() after welcome message
- [X] T039 [US2] Modify _handle_mark_complete() in src/interface/cli.py to call _display_notifications() after marking complete
- [X] T040 [US2] Update main.py to instantiate CheckDueTasks use case and inject into CLI
- [X] T041 [US2] Integration test for CLI notification flow in tests/integration/test_cli_flows.py (startup notifications, post-completion notifications)

**Checkpoint**: ✅ Notification feature complete. Users see proactive alerts for urgent tasks on startup and after actions.

---

## Phase 5: User Story 3 - Recurring Tasks (Priority: P3)

**Goal**: Users can mark tasks as recurring (daily/weekly/monthly) and have them auto-regenerate after completion

**Independent Test**: Create daily recurring task "Daily report", mark complete, verify new instance created with tomorrow's due date

### Tests for User Story 3 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T042 [P] [US3] Unit test for calculate_next_due_date() method in tests/unit/test_domain.py (daily, weekly, monthly, edge cases)
- [X] T043 [P] [US3] Unit test for monthly recurrence edge cases in tests/unit/test_domain.py (Jan 31→Feb 28, Aug 31→Sep 30, Dec 31→Jan 31)
- [X] T044 [P] [US3] Unit test for recurrence validation in tests/unit/test_domain.py (recurring without due date raises error)
- [X] T045 [P] [US3] Unit test for HandleRecurrence use case in tests/unit/test_use_cases.py (create next instance, preserve metadata)

### Implementation for User Story 3

- [X] T046 [P] [US3] Implement HandleRecurrence use case in src/application/use_cases.py (generate next task instance on completion)
- [X] T047 [P] [US3] Add format_recurrence() function to src/interface/formatters.py (returns "🔁 Daily"/"🔁 Weekly"/"🔁 Monthly")
- [X] T048 [US3] Extend format_task_list() in src/interface/formatters.py to include Recurrence indicator in title or separate column
- [X] T049 [US3] Extend format_task_details() in src/interface/formatters.py to display recurrence type
- [X] T050 [US3] Modify _handle_add_task() in src/interface/cli.py to prompt for recurrence frequency (daily/weekly/monthly, optional)
- [X] T051 [US3] Add _parse_recurrence_input() helper function to src/interface/cli.py (validate and normalize recurrence input)
- [X] T052 [US3] Modify _handle_update_task() in src/interface/cli.py to include recurrence update option
- [X] T053 [US3] Modify MarkComplete.execute() in src/application/use_cases.py to call HandleRecurrence after marking recurring task complete
- [X] T054 [US3] Update CLI.__init__() in src/interface/cli.py to accept HandleRecurrence use case dependency
- [X] T055 [US3] Update main.py to instantiate HandleRecurrence use case and inject into MarkComplete and CLI
- [X] T056 [US3] Integration test for CLI recurring task flow in tests/integration/test_cli_flows.py (add recurring task, complete, verify next instance)

**Checkpoint**: ✅ Recurring task feature complete. Users can automate routine tasks with daily/weekly/monthly recurrence.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Integration, edge cases, performance, backward compatibility validation

- [X] T057 [P] Update format_task_list() ASCII mode in src/interface/formatters.py to include due date and recurrence columns
- [X] T058 [P] Add input validation helper _validate_due_date_not_in_past() to src/interface/cli.py (warn if past date entered)
- [X] T059 [P] Update all Phase I fixtures in tests/conftest.py to include due_date and recurrence_type with varied test values
- [X] T060 [P] Integration test for combined operations in tests/integration/test_cli_flows.py (priority + tags + due date + recurrence together)
- [X] T061 [P] Integration test for backward compatibility in tests/integration/test_cli_flows.py (load Phase I tasks without due dates, verify unchanged)
- [X] T062 [P] Performance test for 1000 tasks with due dates in tests/integration/test_cli_flows.py (notification check <200ms, sort <300ms)
- [X] T063 [P] Edge case test for time without date in tests/integration/test_cli_flows.py (validation error displayed)
- [X] T064 [P] Edge case test for recurring without due date in tests/integration/test_cli_flows.py (validation error displayed)
- [X] T065 [P] Edge case test for notification overload in tests/integration/test_cli_flows.py (20 overdue tasks, grouped display)
- [X] T066 [P] Edge case test for monthly edge dates in tests/integration/test_cli_flows.py (Jan 31→Feb 28, verify last day of month)
- [X] T067 Update README.md with advanced features documentation (due dates, recurring tasks, notifications usage examples)
- [X] T068 Run full test suite with coverage (pytest tests/ -v --cov=src), verify >75% coverage maintained
- [X] T069 Manual testing of all 3 user stories with acceptance scenarios from spec.md (20 total scenarios)
- [X] T070 Validate quickstart.md scenarios manually (7 integration scenarios)

**Checkpoint**: All advanced features complete, tested, documented, and backward compatible with Phase I Basic & Intermediate.

---

## Dependencies & Execution Strategy

### Story Dependency Graph

```
Phase 1: Setup (T001-T002)
   ↓
Phase 2: Foundational (T003-T012) ⚠️ BLOCKING - Must complete before user stories
   ↓
   ├─────────────────────────────────────┐
   │                                      │
   ├─> Phase 3: US1 Due Dates (T013-T029) 🎯 MVP
   │                                      │
   ├─> Phase 4: US2 Notifications (T030-T041) [Depends on US1 for due dates]
   │                                      │
   └─> Phase 5: US3 Recurring Tasks (T042-T056) [Depends on US1 for due dates]
         ↓
      Phase 6: Polish (T057-T070) [Requires all stories complete]
```

**Key Insights**:
- **Phase 2 BLOCKS all user stories** (foundational changes to Task entity)
- **US1 (Due Dates)** should be implemented first (MVP, foundation for US2 and US3)
- **US2 (Notifications)** depends on US1 (needs due dates to exist)
- **US3 (Recurring)** depends on US1 (recurring tasks need due dates)
- **Phase 6 requires all stories** for integration testing

### User Story Dependencies

```
US1 (Due Dates) ← MVP, no dependencies
   ↓
   ├─> US2 (Notifications) - depends on US1
   └─> US3 (Recurring) - depends on US1
```

**Recommended Execution Order**: US1 → US2 → US3 (sequential, each builds on previous)

**Alternative**: US1 → US2 ║ US3 (US2 and US3 can be parallel after US1 completes)

### Parallel Execution Opportunities

**Within Phase 2 (Foundational)**:
- After T004 (Task entity fields added):
  - T005 (validation) ║ T006 (comparison) ║ T007 (calculation) ║ T008 (update methods) ║ T009 (to_dict) can run in parallel
- After T010 completes:
  - T011 (migration) ║ T012 (fixtures) can run in parallel

**Within Phase 3 (US1 - Due Dates)**:
- Tests T013-T017 can ALL run in parallel (independent test files)
- After T019 completes:
  - T020 (formatter) ║ T021 (parse date) ║ T022 (parse time) ║ T023 (format list) ║ T024 (format details) can run in parallel
- After T026 completes:
  - T027 (repository sort) can run in parallel
- After T028 completes:
  - T029 (integration test) runs sequentially

**Within Phase 4 (US2 - Notifications)**:
- Tests T030-T031 can run in parallel
- After T033 completes:
  - T032 (DTO) ║ T034 (format summary) ║ T035 (format details) can run in parallel
- After T039 completes:
  - T040 (main.py) → T041 (integration test) must run sequentially

**Within Phase 5 (US3 - Recurring)**:
- Tests T042-T045 can ALL run in parallel
- After T046 completes:
  - T047 (formatter) ║ T048 (format list) ║ T049 (format details) ║ T050 (add prompt) ║ T051 (parse helper) can run in parallel
- After T053 completes:
  - T054 (CLI init) → T055 (main.py) → T056 (integration test) must run sequentially

**Within Phase 6 (Polish)**:
- T057-T066 can ALL run in parallel (different concerns, independent)
- After T067 completes:
  - T068 → T069 → T070 must run sequentially

### Independent Testability Per Story

**US1 (Due Dates & Sorting)** - Checkpoint after T029:
- ✅ Can set due date when creating task (YYYY-MM-DD or MM/DD/YYYY)
- ✅ Can set optional time with due date (HH:MM)
- ✅ Can view tasks with due dates displayed
- ✅ Can sort tasks by due date (overdue first, then chronological)
- ✅ Overdue tasks visually distinct (OVERDUE indicator)
- ✅ Can update or remove due dates from existing tasks
- **Test**: Add 5 tasks with varied due dates → Sort by due date → Verify overdue shown first → Update one due date → Verify change

**US2 (Notifications)** - Checkpoint after T041:
- ✅ See notification banner on app startup with overdue/due-today tasks
- ✅ Notifications grouped by urgency (overdue > due today > due tomorrow)
- ✅ Notifications display after marking a task complete
- ✅ Completed tasks excluded from notifications
- ✅ Non-blocking display (press Enter to continue)
- **Test**: Add tasks due today/overdue → Restart app → Verify notification appears → Mark one complete → Verify updated notifications

**US3 (Recurring Tasks)** - Checkpoint after T056:
- ✅ Can mark task as recurring when creating (daily/weekly/monthly)
- ✅ Recurring indicator displayed in task list (🔁 symbol)
- ✅ Completing recurring task auto-generates next instance
- ✅ Next due date calculated correctly (daily +1 day, weekly +7 days, monthly +1 month)
- ✅ Monthly edge cases handled (Jan 31 → Feb 28)
- ✅ Can update or remove recurrence from existing tasks
- **Test**: Add daily recurring task → Complete → Verify new instance with tomorrow's date → Complete weekly task → Verify +7 days

### Suggested MVP Delivery

**MVP Scope (Minimal Viable Product)**:
- Phases 1-3 (T001-T029)
- Includes: Setup, Foundational, US1 (Due Dates & Sorting)
- **Value**: Basic time management with due dates and overdue tracking
- **Testing**: US1 independently testable
- **Estimated**: ~200-250 new/modified LOC

**Incremental Delivery**:
1. **MVP** (Phases 1-3): Due date management
2. **+Notifications** (Phase 4): Add proactive reminders
3. **+Recurring** (Phase 5): Add task automation
4. **Polish** (Phase 6): Integration, edge cases, performance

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
1. Create fixture with old-format tasks (no due_date/recurrence_type)
2. Load into UVRepository
3. Verify automatic migration adds defaults (None)
4. Test all Phase I operations still work
5. Validate new features work with old tasks
6. Test mixed old and new format tasks in same session

**Test Cases**:
- Add/view/update/delete/mark tasks created in Phase I Basic (no priority/tags/due_date)
- Add/view/update/delete/mark tasks created in Phase I Intermediate (with priority/tags, no due_date)
- Add/view/update tasks with due dates alongside old tasks
- Sort/filter operations work with mixed task types

### Task Execution Order

**Strict Sequential**:
1. Complete ALL of Phase 1 (Setup)
2. Complete ALL of Phase 2 (Foundational) ⚠️ BLOCKING
3. Choose implementation path:

**Path A (Recommended - MVP first)**:
- US1 (Due Dates) → **VALIDATE MVP** → US2 (Notifications) → US3 (Recurring) → Polish

**Path B (Feature grouping)**:
- US1 (Due Dates) → US3 (Recurring) → **VALIDATE** → US2 (Notifications) → Polish

**Path C (Aggressive parallel after foundation)**:
- US1 (Due Dates) → Then US2║US3 in parallel → Polish

### Success Criteria

**Per-Story Validation** (at each checkpoint):
- [ ] All tests for story pass (pytest specific test file)
- [ ] Story independently testable per acceptance scenarios
- [ ] Code coverage >75% maintained for new components
- [ ] Manual testing of story acceptance scenarios passes
- [ ] No breaking changes to Phase I functionality

**Final Validation** (Phase 6 complete):
- [ ] All 70 tasks completed
- [ ] All 3 user stories independently testable
- [ ] pytest tests/ -v --cov=src shows >75% coverage
- [ ] All 20 acceptance scenarios from spec.md pass
- [ ] Performance tests pass (notification check <200ms, sort <300ms for 1000 tasks)
- [ ] Backward compatibility test passes (Phase I tasks work unchanged)
- [ ] Combined operations test passes (due date + recurring + notifications)
- [ ] Manual smoke test of complete application
- [ ] README updated with advanced features documentation
- [ ] All 7 quickstart.md scenarios validated

---

## Task Summary

**Total Tasks**: 70

**Tasks by Phase**:
- Phase 1 (Setup): 2 tasks (T001-T002)
- Phase 2 (Foundational): 10 tasks (T003-T012) ⚠️ BLOCKING
- Phase 3 (US1 - Due Dates): 17 tasks (T013-T029) 🎯 MVP
- Phase 4 (US2 - Notifications): 12 tasks (T030-T041)
- Phase 5 (US3 - Recurring): 15 tasks (T042-T056)
- Phase 6 (Polish): 14 tasks (T057-T070)

**Tasks by User Story**:
- US1 (Due Dates & Sorting): 17 tasks (P1) 🎯
- US2 (Notifications): 12 tasks (P2)
- US3 (Recurring Tasks): 15 tasks (P3)
- Setup/Foundational/Polish: 26 tasks

**Parallelizable Tasks**: 36 tasks marked with [P] (51.4% of total)

**Critical Path**: Phase 1 (2) → Phase 2 (10) → Phase 3 (17) → Phase 4 (12) → Phase 5 (15) → Phase 6 (14) = 70 tasks

**MVP Tasks**: 29 tasks (Phases 1-3: Setup + Foundational + US1 Due Dates)

---

## Next Steps

1. **Start Implementation**: Begin with Phase 1 (Setup) tasks T001-T002
2. **Follow TDD**: Write tests before implementation for each user story
3. **Validate Checkpoints**: Test story independence at each phase completion
4. **Test Migration**: Verify Phase I tasks auto-upgrade with defaults
5. **Run Tests Frequently**: `pytest tests/ -v --cov=src` after logical units
6. **Update Progress**: Check off completed tasks in this file
7. **Commit Regularly**: After each story or logical unit
8. **Final Validation**: Complete Phase 6 with full acceptance testing

**Ready to begin**: T001 (Verify Python datetime module availability)

**Command to run tests**: `pytest tests/ -v --cov=src --cov-report=html`

**Command to test specific story**: `pytest tests/ -k "due_date" -v` (replace with feature)

**Command to test performance**: `pytest tests/integration/ -k "1000" -v`
