---
id: 002
title: Advanced Features Implementation Plan
stage: plan
date: 2026-02-08
surface: agent
model: claude-sonnet-4-5-20250929
feature: advanced-features
branch: 003-advanced-features
user: human
command: /sp.plan
labels: ["planning", "architecture", "advanced-features", "due-dates", "recurring-tasks"]
links:
  spec: specs/003-advanced-features/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/003-advanced-features/plan.md
  - specs/003-advanced-features/research.md
  - specs/003-advanced-features/data-model.md
  - specs/003-advanced-features/quickstart.md
  - specs/003-advanced-features/contracts/README.md
tests:
  - N/A (planning phase)
---

## Prompt

/sp.plan Phase I: CLI Todo App — Advanced Level (Intelligent Features)

Objective:
Enhance the Phase I CLI Todo application with **Intelligent Features** to enable automated task management and time awareness, fully in-memory using UV (User Variables), while keeping all existing Basic and Intermediate features functional.

Tasks Breakdown:

1. **Add Recurring Tasks Feature**
   - Extend task data structure in UV to include:
     - `recurring` field (frequency: daily, weekly, monthly)
     - `next_due_date` field to track next occurrence
   - Update Add Task flow:
     - Prompt user to optionally set recurrence frequency
     - Validate recurrence input
   - Update Update Task flow:
     - Allow modifying recurrence settings
   - After marking a recurring task as complete:
     - Automatically generate the next occurrence
     - Update `next_due_date` accordingly
   - Display recurring status in View Task List:
     - Indicate which tasks are recurring
     - Show next scheduled date

2. **Add Due Dates & Time Reminders**
   - Extend task data structure in UV to include:
     - `due_date` (date)
     - `due_time` (optional time)
   - Update Add Task and Update Task flows:
     - Prompt user to optionally enter due date and time
     - Validate input format
   - CLI Reminder System:
     - On app start or after any user action, check tasks with due date/time
     - Display reminder message in CLI for tasks due today or overdue
   - Optional: sort tasks by due date when user selects "View Tasks"

3. **CLI Menu & Navigation**
   - Update main CLI menu to include:
     - Add/Update/Delete/Mark/View (existing)
     - Search/Filter/Sort (Intermediate Level)
     - Recurring Tasks & Due Dates
   - Ensure intuitive navigation
   - Validate user inputs for new features

4. **UV State Management**
   - Ensure all new fields (`recurring`, `next_due_date`, `due_date`, `due_time`) are stored in UV variables
   - Maintain consistency of UV state across all CLI interactions
   - Preserve all Basic and Intermediate task data in UV

5. **Testing & Validation**
   - Verify all Basic and Intermediate Level features remain functional
   - Test recurring tasks:
     - Completing a task correctly generates next occurrence
     - `next_due_date` updates accurately
   - Test due dates & reminders:
     - Tasks due today show reminders in CLI
     - Sorting by due date works correctly
   - Validate CLI display shows all task metadata: ID, title, description, completion, priority, tags, recurrence, due dates

Constraints:
- No manual code writing; all code generated via Claude Code
- Fully in-memory (UV)
- Python 3.13+ CLI compatible
- Follow clean architecture and modular structure

Not building:
- Web interface, API, database persistence
- AI chatbot interface (Phase III handles this)
- Deployment to Kubernetes or cloud
- Multi-user authentication

## Response snapshot

Created comprehensive implementation plan for CLI Todo App Advanced Level features with architectural design and detailed research.

**Planning Artifacts Created**:
1. **plan.md** (651 lines): Complete implementation plan with:
   - Technical context (Python 3.13+, datetime module, UV storage)
   - Constitution check (all 6 gates PASSED)
   - Phase 0 research (5 research tasks resolved)
   - Phase 1 data model (Task entity extensions, use cases, function signatures)
   - Architecture decisions (5 ADs documented)
   - Task breakdown preview (70 tasks across 6 phases)

2. **research.md**: Consolidated research findings:
   - RF-001: Date/time parsing using `datetime.strptime()`
   - RF-002: Recurrence calculation with `timedelta` + custom monthly logic
   - RF-003: Notification display strategy (startup + post-completion)
   - RF-004: Due date comparison logic (`.date()` vs full datetime)
   - RF-005: UV schema evolution (`.get()` with defaults, no migration)

3. **data-model.md**: Entity definitions and extensions:
   - Task entity extended with `due_date`, `recurrence_type` fields
   - New methods: `is_overdue()`, `is_due_today()`, `calculate_next_due_date()`
   - RecurrenceType enum (DAILY, WEEKLY, MONTHLY)
   - DueTasksResult DTO for notification categorization
   - Validation matrix and backward compatibility table

4. **quickstart.md**: 7 integration scenarios demonstrating:
   - Add task with due date
   - Add recurring task
   - View notifications on startup
   - Complete recurring task (auto-generate next instance)
   - Sort by due date
   - Update task to add due date
   - Monthly edge case (Jan 31 → Feb 28)

5. **contracts/**: N/A (CLI has no external API contracts)

**Key Architecture Decisions**:
- AD-001: Store due dates as `datetime` objects, serialize to ISO 8601
- AD-002: Eager recurrence (generate next instance on completion)
- AD-003: Notification triggers (startup + after completion)
- AD-004: Monthly edge cases (use last day of next month)
- AD-005: Backward compatibility (optional fields with None defaults)

**Technical Approach**:
- Extend Task entity in `src/domain/entities.py` with due_date, recurrence_type
- Add CheckDueTasks and HandleRecurrence use cases
- Extend formatters with format_due_date(), format_recurrence()
- Update CLI prompts for due date/recurrence input
- Display notifications before main menu (non-blocking)
- No external dependencies (Python standard library only)

**Constitution Validation**: ✅ ALL GATES PASSED
- Spec-driven development ✓
- AI-assisted implementation ✓
- UV state management ✓
- Clean architecture ✓
- Phase continuity (backward compatible) ✓
- Testing standards ✓

## Outcome

- ✅ Impact: Complete implementation plan ready for task generation; 5 architecture decisions documented; 5 research findings consolidated; 70 tasks previewed
- 🧪 Tests: Planning phase includes test strategy (unit tests for validation/calculation, integration tests for CLI flows, backward compatibility tests)
- 📁 Files: Created plan.md (651 lines), research.md, data-model.md, quickstart.md, contracts/README.md
- 🔁 Next prompts: `/sp.tasks` for detailed task breakdown with test-first approach, `/sp.implement` for TDD implementation
- 🧠 Reflection: Plan maintains clean architecture by extending existing layers (domain, application, infrastructure, interface). Zero external dependencies. Backward compatibility guaranteed via optional fields with None defaults.

## Evaluation notes (flywheel)

- Failure modes observed: None - all constitution gates passed; no technical blockers identified
- Graders run and results (PASS/FAIL): PASS - Constitution Check validated; performance targets confirmed achievable
- Prompt variant (if applicable): Standard /sp.plan workflow with comprehensive research phase
- Next experiment (smallest change to try): Proceed to /sp.tasks to generate TDD-focused task breakdown; validate monthly recurrence edge case handling with unit tests first
