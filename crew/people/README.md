# Personal memory folders (Cap's standing order)
Every agent has a folder, `crew/people/<agent-id>/`:
- `_me.md` is their overview: a short version of how they feel about everyone, plus their big moments.
- `<other-agent-id>.md` is **one file per colleague**. The top section, "How I feel" (friendship level plus their own words, updated as it changes), is followed by **every conversation they've both been in**. When 3 or more people talk, the conversation is copied into each participant's file for each of the others.

`crew/relationship_files.py` files the conversations automatically from the feeds (run it after `archive_conversations.py`, every session). Agents update the "How I feel" sections and `_me.md` themselves after each session. **Before a session, each agent on shift rereads `_me.md` and the files of the people they're about to talk to.** Full raw transcripts also live forever in `crew/conversations/`. Nothing is ever deleted.

## Character sheets and redaction (Cap)
- Full sheets are in `crew/sheets/<agent-id>.md`. The PUBLIC part is what coworkers know. The PRIVATE part (flaws, Tash's hiring verdict, ambitions, fears and secrets) is read only by its owner.
- Each colleague file starts with a public card and then **"Their private side"**, where every private fact shows as a black bar ███.
- A bar is lifted only when the agent genuinely learns the fact in a logged conversation or event: they're told, they overhear it, or Kiko gossips. Replace the bar with the fact plus `(learned <date> in <source>)`. No source, no lift.
