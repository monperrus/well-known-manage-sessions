# Outreach drafts for `/.well-known/manage-sessions` (HANDOFF.md step 7)

Proposal: <https://github.com/WICG/proposals/issues/327>. Each message is sent by the proposer; mark
it sent here with the date and its link, and add a GitHub issue it creates to `tracked-issues.txt`
so the weekly tracker reports its responses.

Order:

1. Comment on #327 mentioning the sibling specs' editors (A), and the public-webappsec post (B), now:
   they are the people most likely to say "interested", which is what WICG chairs look for.
2. Bitwarden forum post (E), now: a password manager asking for it is the strongest consumer signal.
3. Mozilla (C) and WebKit (D) standards-positions, about two weeks later, once #327 has some
   discussion: both trackers expect a proposal that others can already react to.

GitHub handles below were checked on 2026-12-12 (commit authors of the sibling specs, `gh api users/…`).

## A. Comment on WICG/proposals#327, mentioning the editors of the sibling specs

Status: not sent.

> This follows the design of two WebAppSec specs, so I would value their editors' views:
> @rmondello and @hober (A Well-Known URL for Changing Passwords), @timcappalli and @MasterKale (A
> Well-Known URL for Relying Party Passkey Endpoints), and @simoneonofri as W3C security lead.
>
> Two questions in particular:
>
> 1. Would WebAppSec consider taking this on after incubation, as it did for change-password?
> 2. Should session management be a separate well-known URL, or a member of the
>    passkey-endpoints document (it already has `manage`)? The draft chose a separate redirect
>    because it is the cheapest thing for a site to deploy, but a shared "account endpoints"
>    document is the alternative I am least sure about rejecting.
>
> One finding from building a probe may interest the change-password editors: the status-code
> reliability check is not enough on its own. On a sample of 53 sites, all 14 apparent
> `manage-sessions` hits were redirects that every path gets (`example.com` to `www.example.com`,
> a trailing slash, or a sign-in page). The draft's client section adds two rules for this; the
> same false positives affect change-password detection.

## B. Email to public-webappsec@w3.org

Status: not sent. Send from the address shown in the spec's editor line.

Subject: `[proposal] A well-known URL for managing sessions (/.well-known/manage-sessions)`

> Hello WebAppSec,
>
> I have filed a WICG proposal for a well-known URL that leads to a site's "where you're signed in"
> page, in the style of change-password:
>
> - Proposal: https://github.com/WICG/proposals/issues/327
> - Explainer: https://github.com/monperrus/well-known-manage-sessions/blob/main/EXPLAINER.md
> - Draft spec: https://monperrus.github.io/well-known-manage-sessions/
>
> The motivation is infostealer malware: stolen session cookies bypass passwords and second
> factors, a password change does not reliably end other sessions, and each site hides its
> session page somewhere else. Sites redirect `/.well-known/manage-sessions` to that page; the
> page must offer "end all other sessions", require re-authentication, and invalidate sessions on
> the server. Nothing happens on `GET`, so the URL cannot be used for forced sign-outs. It
> complements DBSC (which prevents replay on other devices) for the cases DBSC does not cover:
> unbound sessions, and malware still running on the user's device.
>
> Would the WG be open to taking this on after incubation, as it did for change-password? Comments
> on the proposal issue or the spec repository are very welcome.
>
> Martin Monperrus
> KTH Royal Institute of Technology

## C. mozilla/standards-positions: request for position

Status: not sent. Form: <https://github.com/mozilla/standards-positions/issues/new/choose> →
"Request for position".

- Specification title (also the issue title): `A Well-Known URL for Managing Sessions`
- Specification or proposal URL: `https://monperrus.github.io/well-known-manage-sessions/`
- Explainer URL: `https://github.com/monperrus/well-known-manage-sessions/blob/main/EXPLAINER.md`
- Proposal author(s): `Martin Monperrus (@monperrus)`
- web-feature id, MDN URL, Caniuse.com URL, Bugzilla URL: leave empty.
- Mozillians who can provide input: leave empty (or the Firefox password manager team, if known).
- WebKit standards-position: the URL of D once filed.
- Other information:

> Incubation proposal: https://github.com/WICG/proposals/issues/327. Sites redirect
> `/.well-known/manage-sessions` to the page where a signed-in user reviews their sessions and
> ends them, like `/.well-known/change-password`. For Firefox the use is in the password manager
> and in breach alerts (Mozilla Monitor): next to "change password", a "sign out everywhere"
> link for every saved login at a site that supports it. No new web-exposed API; probing is done
> with credentials omitted.

## D. WebKit/standards-positions: request for position

Status: not sent. Form: <https://github.com/WebKit/standards-positions/issues/new/choose> →
"Request for position".

- WebKittens: `@rmondello @hober` (editors of change-password, which Safari and Apple Passwords use).
- Title of the proposal: `A Well-Known URL for Managing Sessions`
- URL to the spec: `https://monperrus.github.io/well-known-manage-sessions/`
- URL to the spec's repository: `https://github.com/monperrus/well-known-manage-sessions`
- Explainer URL: `https://github.com/monperrus/well-known-manage-sessions/blob/main/EXPLAINER.md`
  (the form asks for it because it is not the README).
- TAG Design Review URL: leave empty.
- Mozilla standards-positions issue URL: the URL of C once filed.
- Description:

> WICG proposal: https://github.com/WICG/proposals/issues/327. A sibling of
> `/.well-known/change-password`: sites redirect `/.well-known/manage-sessions` to their
> session-management page, so password managers can offer "sign out everywhere" next to "change
> password" after a breach or an infostealer infection. The page must not act on `GET`, must
> require re-authentication, and must invalidate sessions server-side. Clients reuse
> change-password's status-code reliability check, plus two rules against redirects that every
> path gets.

## E. Bitwarden community forum: feature request

Status: not sent. Bitwarden takes feature requests on its forum, not as GitHub issues
(`bitwarden/clients` disables blank issues and points to it):
<https://community.bitwarden.com/c/feature-requests/>. Search for an existing request first.

Title: `"Sign out everywhere" link per login, via /.well-known/manage-sessions`

> When a device is infected by an infostealer, the stolen session cookies keep working after a
> password change at many sites: the user has to end every other session at every site, and each
> site hides that page somewhere else.
>
> I have proposed a standard for this at the W3C (WICG), in the style of
> `/.well-known/change-password`: sites redirect `/.well-known/manage-sessions` to their "where
> you're signed in" page.
>
> - Proposal: https://github.com/WICG/proposals/issues/327
> - Explainer: https://github.com/monperrus/well-known-manage-sessions/blob/main/EXPLAINER.md
>
> Feature request: for a saved login whose site answers `/.well-known/manage-sessions` (with the
> same reliability check as change-password), show a "Sign out everywhere" action next to the
> login, and in exposed-password or at-risk reports. Support from a password manager would make it
> worth sites' while to deploy it; a comment on the proposal issue from the Bitwarden team saying
> you would use it would help the standard get adopted.
