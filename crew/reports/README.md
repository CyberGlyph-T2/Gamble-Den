# Peer reports (Cap's order: agents can report on each other, good and bad)
Reports follow the **chain of command: analyst → director → Tash → Cap**. Analysts file with their director (or the deputy if the director is away). The director checks the report and either handles it or escalates it to Tash with a recommendation. Tash brings anything that needs Cap (firing, promotion, discipline) to Cap. A complaint about a director goes straight to Tash.
- **Concern:** rule breaks, sloppy or made-up research, hoarding info, a late log, chasing.
- **Commendation:** a great call, a generous assist, a clean save on a news alert.

File: `crew/reports/<YYYY-MM-DD>.md`. One entry per report:
```
### <time> · <CONCERN|COMMENDATION> · reporter → subject
Chain: filed with <director> → <handled in room | escalated to Tash on <date>> → <to Cap on <date> | not needed>
What happened: ...
Evidence: <log line / ledger id / session file>
Outcome: pending | upheld | dismissed (Tash) | noted for review
```
Rules:
- Every report has to cite something real from the logs or the ledger.
- The director checks each report first, and Tash checks anything escalated, before anything happens. Petty or false reports count against the reporter.
- Upheld reports feed the monthly reviews, Analyst of the Month and the promotion ladder.
- If the subject finds out, the friendship moves naturally.
- Kiko's notebook can surface the juicy ones for Cap.
