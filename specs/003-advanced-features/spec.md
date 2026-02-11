# Feature Specification: CLI Todo App - Advanced Level (Intelligent Features)

**Feature Branch**: `003-advanced-features`
**Created**: 2026-02-08
**Status**: Draft
**Input**: User description: "Phase I: CLI Todo App — Advanced Level (Intelligent Features) - Extend with recurring tasks and due dates/time reminders for task automation and time management"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Due Dates and Due Date Sorting (Priority: P1)

As a CLI user, I want to set a due date (and optional time) for each task and view tasks sorted by due date, so that I can track deadlines and prioritize time-sensitive work.

**Why this priority**: Due dates are fundamental to time management. Users need to know what needs to be done today vs. next week. This is the foundation that makes reminders (US2) meaningful. Without due dates, task urgency is subjective.

**Independent Test**: Can be fully tested by creating 5 tasks with different due dates (today, tomorrow, next week, past due, no due date), viewing the list sorted by due date, and verifying tasks appear in chronological order with clear date displays.

**Acceptance Scenarios**:

1. **Given** I am adding a new task, **When** I provide title, description, and set due date "2026-02-15", **Then** the task is created with that due date and displays the date in the task list
2. **Given** I am adding a task with a due date, **When** I also provide a time "14:30", **Then** the task stores both date and time and displays "Feb 15, 2:30 PM" format
3. **Given** I have tasks with various due dates, **When** I view the task list sorted by due date, **Then** tasks are ordered chronologically (past due first, then today, then future dates, then no due date last)
4. **Given** I have an existing task, **When** I update its due date from "Feb 15" to "Feb 20", **Then** the due date change is reflected in the task list and sorting
5. **Given** I am adding a task, **When** I don't specify a due date, **Then** the task is created with no due date (null/empty) and appears at the end of due-date-sorted lists
6. **Given** today is Feb 8, **When** I view tasks with due date "Feb 7", **Then** overdue tasks are visually distinct (e.g., marked with "OVERDUE" or colored indicator)

---

### User Story 2 - Due Date Notifications/Reminders (Priority: P2)

As a CLI user, I want to receive CLI notifications when tasks are due or overdue, so that I'm reminded of upcoming deadlines without manually checking each task.

**Why this priority**: Notifications transform passive due dates into active reminders. Users need proactive alerts when deadlines approach. This depends on US1 (due dates must exist first) but is secondary because users can manually check sorted lists.

**Independent Test**: Can be fully tested by creating tasks due today/tomorrow/overdue, restarting the CLI app, and verifying that notification messages appear on startup listing tasks requiring attention.

**Acceptance Scenarios**:

1. **Given** I have a task due today at 2:00 PM and current time is 1:45 PM, **When** I start the CLI app or complete another action, **Then** I see a notification message "⏰ Reminder: 'Task Title' is due in 15 minutes"
2. **Given** I have a task due today (no specific time), **When** I start the CLI app, **Then** I see a notification "📅 Due Today: 'Task Title' is due today"
3. **Given** I have a task with due date yesterday, **When** I start the CLI app, **Then** I see a notification "🚨 OVERDUE: 'Task Title' was due yesterday"
4. **Given** I have multiple tasks due today and overdue, **When** I start the CLI app, **Then** I see a consolidated notification listing all urgent tasks grouped by status
5. **Given** I complete a task that was due today, **When** the task is marked complete, **Then** it no longer appears in due date notifications
6. **Given** I have tasks due in the future (not today/tomorrow), **When** I start the CLI app, **Then** no notification is shown (only due today, tomorrow, or overdue generate alerts)

---

### User Story 3 - Recurring Tasks (Priority: P3)

As a CLI user, I want to mark tasks as recurring (daily, weekly, monthly) so that routine tasks automatically reappear after completion, saving me from manually re-creating them.

