# Research: Console Todo App

## Decision: Python Console Application Architecture
**Rationale**: Selected a layered architecture (models, services, CLI) to separate concerns and improve maintainability. This follows clean code principles from the constitution.

**Alternatives considered**: 
- Single-file approach: Discarded due to maintainability concerns
- MVC pattern: Overkill for simple console application

## Decision: In-Memory Storage Implementation
**Rationale**: Using Python dictionaries and lists for in-memory storage satisfies the requirement for non-persistent storage. Simple and efficient for the scope of this application.

**Alternatives considered**:
- JSON file storage: Would violate "in-memory only" requirement
- SQLite in-memory: Would introduce unnecessary complexity

## Decision: CLI Menu System
**Rationale**: Using a loop-based menu system with numbered options provides a clear, user-friendly interface for console applications.

**Alternatives considered**:
- Command-line arguments: Less user-friendly for repeated operations
- Third-party CLI frameworks: Would introduce unnecessary dependencies

## Decision: Task Representation
**Rationale**: Using a class-based approach for Task objects with ID, title, description, and status properties provides clear data structure and extensibility.

**Alternatives considered**:
- Dictionary representation: Less structured and type-safe
- Named tuples: Immutable, which doesn't work well for update operations

## Decision: Input Validation Approach
**Rationale**: Implementing validation at the service layer ensures data integrity regardless of the input method used.

**Alternatives considered**:
- Validation only in CLI layer: Would not protect against potential API extensions
- External validation libraries: Would introduce unnecessary dependencies for simple validation