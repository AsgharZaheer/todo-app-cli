---
id: 007
title: Intermediate Features Planning
stage: plan
date: 2026-02-08
surface: agent
model: claude-sonnet-4-5
feature: 002-intermediate-features
branch: 002-intermediate-features
user: system
command: /sp.plan
labels: ["intermediate", "priorities", "tags", "search", "filter", "sort", "planning", "phase-continuity"]
links:
  spec: specs/002-intermediate-features/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/002-intermediate-features/plan.md
tests:
  - Constitution Check (all 6 principles PASSED)
  - Design Quality Gates (all criteria PASSED)
---

## Prompt

```text
/sp.plan
```

## Response snapshot

Created comprehensive implementation plan for intermediate features (priorities, tags, search, filter, sort) extending Phase I CLI Todo App with backward compatibility.

**Plan Overview**:
- **Summary**: Enhance CLI with organization features while maintaining Phase I clean architecture and in-memory constraints
- **Technical Context**: Python 3.13+, custom UV module, enum for priorities, List[str] for tags, <300ms query operations
- **Constitution Check**: ✅ All 6 principles PASSED (extends Phase I without violations)

**Architecture Decisions**:

1. **Priority Implementation**: Python Enum with string values (HIGH/MEDIUM/LOW)
   - Type safety, validation, serialization compatibility
   - Default: MEDIUM for new tasks and Phase I migration

2. **Tags Implementation**: List[str] with normalization (lowercase, deduplicate, sort)
   - 0-10 tags max, 20 chars per tag
   - Case-insensitive matching, automatic deduplication

3. **Query Location**: Repository implements search/filter/sort, use cases wrap
   - Repository has data access, use cases provide clean interface
   - Consistent with Phase I pattern
   - Phase II: queries become SQL

4. **View State**: CLI instance stores active search/filter/sort (not UV)
   - UI-specific ephemeral state
   - Faster access, clear separation from domain data

5. **Menu Structure**: Flat main menu (1-9) with submenus for filter/sort
   - 1-5: Core CRUD (Phase I unchanged)
   - 6-8: Query operations (NEW)
   - 9: Exit
   - Submenus for complex options (filter criteria, sort fields)

6. **Backward Compatibility**: Automatic migration in UVRepository.__init__()
   - Detects tasks without priority/tags fields
   - Adds defaults (priority: MEDIUM, tags: [])
   - Transparent to users, one-time per session

**Critical Files to Modify** (12 files):
1. src/domain/entities.py - Priority enum, priority/tags fields, validation
2. src/application/interfaces.py - search/filter/sort methods
3. src/application/use_cases.py - SearchTasks, FilterTasks, SortTasks; extend AddTask/UpdateTask
4. src/infrastructure/uv_repository.py - Implement queries, migration
5. src/interface/cli.py - Menu 6→9 options, view state, new handlers
6. src/interface/formatters.py - Priority/tags columns, status bar
7. src/main.py - Inject new use cases
8. tests/unit/test_domain.py - Priority/tags tests
9. tests/unit/test_use_cases.py - Query use case tests
10. tests/unit/test_uv_repository.py - Search/filter/sort tests
11. tests/integration/test_cli_flows.py - E2E tests for new features
12. tests/conftest.py - Fixtures with priorities/tags

**Implementation Order**:
1. Domain: Priority enum, Task extensions, validation
2. Application: Interface extensions, new use cases
3. Infrastructure: Query methods, migration
4. Interface: CLI menu, handlers, formatters, view state
5. Composition: main.py updates
6. Testing: Unit, integration, migration, performance

**View Pipeline**:
```
All Tasks → Search Filter → Status/Priority/Tag Filters → Sort → Display
```

**Risk Mitigation**:
- R1: Default values prevent breaking changes
- R2: Profile performance, <300ms target validated
- R3: Logical menu grouping (1-5 CRUD, 6-8 queries, 9 exit)
- R4: Display max 3 tags in list, full in details
- R5: Clear execution order, status bar shows active settings

**Success Metrics**:
- All 32 functional requirements implemented
- Performance targets met (<200ms search/filter, <300ms sort)
- Backward compatibility maintained
- Test coverage >75%
- No breaking changes to Phase I API

**Estimated Scope**:
- New code: ~600-800 lines
- Modified code: ~200 lines
- Test code: ~800-1000 lines
- Total tasks: ~35-40 in tasks.md

**Next Steps**: Ready for `/sp.tasks` to generate dependency-ordered implementation tasks

## Outcome

- ✅ Impact: Complete architectural plan for intermediate features; maintains Phase I continuity while adding powerful organization capabilities
- 🧪 Tests: Constitution Check (6/6 PASS), Design Quality Gates (6/6 PASS), backward compatibility strategy validated
- 📁 Files: Created plan.md (532 lines) with architecture decisions, risk register, implementation order, verification plan
- 🔁 Next prompts: Run `/sp.tasks` for task generation; validate migration with Phase I tests; implement TDD approach
- 🧠 Reflection: Successfully designed extension of Phase I without architectural changes. Priority enum and tags list integrate cleanly into Task entity. Query operations follow repository pattern. View state separation (CLI vs UV) maintains clean architecture. Migration strategy ensures backward compatibility. All constitutional requirements satisfied.

## Evaluation notes (flywheel)

- Failure modes observed: None - design extends Phase I cleanly
- Graders run and results (PASS/FAIL): PASS (Constitution Check 6/6, Design Quality Gates 6/6, no architectural violations)
- Prompt variant (if applicable): Feature enhancement planning building on existing foundation
- Next experiment (smallest change to try): Profile actual search/filter/sort performance with 1000 tasks; validate tag display with 10 tags (does "..." truncation work); test migration with real Phase I data
