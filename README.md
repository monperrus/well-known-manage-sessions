# A Well-Known URL for Managing Sessions

Draft specification of `/.well-known/manage-sessions`: a site redirects it to the page where a
signed-in user reviews their sessions and signs out of all of them. Password managers, browsers and
incident-response tools can then send a user to "sign out everywhere" at any site without per-site
knowledge, the same way [`/.well-known/change-password`](https://w3c.github.io/webappsec-change-password-url/)
does for password changes.

Motivation: infostealer malware steals session cookies, which bypass passwords and second factors.
A password change does not reliably end existing sessions, and every site hides its session page
in a different place.

Rendered spec: <https://monperrus.github.io/well-known-sign-out-everywhere/>.

Status: unofficial draft, not yet proposed. [PROPOSING.md](PROPOSING.md) lists the steps and holds
the draft proposal text.

## Why `manage-sessions` and not `sign-out-everywhere`

- The URL leads to a page; it must never perform the sign-out itself (a `GET` that signed users
  out would let any page force sign-outs). A noun-like name keeps implementers from wiring the
  action to the request.
- Some sites only offer per-device sign-out, which `sign-out-everywhere` would misdescribe.
- It sits next to `change-password` and the `manage` member of
  [passkey-endpoints](https://w3c.github.io/webappsec-passkey-endpoints/).

## Build

```bash
make            # uvx bikeshed --die-on=warning spec index.bs index.html
```

CI runs the same `make` on every push and pull request; pushes to `main` deploy `index.html` to
GitHub Pages.

## Prior art checked (2026-12-12)

- IANA well-known URI registry: no suffix for logout, sign-out or sessions.
- WICG proposals issues, w3c/webappsec issues, IETF datatracker: no such proposal. The closest are
  OpenID Connect's `end_session_endpoint` (relying-party logout, not user session management) and
  an informal 2018 Hacker News comment suggesting `/.well-known/logout`.