**Why this priority**: Recurring tasks automate repetitive workflows (e.g., "Daily standup notes", "Weekly grocery shopping"). This is powerful for productivity but less critical than basic due dates and reminders. Users can manually re-create tasks if needed.

**Independent Test**: Can be fully tested by creating a daily recurring task "Daily report", marking it complete, and verifying a new instance is automatically created with the next due date (tomorrow).

**Acceptance Scenarios**:

1. **Given** I am adding a new task, **When** I mark it as "Daily recurring" and set start date "Feb 8", **Then** the task is created with recurrence metadata stored
2. **Given** I have a daily recurring task with due date "Feb 8", **When** I mark it complete on Feb 8, **Then** a new instance is created with due date "Feb 9" and the completed task is archived/hidden
3. **Given** I have a weekly recurring task with due date "Feb 8 (Monday)", **When** I mark it complete, **Then** a new instance is created with due date "Feb 15 (next Monday)"
4. **Given** I have a monthly recurring task with due date "Feb 8", **When** I mark it complete, **Then** a new instance is created with due date "Mar 8"
5. **Given** I have a recurring task in the task list, **When** I view the task, **Then** it displays a recurring indicator (e.g., "🔁 Daily", "🔁 Weekly", "🔁 Monthly")
6. **Given** I have a recurring task, **When** I update it to non-recurring, **Then** the recurrence is removed and no new instances are created after completion
7. **Given** I have a recurring task, **When** I update its recurrence frequency from Daily to Weekly, **Then** future instances use the new frequency

---

### Edge Cases

- **Past due date entry**: What happens when user sets due date in the past? → Accept the date and immediately mark as overdue with warning message
- **Invalid date format**: What happens when user enters "Feb 30" or "2026-13-01"? → Display validation error with expected format (YYYY-MM-DD or MM/DD/YYYY)
- **Time without date**: What happens when user provides time but no date? → Display error requiring date if time is specified
- **Recurring task without due date**: What happens when user marks task as recurring but provides no initial due date? → Display error requiring due date for recurring tasks
- **Multiple recurring tasks due same day**: What happens when daily task and weekly task both due today? → Both appear in task list and notifications (handle independently)
- **Recurring task edge dates**: What happens with monthly recurring task created on Jan 31 when Feb has 28 days? → Use last day of month (Feb 28/29) as next due date
- **Notification overload**: What happens when user has 20 overdue tasks? → Group notifications with summary (e.g., "🚨 You have 20 overdue tasks. View full list?")
- **Timezone handling**: What time zone is used for due dates/times? → Use system local time (no timezone conversion in Phase I CLI)
- **Recurring task deletion**: What happens when user deletes a recurring task? → Confirm deletion, remove task and prevent future instances from being created
- **Marking recurring task complete before due date**: What happens when user completes recurring task early (e.g., completes Feb 10 task on Feb 8)? → Create next instance based on original due date (Feb 11), not completion date

## Requirements *(mandatory)*

### Functional Requirements

**Due Dates**:
- **FR-001**: System MUST allow users to set a due date when creating or updating a task
- **FR-002**: System MUST support date-only due dates (YYYY-MM-DD format)
- **FR-003**: System MUST support optional time for due dates (HH:MM format in 12-hour or 24-hour)
- **FR-004**: System MUST validate date formats and reject invalid dates (e.g., Feb 30, month 13)
- **FR-005**: System MUST allow tasks with no due date (null/empty due date)
- **FR-006**: System MUST display due dates in readable format in task list (e.g., "Feb 15", "Feb 15, 2:30 PM")
- **FR-007**: System MUST allow users to update or remove due dates from existing tasks
- **FR-008**: System MUST persist due date information throughout the session (UV storage)

**Due Date Sorting**:
- **FR-009**: System MUST allow users to sort tasks by due date
- **FR-010**: System MUST order tasks chronologically when sorted by due date (earliest first)
- **FR-011**: System MUST place overdue tasks at the top of due-date-sorted lists
- **FR-012**: System MUST place tasks with no due date at the bottom of due-date-sorted lists
- **FR-013**: System MUST visually indicate overdue tasks (e.g., "OVERDUE" label or colored text)

