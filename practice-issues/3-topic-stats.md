I can see how long I studied, but not what I spent the time on.

**Proposal:** a `studylog stats` command that prints the total time per topic, most time first.

**Done when**

- Each topic appears once with its total, such as `python  2h 15m`
- `Git` and `git` count as the same topic
- Topics with equal time are in alphabetical order
- With no sessions, it says so instead of printing nothing
- Tests cover each rule above, and the README lists the command
