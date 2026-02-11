---
id: 003
title: Advanced Features Task Breakdown
stage: tasks
date: 2026-02-08
surface: agent
model: claude-sonnet-4-5-20250929
feature: advanced-features
branch: 003-advanced-features
user: human
command: /sp.tasks
labels: ["tasks", "breakdown", "advanced-features", "due-dates", "recurring-tasks", "notifications"]
links:
  spec: specs/003-advanced-features/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/003-advanced-features/tasks.md
tests:
  - N/A (task breakdown phase)
---

## Prompt

/sp.tasks

## Response snapshot

Generated comprehensive task breakdown for CLI Todo App Advanced Level features with 70 tasks organized by user story.

**Task Breakdown Structure**:
- **Phase 1**: Setup (2 tasks) - Verify dependencies and create backup
- **Phase 2**: Foundational (10 tasks) - Extend Task entity with due_date, recurrence_type, add validation/calculation methods
- **Phase 3**: US1 Due Dates (17 tasks, P1) 🎯 MVP - Due date management and sorting
- **Phase 4**: US2 Notifications (12 tasks, P2) - CLI reminders on startup and after actions
- **Phase 5**: US3 Recurring Tasks (15 tasks, P3) - Auto-regenerate tasks on completion
- **Phase 6**: Polish (14 tasks) - Integration, edge cases, performance, documentation

**Key Metrics**:
- **Total**: 70 tasks
- **Parallelizable**: 36 tasks (51.4%)
- **MVP**: 29 tasks (Phases 1-3)
- **Critical Path**: Sequential through all 6 phases

**User Story Organization**:
- **US1 (P1)**: 17 tasks - Due date and sorting infrastructure
  - 5 unit tests (date parsing, validation, comparison methods)
  - 12 implementation tasks (domain, use cases, formatters, CLI prompts, repository sort)
  - **Independent Test**: Add 5 tasks with varied due dates, sort, verify order

- **US2 (P2)**: 12 tasks - Notification system
  - 2 unit tests (CheckDueTasks use case, filtering logic)
  - 10 implementation tasks (CheckDueTasks use case, formatters, CLI notifications, main.py integration)
  - **Independent Test**: Create overdue/due-today tasks, restart app, verify notifications

- **US3 (P3)**: 15 tasks - Recurring task automation
  - 4 unit tests (calculate_next_due_date, monthly edge cases, validation, HandleRecurrence use case)
  - 11 implementation tasks (HandleRecurrence use case, formatters, CLI prompts, MarkComplete integration)
  - **Independent Test**: Create daily recurring task, complete, verify next instance

**Architecture Implementation**:
1. **Domain Layer** (T003-T010): Task entity extensions
   - RecurrenceType enum
   - due_date, recurrence_type fields
   - Validation methods (_validate_due_date, _validate_recurrence_type)
   - Comparison methods (is_overdue, is_due_today, is_due_tomorrow)
   - Calculation method (calculate_next_due_date with monthly edge cases)
   - Update methods (update_due_date, update_recurrence)
   - Serialization updates (to_dict, from_dict with backward compatibility)

2. **Application Layer** (T018-T019, T032-T033, T046, T053):
   - CheckDueTasks use case (categorize by urgency)
   - HandleRecurrence use case (generate next instance)
   - DueTasksResult DTO (overdue, due_today, due_tomorrow)
   - Extend existing use cases (AddTask, UpdateTask, MarkComplete)

3. **Infrastructure Layer** (T011, T027):
   - UV repository migration for backward compatibility
   - sort_by_due_date() method (custom sort key)

4. **Interface Layer** (T020-T026, T028, T034-T040, T047-T052, T054-T055):
   - Formatters: format_due_date(), format_recurrence(), format_notification_summary()
   - CLI helpers: _parse_due_date_input(), _parse_due_time_input(), _parse_recurrence_input()
   - CLI handlers: Update _handle_add_task(), _handle_update_task()
   - Notification display: _display_notifications() method
   - Main initialization: Inject new use cases

5. **Testing Layer** (T013-T017, T029-T031, T041-T045, T056-T066, T068-T070):
   - Unit tests for validation, calculation, comparison logic
   - Integration tests for CLI flows
   - Edge case tests (monthly dates, notification overload, validation errors)
   - Performance tests (1000 tasks)
   - Backward compatibility tests

**Dependency Management**:
- Phase 2 is BLOCKING - all user stories depend on Task entity extensions
- US2 and US3 both depend on US1 (need due dates to exist)
- Parallel opportunities identified within each phase (36 tasks can run in parallel)

**Test-First Approach**:
- 23 test tasks total (T013-T017, T030-T031, T042-T045 for unit; T029, T041, T056-T066 for integration)
- Tests written BEFORE implementation per TDD methodology
- Each user story has independent test coverage

**Backward Compatibility**:
- T011: Migration method adds default values (due_date=None, recurrence_type=None)
- T010: from_dict() uses .get() with defaults
- T061: Integration test validates Phase I tasks work unchanged

## Outcome

- ✅ Impact: Complete task breakdown ready for implementation; 70 tasks across 6 phases; 3 independently testable user stories with clear checkpoints
- 🧪 Tests: 23 test tasks included (unit tests for validation/calculation, integration tests for CLI flows, edge case tests, performance tests)
- 📁 Files: Created tasks.md with strict checklist format (checkbox + ID + [P] + [Story] + file path for all 70 tasks)
- 🔁 Next prompts: `/sp.implement` to execute TDD implementation starting with Phase 1 Setup
- 🧠 Reflection: Task organization by user story enables independent delivery (MVP = US1 only). 51% parallelizable tasks maximize development efficiency. Foundational phase (T003-T012) properly identified as blocking prerequisite for all stories.

## Evaluation notes (flywheel)

- Failure modes observed: None - all tasks follow strict format; all user stories mapped to concrete implementation tasks
- Graders run and results (PASS/FAIL): PASS - Format validation confirmed (all tasks have checkbox, ID, file paths); dependency graph validated
- Prompt variant (if applicable): Standard /sp.tasks workflow with TDD test-first approach
- Next experiment (smallest change to try): Execute T001-T012 (Setup + Foundational) first to establish base for all user stories; validate backward compatibility with existing Phase I tests
