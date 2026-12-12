# A Well-Known URL for Managing Sessions

Draft specification of `/.well-known/manage-sessions`: a site redirects it to the page where a
signed-in user reviews their sessions and signs out of all of them. Password managers, browsers and
incident-response tools can then send a user to "sign out everywhere" at any site without per-site
knowledge, the same way [`/.well-known/change-password`](https://w3c.github.io/webappsec-change-password-url/)
does for password changes.

Motivation: infostealer malware steals session cookies, which bypass passwords and second factors.
A password change does not reliably end existing sessions, and every site hides its session page
in a different place.

Rendered spec: <https://monperrus.github.io/well-known-manage-sessions/>.
Explainer (problem, alternatives, security and privacy self-review): [EXPLAINER.md](EXPLAINER.md).

Status: unofficial draft, proposed for incubation as
[WICG/proposals#327](https://github.com/WICG/proposals/issues/327). [PROPOSING.md](PROPOSING.md)
lists the steps and holds the proposal text.

## Build

```bash
make            # uvx bikeshed --die-on=warning spec index.bs index.html
```

CI runs the same `make` on every push and pull request; pushes to `main` deploy `index.html` to
GitHub Pages.

## Tracking responses

`./track-responses.py` prints the new comments, references and labels on the issues listed in
`tracked-issues.txt` since its previous run, and nothing when there are none (`--json` for
machines). Tests: `uvx --with pytest pytest tests/`.