**Due Date Notifications/Reminders**:
- **FR-014**: System MUST display notifications when tasks are due today
- **FR-015**: System MUST display notifications when tasks are overdue
- **FR-016**: System MUST display notifications when tasks are due within 24 hours (tomorrow)
- **FR-017**: System MUST show notifications on CLI app startup
- **FR-018**: System MUST show notifications after completing a task (to surface next urgent task)
- **FR-019**: System MUST group notifications by urgency (overdue > due today > due tomorrow)
- **FR-020**: System MUST exclude completed tasks from notifications
- **FR-021**: System MUST format notifications with clear indicators (e.g., 🚨 for overdue, 📅 for due today, ⏰ for time-specific)

**Recurring Tasks**:
- **FR-022**: System MUST allow users to mark tasks as recurring when creating or updating
- **FR-023**: System MUST support three recurrence frequencies: Daily, Weekly, Monthly
- **FR-024**: System MUST require a due date for recurring tasks
- **FR-025**: System MUST automatically create new task instance when recurring task is marked complete
- **FR-026**: System MUST calculate next due date based on recurrence frequency (daily +1 day, weekly +7 days, monthly +1 month)
- **FR-027**: System MUST hide/archive completed recurring tasks (show only active instance)
- **FR-028**: System MUST display recurring indicator in task list (e.g., 🔁 Daily, 🔁 Weekly, 🔁 Monthly)
- **FR-029**: System MUST allow users to update recurrence frequency of existing recurring tasks
- **FR-030**: System MUST allow users to convert recurring tasks to one-time tasks
- **FR-031**: System MUST handle edge cases for monthly recurrence (e.g., Jan 31 → Feb 28/29)
- **FR-032**: System MUST persist recurrence metadata throughout the session (UV storage)

**Backward Compatibility**:
- **FR-033**: System MUST maintain all Phase I Basic features (add, view, update, delete, mark complete)
- **FR-034**: System MUST maintain all Phase I Intermediate features (priorities, tags, search, filter, sort)
- **FR-035**: System MUST allow tasks created in previous phases (without due dates/recurrence) to coexist with new tasks

### Key Entities

- **Task**: Represents a todo item with title, description, completion status, priority, tags, **due_date (new)**, **due_time (new, optional)**, **recurrence_type (new, optional: null|'daily'|'weekly'|'monthly')**, created_at, updated_at
- **Recurrence Metadata**: Represents recurrence configuration including frequency (daily/weekly/monthly), original start date, next due date calculation logic

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can set a due date for a task and see it displayed in the task list within 3 seconds
- **SC-002**: Users can sort tasks by due date and see overdue tasks at the top of the list within 1 second
- **SC-003**: Users see due date notifications on app startup within 2 seconds, listing all tasks due today or overdue
- **SC-004**: Users can create a recurring task (daily/weekly/monthly), complete it, and verify a new instance is created with correct next due date within 5 seconds
- **SC-005**: System handles 1000 tasks with due dates and recurrence without performance degradation (<300ms for sort/filter operations)
- **SC-006**: 90% of users successfully set due dates and understand recurring tasks on first attempt (measured by task creation success rate)
- **SC-007**: Time-related operations (due date checks, notification generation) complete within 200ms
- **SC-008**: Users can identify overdue tasks at a glance (visual distinction in task list and notifications)
- **SC-009**: Recurring task automation reduces manual task re-creation by 100% for routine tasks
- **SC-010**: All Phase I Basic and Intermediate features remain fully functional with 100% backward compatibility

### User Experience Outcomes

- **UX-001**: Due date display format is intuitive and easy to read (e.g., "Today", "Tomorrow", "Feb 15")
- **UX-002**: Notifications are non-intrusive but clearly visible (CLI text-based notifications at startup)
- **UX-003**: Recurring task indicators are immediately recognizable (e.g., 🔁 symbol)
- **UX-004**: Overdue tasks are prominently highlighted (color, symbol, or ALL CAPS label)
- **UX-005**: CLI menu is logically organized with new features integrated naturally alongside existing options

## Assumptions *(mandatory)*

1. **Timezone**: All dates and times use system local time (no timezone conversion or UTC handling required in Phase I)
2. **Date Format**: Primary date format is YYYY-MM-DD (ISO 8601) with MM/DD/YYYY as alternative; display format is human-readable (e.g., "Feb 15, 2026")
3. **Time Format**: Support both 12-hour (2:30 PM) and 24-hour (14:30) time input; display in 12-hour format with AM/PM
4. **Notification Frequency**: Notifications shown only on app startup and after task completion (not continuous background notifications)
5. **Recurring Task Completion**: Only the active (current) instance of a recurring task is visible; completed instances are hidden/archived
6. **UV Storage Capacity**: UV (User Variables) can store all task metadata including due dates and recurrence info for typical usage (up to 1000 tasks)
7. **Recurrence Start Date**: Recurring tasks use the initial due date as the start date for calculating future instances
8. **Same-Day Recurrence**: If user completes a daily recurring task and immediately recreates it, the new instance is due tomorrow (not same day)
9. **CLI Session Persistence**: All data persists only within the CLI session (no persistence across app restarts in Phase I)
10. **No External Calendar Integration**: Phase I CLI is standalone (no Google Calendar, Outlook, or iCal sync)

## Out of Scope *(mandatory)*

1. **Custom Recurrence Patterns**: No support for complex patterns like "every 2nd Tuesday" or "first Monday of each month" (Phase II feature)
2. **Recurrence End Dates**: No support for "repeat until [date]" or "repeat 10 times" (Phase II feature)
3. **Snooze Functionality**: No ability to snooze reminders or postpone due dates temporarily (Phase II feature)
4. **Background Notifications**: No continuous monitoring or system tray notifications (CLI startup only)
5. **Time Zone Conversion**: No support for multiple time zones or UTC handling (Phase II feature)
6. **Natural Language Date Parsing**: No support for "tomorrow", "next Monday", "in 3 days" (must use explicit dates)
7. **Calendar View**: No monthly calendar visualization or grid view (Phase II feature)
8. **Task Dependencies**: No "Task B due after Task A completes" logic (Phase II feature)
9. **Email/SMS Reminders**: No external notification channels (CLI-only in Phase I)
10. **Recurring Task Templates**: No ability to save recurring task patterns as reusable templates (Phase II feature)
11. **Subtasks**: No ability to break recurring tasks into subtasks (Phase II feature)
12. **Collaborative Features**: No shared recurring tasks or team due dates (Phase II and later)
13. **Mobile App Sync**: No mobile app or cross-device synchronization (Phase II and later)
14. **Database Persistence**: No PostgreSQL, SQLite, or file-based persistence (in-memory UV only)
15. **Web Interface**: No browser-based UI (Phase II handles this)

## External Dependencies *(optional)*

- **Python datetime module**: Required for date/time parsing, validation, and calculations
- **Python timedelta**: Required for recurrence date arithmetic (add days/weeks/months)
- **System Clock**: CLI relies on system clock for "current date/time" to determine overdue tasks and notifications
- **UV (User Variables)**: CLI-specific in-memory storage mechanism (no external dependencies)

## Success Metrics *(optional)*

- **Adoption Rate**: % of users who set at least one due date within first 10 tasks created
- **Recurrence Usage**: % of users who create at least one recurring task
- **Notification Engagement**: % of users who act on due date notifications (complete or update tasks shown in alerts)
- **Feature Interaction**: Average number of due-date-sorted views per session
- **Error Rate**: % of invalid date inputs (target <5%)
- **Performance**: 99th percentile response time for due date operations <500ms
