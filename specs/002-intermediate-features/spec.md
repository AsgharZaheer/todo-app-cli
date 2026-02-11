# Feature Specification: CLI Todo App - Intermediate Features

**Feature Branch**: `002-intermediate-features`
**Created**: 2026-02-08
**Status**: Draft
**Input**: User description: "Phase I: CLI Todo App — Intermediate Level (Organization & Usability) - Enhance existing CLI with priorities, tags/categories, search, filter, and sort features"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Task Prioritization (Priority: P1)

As a CLI user, I want to assign priority levels (High, Medium, Low) to my tasks and see priority indicators in the task list, so that I can focus on the most important work first.

**Why this priority**: Priority management is the most critical organizational feature. Users naturally think in terms of task urgency, and without priorities, the todo list lacks actionable structure for decision-making.

**Independent Test**: Can be fully tested by adding 3 tasks with different priorities (high, medium, low), viewing the list to verify priority indicators appear, and changing a task's priority to confirm updates work correctly.

**Acceptance Scenarios**:

1. **Given** I am adding a new task, **When** I provide title, description, and select priority "High", **Then** the task is created with high priority and displayed with a high-priority indicator
2. **Given** I have tasks with mixed priorities, **When** I view the task list, **Then** each task displays its priority level clearly (H/M/L or High/Medium/Low)
3. **Given** I have an existing task with Medium priority, **When** I update its priority to High, **Then** the priority change is reflected in the task list
4. **Given** I am adding a task, **When** I don't specify a priority, **Then** the task is created with default Medium priority
5. **Given** tasks are displayed, **When** priority indicators are shown, **Then** high-priority tasks are visually distinct from medium and low priority tasks

---

### User Story 2 - Task Tagging and Categories (Priority: P2)

As a CLI user, I want to assign multiple tags/categories (e.g., Work, Home, Personal, Urgent) to my tasks and see tags in the task list, so that I can organize tasks by context and life areas.

**Why this priority**: Tags enable flexible organization beyond linear priority. Users need to group tasks by context (work vs personal), location (home vs office), or project. This is secondary to priority but essential for usable organization.

**Independent Test**: Can be fully tested by adding tasks with different tag combinations (single tag, multiple tags, no tags), viewing the list to verify tags display correctly, and modifying task tags to confirm updates persist.

**Acceptance Scenarios**:

1. **Given** I am adding a new task, **When** I assign tags "Work, Urgent", **Then** the task is created with both tags associated
2. **Given** I have tasks with various tags, **When** I view the task list, **Then** each task displays its assigned tags in a readable format (e.g., [Work] [Urgent])
3. **Given** I have a task with tags "Work, Project-A", **When** I update the tags to "Work, Project-B", **Then** the tag change is reflected in the task list
4. **Given** I am adding a task, **When** I don't specify any tags, **Then** the task is created with no tags (empty tags list)
5. **Given** I am managing tags, **When** I add a tag with special characters or spaces, **Then** the system handles it gracefully (e.g., "Project Alpha", "Bug-Fix #42")

---

### User Story 3 - Task Search (Priority: P3)

As a CLI user, I want to search for tasks by entering keywords that match task titles or descriptions, so that I can quickly find specific tasks in a large list without scrolling.

**Why this priority**: Search becomes valuable when task lists grow beyond 10-20 items. It's less critical than organization (priorities/tags) but significantly improves usability for active users with many tasks.

**Independent Test**: Can be fully tested by creating 10 tasks with varied titles/descriptions, searching for a specific keyword (e.g., "report"), and verifying only matching tasks are displayed.

**Acceptance Scenarios**:

1. **Given** I have 10 tasks with various titles, **When** I search for keyword "report", **Then** only tasks with "report" in title or description are displayed
2. **Given** I search for a keyword, **When** no tasks match the search term, **Then** I see a message indicating no results found
3. **Given** I search for "grocery", **When** tasks with "grocery", "Grocery", or "GROCERY" exist, **Then** the search is case-insensitive and returns all matches
4. **Given** I have tasks with descriptions containing my search term, **When** I search, **Then** tasks matching in either title OR description are returned
5. **Given** search results are displayed, **When** I want to return to full list, **Then** I can clear the search and view all tasks again

---

### User Story 4 - Task Filtering (Priority: P2)

As a CLI user, I want to filter tasks by completion status (complete/incomplete), priority level, or tag/category, so that I can focus on specific subsets of my task list (e.g., only incomplete high-priority work tasks).

**Why this priority**: Filtering is highly valuable for focused work sessions. Users often need to see "just my incomplete tasks" or "just my high-priority work items". Combined with tagging (US2), this provides powerful organization capabilities.

