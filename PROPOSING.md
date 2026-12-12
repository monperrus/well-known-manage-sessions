# How to propose `/.well-known/manage-sessions`

## Venue: W3C, via WICG, aiming at the WebAppSec Working Group

- W3C is where the two sibling well-known URLs live, and where browser and password-manager vendors
  already review this kind of feature:
  - `change-password` started as a WICG incubation (`WICG/change-password-url`, see issue links in
    its spec) and moved to the WebAppSec WG: <https://w3c.github.io/webappsec-change-password-url/>.
  - `passkey-endpoints` is a WebAppSec WG Editor's Draft: <https://w3c.github.io/webappsec-passkey-endpoints/>.
- WICG is the open entry point: anyone can join the Community Group, and new incubations start as an
  issue in <https://github.com/WICG/proposals> (WICG's Discourse forum is archived; the proposals
  repo replaced it, per its README).
- IETF alone is the weaker choice: RFC 8615 registration is "Specification Required" with expert
  review, so it only records a name; it brings no implementers. The registration is still needed,
  as the last step.
- WHATWG does not host this kind of document: `change-password` and `passkey-endpoints` are W3C.

## Steps

1. W3C account: create one from <https://www.w3.org/users/myprofile> (sign-up link there), and link your GitHub account to it.
2. Join WICG (accepting the W3C Community Contributor License Agreement):
   <https://www.w3.org/community/wicg/> → "Join this group".
   Check first whether your employer is a W3C member (then contributions go through its AC rep).
3. Make the spec and README public, and publish the built spec with GitHub Pages: done; CI deploys
   every push to `main` to <https://monperrus.github.io/well-known-manage-sessions/>.
4. File the proposal issue at <https://github.com/WICG/proposals/issues/new/choose> with label
   "Category: Security", using the text below.
5. Gather support from potential implementers on that issue. WICG chairs adopt a proposal once there
   is interest, preferably not only from the proposer's own organization
   (<https://github.com/WICG/admin/blob/gh-pages/adopting-a-proposal.md>). People to reach:
   - Browser vendors, through their standards-positions trackers:
     <https://github.com/mozilla/standards-positions>, <https://github.com/WebKit/standards-positions>,
     and a Chromium "intent" (<https://chromestatus.com/>) once someone at Google is interested.
   - Password managers that already consume `change-password` (Apple Passwords, Google Password
     Manager, 1Password, Bitwarden, Dashlane): their issue trackers or contacts.
   - The editors of the sibling specs (change-password: Apple; passkey-endpoints: Okta, OneSpan).
   - Sites willing to deploy it early: a handful of large sites makes clients' support worthwhile.
6. In parallel, announce it to the WebAppSec WG on its public list
   <https://lists.w3.org/Archives/Public/public-webappsec/> (public-webappsec@w3.org), asking whether
   the WG would take it once incubated, as it did for change-password.
7. After adoption: the chairs move this repository into the WICG organization; then follow
   WebAppSec's process to transfer it to the WG.
8. Register the suffix with IANA: email the template from the spec's "IANA considerations" to
   <wellknown-uri-review@ietf.org> (RFC 8615 §3.1, <https://www.rfc-editor.org/rfc/rfc8615#section-3.1>),
   status "provisional" until the spec is on the Recommendation track.

## Proposal issue (posted as [WICG/proposals#327](https://github.com/WICG/proposals/issues/327))

Filled-in WICG/proposals issue template ("Introduction", "Feedback").

Title: `A well-known URL for managing sessions (/.well-known/manage-sessions)`

Body:

````markdown
## Introduction

Infostealer malware copies browser cookie stores, and stolen session cookies let attackers into
accounts without passwords or second factors. Victims have to terminate every session at every site
where they were signed in. Today this is a manual hunt: each site hides its "where you're signed in"
page in a different place, and changing the password does not reliably end existing sessions (some
sites do, many don't). Tools that try to help (password managers, breach alerts, incident
responders) need hand-maintained per-site knowledge that goes stale.

**Proposal.** Mirror `/.well-known/change-password`: sites redirect `/.well-known/manage-sessions`
to the page where a signed-in user reviews their sessions and terminates them. Requirements on that
page: a single "terminate all other sessions" action, re-authentication before terminating,
server-side invalidation (a terminated cookie must be refused afterwards), no action on `GET` (no
forced sign-outs), and a same-site redirect target. Clients use the same status-code reliability
check as change-password, and discount redirects that every path gets (`example.com` to
`www.example.com`, or to a sign-in page): without that, all 14 hits of a first survey were false
positives.

**Use cases.** A password manager shows "Sign out everywhere" next to "Change password" for every
saved login after a breach alert; a browser links it from its compromised-credential warning; an
incident-response tool walks a victim through every site found in a stolen cookie store.

**Out of scope.** Programmatic termination by a third party. Enterprise identity providers already
have it (OAuth Global Token Revocation, OpenID CAEP `session-revoked`); consumer accounts have no
authorization model for it, so this proposal only makes the page discoverable.

**Deployment today.** None: on 2026-12-12 a probe of 53 websites (31 with reliable status codes)
found 0 with `manage-sessions`, 2 with `change-password` and 1 with `passkey-endpoints`.

**Draft spec:** <https://monperrus.github.io/well-known-manage-sessions/>

[Read the complete Explainer][explainer].

Feedback is especially welcome from browser and password-manager vendors and from sites that would
deploy it. Suggested label: Category: Security.

## Feedback

I welcome feedback in this thread, but encourage you to file bugs against [the Explainer][explainer].

[explainer]: https://github.com/monperrus/well-known-manage-sessions/blob/main/EXPLAINER.md "A Well-Known URL for Managing Sessions: explainer"
````
