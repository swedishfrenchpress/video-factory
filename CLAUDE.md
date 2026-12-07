# Working in this repo

Follow [`AGENTS.md`](AGENTS.md) and [`.agents/rules/default-style-and-discovery.md`](.agents/rules/default-style-and-discovery.md) for all rules, default style, soft discovery kickoff, and commands.

## Claude session notes

- Commits are authored generically without the director's name.
- `gh` may have no valid token. The director creates repos and renames on GitHub; pushing works through the session's git proxy once the repo is attached.
- A push can print "push negotiation failed" and still succeed. Check with `git fetch` and compare `HEAD` with `origin/main`.
- Long renders: run them in the foreground with a long timeout, or split into parallel parts. Background jobs stop soon after a reply ends.