**Independent Test**: Can be fully tested by creating 10 tasks with mixed statuses, priorities, and tags, then applying different filters (incomplete only, high priority only, work tag only) and verifying only matching tasks appear.

**Acceptance Scenarios**:

1. **Given** I have 10 tasks with mixed completion statuses, **When** I filter by "Incomplete", **Then** only incomplete tasks are displayed
2. **Given** I have tasks with various priorities, **When** I filter by "High Priority", **Then** only high-priority tasks are displayed
3. **Given** I have tasks with multiple tags, **When** I filter by tag "Work", **Then** only tasks tagged with "Work" are displayed
4. **Given** I apply multiple filters (e.g., Incomplete AND High Priority), **When** viewing the list, **Then** only tasks matching ALL filter criteria are displayed
5. **Given** I have active filters applied, **When** I want to see all tasks again, **Then** I can clear all filters and return to the complete unfiltered list
6. **Given** filters are applied and no tasks match, **When** viewing the list, **Then** I see a message indicating no tasks match the current filters

---

### User Story 5 - Task Sorting (Priority: P3)

As a CLI user, I want to sort my task list by priority (high to low), alphabetically by title, or by creation date, so that I can view tasks in the order most useful for my current workflow.

**Why this priority**: Sorting enhances browsing experience but is less critical than filtering. Users can work effectively with unsorted lists if they have search and filter. However, sorting by priority is valuable for quick daily reviews.

**Independent Test**: Can be fully tested by creating 5 tasks with varied priorities and titles, then selecting different sort options (by priority, by title, by date) and verifying the display order changes correctly.

**Acceptance Scenarios**:

1. **Given** I have tasks with mixed priorities (High, Medium, Low), **When** I sort by priority, **Then** tasks are displayed in order: High priority first, Medium second, Low last
2. **Given** I have tasks with various titles, **When** I sort alphabetically by title, **Then** tasks are displayed in A-Z order regardless of ID
3. **Given** I have tasks created at different times, **When** I sort by creation date (newest first), **Then** recently created tasks appear at the top
4. **Given** I have sorting applied, **When** I add a new task, **Then** the list remains sorted according to the current sort setting
5. **Given** I have a sort setting active, **When** I want to return to default order (by ID), **Then** I can clear sorting and see tasks in ID order

---

### Edge Cases

- **Empty tag input**: What happens when user provides empty string for tags? → Accept as "no tags" and create task with empty tag list
- **Duplicate tags**: What happens when user assigns same tag twice (e.g., "Work, Work")? → Deduplicate tags automatically, store only unique values
- **Tag case sensitivity**: Are "work" and "Work" the same tag? → Treat as case-insensitive (normalize to lowercase for storage, display as entered)
- **Search with no matches**: What happens when search returns zero results? → Display "No tasks match your search" message with option to clear search
- **Multiple filters active**: What happens when filters result in empty set? → Display "No tasks match the current filters" with filter summary and clear option
- **Sort stability**: When tasks have same priority/title, what determines secondary order? → Use task ID as tiebreaker (stable sort)
- **Filter/search combination**: Can users search within filtered results? → Yes, search operates on currently filtered set
- **Very long tag names**: What happens with 50-character tag names? → Enforce tag length limit (20 characters per tag), display validation error if exceeded
- **Maximum tags per task**: What happens if user assigns 20 tags to one task? → Enforce limit of 10 tags per task, display validation error if exceeded
- **Priority validation**: What happens if user enters invalid priority? → Display error with valid options (High/H, Medium/M, Low/L), default to Medium if unclear

## Requirements *(mandatory)*

### Functional Requirements

**Task Prioritization**:
- **FR-001**: System MUST support three priority levels: High, Medium, Low
- **FR-002**: System MUST allow users to assign priority when creating a task
- **FR-003**: System MUST allow users to update priority of existing tasks
- **FR-004**: System MUST default to Medium priority if user doesn't specify during creation
- **FR-005**: System MUST display priority indicators in task list (e.g., [H], [M], [L] or High/Medium/Low)
- **FR-006**: System MUST persist priority information throughout the session (UV storage)

**Task Tagging**:
- **FR-007**: System MUST allow users to assign zero or more tags to each task
- **FR-008**: System MUST support multiple tags per task (up to 10 tags maximum)
- **FR-009**: System MUST enforce tag length limit of 20 characters per tag
- **FR-010**: System MUST treat tags as case-insensitive (normalize to lowercase for matching)
- **FR-011**: System MUST automatically deduplicate tags (store only unique tags per task)
- **FR-012**: System MUST display tags in task list in a readable format (e.g., [Work] [Urgent])
- **FR-013**: System MUST allow users to add, remove, or replace tags on existing tasks

