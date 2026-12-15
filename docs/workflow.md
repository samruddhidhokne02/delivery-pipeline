\# Repository Workflow



\## Branch Strategy



\- main: Stable project version.

\- develop: Integration branch for reviewed changes.

\- feature/task-1: Branch for Task 1 development.



\## Development Process



1\. Create a feature branch from the development workflow.

2\. Make and test changes in the feature branch.

3\. Review the changes before merging into develop.

4\. Merge tested changes from develop into main.

5\. Allow release only after validation and review.



\## Release Protection



The main branch is intended to contain only reviewed and validated changes.

Direct unreviewed changes should not be accepted.



\## Limitation



This is a local Git simulation. Hosted pull-request approvals and

server-side branch protection are not configured.



\## Workflow Diagram



```mermaid

flowchart TD

&#x20;   A\[Create Feature Branch] --> B\[Make Changes]

&#x20;   B --> C\[Test Changes]

&#x20;   C --> D\[Review Changes]

&#x20;   D --> E\[Merge into Develop]

&#x20;   E --> F\[Final Validation]

&#x20;   F --> G\[Merge into Main]

&#x20;   G --> H\[Release Ready]





