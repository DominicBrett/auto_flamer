/ralph-loop:ralph-loop "Implement the phases using TDD.

Process:
1. Write failing test for next requirement
2. Implement minimal code to pass
3. Run tests
4. If failing, fix and retry
5. Refactor if needed
6. Repeat for all requirements

# Project Summary
Build service that converts a Jira ticket into a Pull Request automatically.
The system listens for tickets in Jira with a specific label (e.g. ai-dev). When triggered, it:
    - Reads the ticket title and description as the feature specification.
    - Clones the associated repository from GitHub into an isolated workspace.
    - Creates a new feature branch.
    - Runs a coding agent to implement the feature using TDD.
    - Runs the repository test suite after each iteration.
    - When tests pass and the agent finishes, commits changes and opens a Pull Request referencing the Jira ticket.
Goal: Automatically turn feature tickets into reviewable PRs.

# Teck Stack
- .net, c#, asp.net

# Project Phases

## Phase 1 — Core Infrastructure
**Goal:** Trigger a workflow from a ticket.

**Requirements:**
- Receive webhooks from Jira.
- Parse ticket ID, title, description, and labels.
- Determine the repository URL associated with the Jira ticket (from a field, mapping, or configuration).
- Trigger workflow only when a specific label is present (e.g. `ai-dev`).
- Basic logging of events.
- Load configuration from environment variables or a configuration file.

**Output:**
A service that detects eligible tickets and starts a task.

---

## Phase 2 — Repository Integration
**Goal:** Access and prepare the codebase.

**Requirements:**
- Authenticate with GitHub.
- Clone repository locally.
- Create a temporary isolated workspace for each ticket execution.
- Ensure all repository modifications occur only within this workspace.
- Create a feature branch for the ticket.
- Prepare a working directory for changes.

**Output:**
A workspace where code changes can be made safely.

---

## Phase 3 — Agent Execution
**Goal:** Implement the feature using the Ralph loop.

**Requirements:**
- Pass ticket title and description as the feature specification.
- Execute the coding agent.
- Allow the agent to read and modify repository files.
- Allow the agent to create tests and implementation code.
- Run the Ralph loop until completion or iteration limit.

**Output:**
Agent modifies code in the repo workspace.

---

## Phase 4 — Test Feedback Loop
**Goal:** Validate generated code.

**Requirements:**
- Detect the repository test command automatically where possible.
- If test command cannot be detected automatically, allow configuration.
- Run the test suite after each iteration.
- Capture build output, lint errors, and test results.
- Return execution output to the coding agent for the next iteration.
- Continue iterations until tests pass or max iterations reached.

**Output:**
Agent iterates based on real test results.

---

## Phase 5 — Pull Request Automation
**Goal:** Produce a reviewable implementation.

**Requirements:**
- Commit code changes.
- Push feature branch to GitHub.
- Automatically open a Pull Request referencing the Jira ticket.
- Include the Jira ticket ID in the PR title.
- Include the ticket description or summary in the PR body.

**Output:**
Developers receive a PR created from the ticket.

---

## Phase 6 — Failure Handling
**Goal:** Ensure robustness.

**Requirements:**
- Stop execution after max iterations.
- If maximum iterations are reached without passing tests, mark the attempt as an AI-generated attempt.
- Optionally create a PR with partial implementation.
- Post status updates back to the Jira ticket.
- Support a dry-run mode where PR creation is skipped and changes remain local.

**Output:**
Failures are visible and traceable.

Output <promise>DONE</promise> when all tests green." --max-iterations 50 --completion-promise "DONE"