**Search Functionality**:
- **FR-014**: System MUST allow users to search tasks by entering keywords
- **FR-015**: System MUST search in both title and description fields
- **FR-016**: System MUST perform case-insensitive search
- **FR-017**: System MUST display only tasks matching the search keyword
- **FR-018**: System MUST display "No results" message when search returns zero matches
- **FR-019**: System MUST allow users to clear search and return to full task list

**Filter Functionality**:
- **FR-020**: System MUST allow users to filter tasks by completion status (complete/incomplete)
- **FR-021**: System MUST allow users to filter tasks by priority level (High/Medium/Low)
- **FR-022**: System MUST allow users to filter tasks by tag/category
- **FR-023**: System MUST support multiple simultaneous filters (AND logic)
- **FR-024**: System MUST display filter summary when filters are active
- **FR-025**: System MUST allow users to clear all filters and return to full task list
- **FR-026**: System MUST display "No matches" message when filters return zero results

**Sort Functionality**:
- **FR-027**: System MUST allow users to sort tasks by priority (High → Medium → Low)
- **FR-028**: System MUST allow users to sort tasks alphabetically by title (A-Z)
- **FR-029**: System MUST allow users to sort tasks by creation date (newest first or oldest first)
- **FR-030**: System MUST use task ID as tiebreaker for stable sorting
- **FR-031**: System MUST persist sort setting throughout operations (new tasks appear in sorted order)
- **FR-032**: System MUST allow users to reset to default sort order (by task ID)

### Key Entities

- **Task** (enhanced from Phase I):
  - id (existing: unique numeric identifier)
  - title (existing: 1-200 characters)
  - description (existing: 0-2000 characters)
  - completed (existing: boolean status)
  - created_at (existing: timestamp)
  - updated_at (existing: timestamp)
  - **priority** (new: enum - High, Medium, Low; default: Medium)
  - **tags** (new: list of strings, 0-10 tags, each tag 1-20 characters)

- **SearchCriteria**:
  - keyword (string to search in title/description)
  - case_sensitive (boolean, default: False)

- **FilterCriteria**:
  - status_filter (optional: "complete", "incomplete", or None for all)
  - priority_filter (optional: High/Medium/Low or None for all)
  - tag_filter (optional: tag name or None for all)

- **SortCriteria**:
  - sort_by (enum: priority, title, created_at, id)
  - direction (enum: ascending, descending; default depends on sort_by)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can assign priority to a task in under 10 seconds (including reading priority options)
- **SC-002**: Users can assign multiple tags to a task in under 20 seconds
- **SC-003**: Search results appear instantly (< 200ms for up to 1000 tasks)
- **SC-004**: Filter operations complete in under 200ms for up to 1000 tasks
- **SC-005**: Sort operations complete in under 300ms for up to 1000 tasks
- **SC-006**: Users can find a specific task using search in under 30 seconds (vs scrolling through full list)
- **SC-007**: All new features accessible from CLI menu without reading documentation
- **SC-008**: Priority and tags are displayed clearly in task list without cluttering the view
- **SC-009**: Combined search + filter + sort operations return correct results every time
- **SC-010**: Task list remains responsive with intermediate features enabled (1000 tasks, multiple filters, active search)

### User Experience Outcomes

- **UX-001**: Priority levels are visually distinguishable at a glance (color coding or symbols: !!!/!!/!)
- **UX-002**: Tags are displayed compactly without excessive wrapping in task list
- **UX-003**: Active filters/search/sort settings are clearly indicated in the interface (status bar or header)
- **UX-004**: Users can quickly clear all filters/search/sort to return to default view
- **UX-005**: Search/filter operations don't modify task data (read-only queries)

## Assumptions *(mandatory)*

1. **Phase I Foundation**: Users have completed basic Phase I (001-cli-todo) with add, view, update, delete, mark complete operations
2. **Python Environment**: Python 3.13+ and custom UV module from Phase I are available
3. **Session Scope**: All data including priorities and tags are in-memory (lost on exit, consistent with Phase I)
4. **Single User**: One user operates CLI at a time (no concurrent access)
5. **Tag Naming**: Users understand tags should be short descriptive labels (not sentences)
6. **Priority Model**: Three-tier priority system (High/Medium/Low) is sufficient (no numeric priorities 1-10)
7. **Search Simplicity**: Simple keyword matching is sufficient (no regex, boolean operators, or full-text search)
8. **Filter Combinations**: AND logic for multiple filters is sufficient (no OR/NOT operators)
9. **Sort Persistence**: Sort setting persists for the session but doesn't affect underlying task IDs
10. **Backward Compatibility**: Existing Phase I tasks (without priority/tags) can be migrated (default priority: Medium, tags: empty list)

## Out of Scope *(mandatory)*

