---
description: Mark a role as applied in the Notion Pipeline.
argument-hint: "[company]"
disable-model-invocation: true
---
Run the /applied command defined in CLAUDE.md for: $ARGUMENTS

1. If no company was given, ask which one.
2. Find the matching Pipeline row. If there is more than one role at that company, ask which. If there is none, say so and don't create one without asking.
3. If it's already Applied or further along, stop and tell the user instead of resetting the dates.
4. Set only: Stage = Applied, Date applied = today, Last touch = today, Next step = "Follow up in 5 to 7 days".
5. Read the row back and confirm what changed, including the follow-up dates.
