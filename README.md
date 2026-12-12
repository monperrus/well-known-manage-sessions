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

Status: unofficial draft, not yet proposed. [PROPOSING.md](PROPOSING.md) lists the steps and holds
the draft proposal text.

# Explainer

Author: Martin Monperrus (KTH Royal Institute of Technology). Feedback: issues on this repository.

## User problem

A session cookie is a bearer credential. Infostealer malware copies whole browser cookie stores,
together with saved passwords, and the stolen sessions let an attacker into accounts without the
password or the second factor. The victim's way out is to end every session the attacker might
hold, at every site where they were signed in. Two things stand in the way:

1. Changing the password does not reliably end other sessions. Some sites do it, many do not, and
   neither users nor tools can tell which.
2. Every site puts its "where you're signed in" page somewhere else ("Security", "Devices", "Apps
   and sessions", ...). A victim with dozens of accounts hunts for each one, under stress. Tools
   that could help (password managers, breach alerts, incident responders) would need per-site
   knowledge that goes stale.

## Goals

- Any client can find, for any site, the page where a signed-in user reviews and ends their
  sessions, with no per-site knowledge.
- Sites adopt it with one redirect rule, as for `change-password`.
- Following the URL never ends a session by itself.

## Non-goals

- An API that ends sessions. Ending sessions stays behind the site's own page and
  re-authentication: consumer accounts have no authorization model that would let a password
  manager or a browser do it on the user's behalf.
- Machine-to-machine revocation between enterprise identity providers and applications: OAuth
  Global Token Revocation and the OpenID CAEP `session-revoked` event already cover it.
- Preventing cookie theft or replay. Device Bound Session Credentials (DBSC) and the proposed
  TOTP-based session cookies (WICG/proposals#204) work on that; this proposal helps after the theft.

## Proposed solution

A site redirects `/.well-known/manage-sessions` (302, 303 or 307, or a `<meta http-equiv=refresh>`)
to a same-site page where the signed-in user sees their sessions. The spec sets requirements on
that page: one action that ends every other session, re-authentication before ending sessions,
server-side invalidation (a terminated cookie is refused afterwards), no ending of sessions on
`GET`, and a statement of what it does not cover (OAuth grants, app passwords, API keys).

Clients check that the origin's status codes are reliable (the change-password note: a path that
cannot exist must not answer 2xx), discount redirects that every path gets, and open the URL in a
visible tab. Example: after a breach alert for `example.com`, a password manager shows "Change
password" and "Sign out everywhere" next to the saved login.

## Deployment today

On 2026-12-12 a probe (the author's `well-known.py`, not yet public, which checks `change-password`,
`passkey-endpoints` and `manage-sessions` with unauthenticated requests and the client rules of the
spec) ran on the 53 websites of one researcher's account list. 31 had reliable status codes. Of those, 0 support
`manage-sessions` (it was not proposed yet), 2 support `change-password` and 1 supports
`passkey-endpoints`.

## Alternatives considered

- **Rely on the password change.** Sites disagree on whether it ends other sessions, and a user who
  changes the password from the infected device can lose it again. Ending sessions has to be
  explicit and checkable.
- **A JSON document listing account endpoints** (like `passkey-endpoints`), with a `sessions`
  member. It could later carry machine-readable facts (does a password change end sessions?).
  A redirect is the cheapest thing for a site to deploy; `passkey-endpoints` could gain a member
  later without changing this URL.
- **An action URL (`/.well-known/sign-out-everywhere`).** A `GET` that signs users out lets any
  page force sign-outs, and some sites only offer per-device sign-out. See the naming section below.
- **Per-site knowledge in each client** (curated lists such as password managers' change-password
  databases). It goes stale and does not cover the long tail of sites.
- **Programmatic termination by a third party.** Needs an authorization model consumer accounts do
  not have; out of scope.

## Security and privacy self-review

Answers to the W3C [Self-Review Questionnaire: Security and
Privacy](https://www.w3.org/TR/security-privacy-questionnaire/):

- *What information does this feature expose, and for what purposes?* Only whether a site has a
  session management page, and where. Any visitor can already find this.
- *Do features in your specification expose the minimum amount of information necessary?* Yes: one
  URL per origin, the same for every visitor.
- *How do the features handle personal information or PII?* None is involved; probing is done with
  credentials omitted.
- *How do the features handle sensitive information?* The page shows the user's own sessions only
  after sign-in, as such pages do today.
- *Does data exposed by your specification carry over to other browsing sessions or contexts?* No.
- *Does it expose information about the underlying platform, or let an origin send data to it?* No.
- *Does it give access to sensors, other devices, or native UI?* No.
- *Does it enable new script execution or loading mechanisms?* No.
- *What temporary identifiers does it create or expose?* None.
- *How does it distinguish first-party and third-party contexts?* It is a top-level navigation,
  never embedded; the redirect target must be same-site, and clients warn before a cross-site one.
- *How does it work in Private Browsing?* The same: the URL is static and probed without
  credentials.
- *Does the specification have Security and Privacy Considerations sections?* Yes.
- *Does it allow downgrading default security protections?* No. It forbids ending sessions on `GET`
  (no forced sign-outs) and requires re-authentication before ending sessions, so an attacker
  holding a stolen session cannot sign the victim out first.
- *BFCache, disconnected documents, new error types, assistive technology:* not applicable; the
  feature defines no script API.

## Stakeholder feedback

None yet: the proposal has not been posted. [PROPOSING.md](PROPOSING.md) lists whom to ask.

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