The following are explicitly excluded from this feature and may be addressed in Phase II or later:

1. **Due Dates & Reminders**: No time-based task management (scheduled for Phase V per constitution)
2. **Recurring Tasks**: No repeating task patterns (scheduled for Phase V)
3. **Subtasks/Hierarchies**: No task dependencies or parent-child relationships
4. **Custom Priority Levels**: No user-defined priorities beyond High/Medium/Low
5. **Tag Hierarchies**: No nested tags or tag categories (flat tag structure only)
6. **Saved Filters**: No ability to save filter combinations as presets
7. **Advanced Search**: No regex, wildcards, boolean operators (AND/OR/NOT in search)
8. **Multi-Column Sort**: No sorting by multiple fields simultaneously (e.g., priority then title)
9. **Tag Auto-Complete**: No suggestions based on existing tags
10. **Bulk Operations**: No ability to change priority/tags for multiple tasks at once
11. **Tag Colors**: No custom colors or icons for tags
12. **Priority-Based Reminders**: No notifications or alerts for high-priority tasks
13. **Search History**: No memory of previous searches
14. **Export Filtered Lists**: No ability to save search/filter results to file

## Dependencies *(optional - include if relevant)*

### External Dependencies

1. **Python 3.13+**: Core runtime (existing from Phase I)
2. **Custom UV Module**: State management (from Phase I `src/infrastructure/uv.py`)
3. **Standard Library**: `datetime`, `typing`, `enum` (for priority enum)

### Internal Dependencies

1. **Phase I Foundation**: All basic CRUD operations (add, view, update, delete, mark complete)
2. **Task Entity**: Existing Task entity from `src/domain/entities.py`
3. **ITaskRepository Interface**: Existing interface from `src/application/interfaces.py`
4. **UVRepository**: Existing UV-based repository from `src/infrastructure/uv_repository.py`
5. **CLI Framework**: Existing CLI menu from `src/interface/cli.py`

### Migration Requirements

- Existing Phase I tasks must be migrated to include priority (default: Medium) and tags (default: empty list)
- Task entity validation must be extended for priority and tags
- Repository interface must add methods for search, filter, and sort operations

## Technical Constraints *(optional - include if relevant)*

1. **No Manual Code Writing**: All implementation generated by Claude Code (constitutional requirement)
2. **UV Mandatory**: Continue using custom UV module for state management
3. **Clean Architecture**: Maintain Phase I architecture; add new features without violating layer boundaries
4. **Phase Continuity**: Ensure Phase II (web app) can extend these features without rewrites
5. **In-Memory Only**: No persistence across sessions (consistent with Phase I constraints)
6. **Performance**: Search/filter/sort must complete in <300ms for 1000 tasks
7. **Backward Compatibility**: Must not break existing Phase I functionality
8. **Testing**: TDD approach with unit and integration tests (constitutional requirement)

## Risks & Mitigations *(optional - include if relevant)*

### Identified Risks

1. **Risk**: Adding priorities and tags increases Task entity complexity and may affect existing Phase I tests
   - **Mitigation**: Use optional fields with defaults; ensure backward compatibility; update existing tests to handle new fields

2. **Risk**: Search/filter/sort operations may impact performance with 1000+ tasks
   - **Mitigation**: Use efficient algorithms (list comprehensions, built-in sorting); include performance tests; document performance limits

3. **Risk**: Multiple tags displayed in task list may clutter the interface
   - **Mitigation**: Limit display to first 3 tags with "..." indicator for more; truncate long tag names; provide "View Details" to see all tags

4. **Risk**: Filter/search/sort state management adds complexity to UV storage
   - **Mitigation**: Store current view settings separately from task data; clear state on exit; test state isolation

5. **Risk**: Combined search + filter + sort may produce confusing results
   - **Mitigation**: Display active settings clearly (status bar showing "Search: report | Filter: High Priority | Sort: A-Z"); provide "Clear All" option

## Acceptance Checklist *(mandatory - must be completed for spec approval)*

This checklist must be validated before proceeding to `/sp.plan`:

- [ ] All 5 user stories are independently testable
- [ ] Each user story has clear acceptance scenarios
- [ ] All functional requirements are testable and unambiguous
- [ ] Success criteria are measurable and technology-agnostic
- [ ] Assumptions are documented and realistic
- [ ] Out of scope items are explicitly listed
- [ ] No implementation details (except Phase I references) appear in requirements
- [ ] Edge cases are identified and handling approach is clear
- [ ] Key entities and their attributes are defined without implementation specifics
- [ ] No [NEEDS CLARIFICATION] markers remain (spec is complete)
- [ ] Backward compatibility with Phase I is explicitly addressed
- [ ] Migration path from Phase I tasks is documented
