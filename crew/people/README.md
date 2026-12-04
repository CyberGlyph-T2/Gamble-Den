# Personal memory folders (Cap's standing order)
Every agent has a folder, `crew/people/<agent-id>/`:
- `_me.md` is their overview: a short version of how they feel about everyone, plus their big moments.
- `<other-agent-id>.md` is **one file per colleague**. The top section, "How I feel" (friendship level plus their own words, updated as it changes), is followed by **every conversation they've both been in**. When 3 or more people talk, the conversation is copied into each participant's file for each of the others.

`crew/relationship_files.py` files the conversations automatically from the feeds (run it after `archive_conversations.py`, every session). Agents update the "How I feel" sections and `_me.md` themselves after each session. **Before a session, each agent on shift rereads `_me.md` and the files of the people they're about to talk to.** Full raw transcripts also live forever in `crew/conversations/`. Nothing is ever deleted.
