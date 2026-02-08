---

description: "Task list for Console Todo App implementation"
---

# Tasks: Console Todo App

**Input**: Design documents from `/specs/1-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan
- [x] T002 Initialize Python project with proper directory structure (src/, tests/, etc.)
- [x] T003 [P] Configure linting and formatting tools (flake8, black, mypy)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T004 Create Task model in src/models/task.py with id, title, description, status attributes
- [x] T005 [P] Implement in-memory storage in src/models/task.py (dictionary and next_id counter)
- [x] T006 [P] Create TaskService in src/services/task_service.py with basic CRUD operations
- [x] T007 Create utility functions in src/lib/utils.py for input validation
- [x] T008 Setup basic CLI framework in src/cli/main.py with menu structure
- [x] T009 Configure pytest for testing with proper directory structure

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list with a title and description

**Independent Test**: The user can successfully add a new task with a title and description, and the task appears in the task list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

- [x] T010 [P] [US1] Unit test for Task model in tests/unit/test_task.py
- [x] T011 [P] [US1] Unit test for TaskService.add_task in tests/unit/test_task_service.py
- [x] T012 [US1] Integration test for CLI add task functionality in tests/integration/test_cli_integration.py

### Implementation for User Story 1

- [x] T013 [P] [US1] Implement add_task method in src/services/task_service.py
- [x] T014 [US1] Implement CLI handler for adding tasks in src/cli/main.py
- [x] T015 [US1] Add input validation for title and description in src/lib/utils.py
- [x] T016 [US1] Ensure unique ID assignment and "incomplete" status default in src/models/task.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P2)

**Goal**: Allow users to view all their tasks with status indicators

**Independent Test**: The user can view a list of all tasks with their IDs, titles, descriptions, and completion status.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T017 [P] [US2] Unit test for TaskService.get_all_tasks in tests/unit/test_task_service.py
- [x] T018 [US2] Integration test for CLI view tasks functionality in tests/integration/test_cli_integration.py

### Implementation for User Story 2

- [x] T019 [P] [US2] Implement get_all_tasks method in src/services/task_service.py
- [x] T020 [US2] Implement CLI handler for viewing tasks in src/cli/main.py
- [x] T021 [US2] Format task display with ID, title, description, and status in src/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task as Complete (Priority: P3)

**Goal**: Enable users to mark tasks as complete/incomplete to track progress

**Independent Test**: The user can select a task and mark it as complete, changing its status indicator.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T022 [P] [US3] Unit test for TaskService.mark_complete in tests/unit/test_task_service.py
- [x] T023 [US3] Integration test for CLI mark task functionality in tests/integration/test_cli_integration.py

### Implementation for User Story 3

- [x] T024 [P] [US3] Implement mark_task_status method in src/services/task_service.py
- [x] T025 [US3] Implement CLI handler for marking tasks in src/cli/main.py
- [x] T026 [US3] Add validation for task ID and status values in src/lib/utils.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Task Details (Priority: P4)

**Goal**: Allow users to update existing task details (title and description)

**Independent Test**: The user can select a task and update its title and/or description.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T027 [P] [US4] Unit test for TaskService.update_task in tests/unit/test_task_service.py
- [x] T028 [US4] Integration test for CLI update task functionality in tests/integration/test_cli_integration.py

### Implementation for User Story 4

- [x] T029 [P] [US4] Implement update_task method in src/services/task_service.py
- [x] T030 [US4] Implement CLI handler for updating tasks in src/cli/main.py
- [x] T031 [US4] Add validation for task ID and update parameters in src/lib/utils.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Task (Priority: P5)

**Goal**: Enable users to remove tasks from their list

**Independent Test**: The user can select a task and remove it from the list.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [x] T032 [P] [US5] Unit test for TaskService.delete_task in tests/unit/test_task_service.py
- [x] T033 [US5] Integration test for CLI delete task functionality in tests/integration/test_cli_integration.py

### Implementation for User Story 5

- [x] T034 [P] [US5] Implement delete_task method in src/services/task_service.py
- [x] T035 [US5] Implement CLI handler for deleting tasks in src/cli/main.py
- [x] T036 [US5] Add validation for task ID and error handling in src/lib/utils.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T037 [P] Documentation updates in README.md
- [x] T038 Code cleanup and refactoring
- [x] T039 Performance optimization for handling up to 10,000 tasks
- [x] T040 [P] Additional unit tests (if requested) in tests/unit/
- [x] T041 Error handling and graceful failure mechanisms
- [x] T042 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task model in tests/unit/test_task.py"
Task: "Unit test for TaskService.add_task in tests/unit/test_task_service.py"
Task: "Integration test for CLI add task functionality in tests/integration/test_cli_integration.py"

# Launch all implementation for User Story 1 together:
Task: "Implement add_task method in src/services/task_service.py"
Task: "Implement CLI handler for adding tasks in src/cli/main.py"
Task: "Add input validation for title and description in src/lib/utils.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence