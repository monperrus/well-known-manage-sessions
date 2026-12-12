# Hand-off: take `/.well-known/manage-sessions` from private draft to a WICG proposal

Whoever picks this up (a person or an agent): read this file, then README.md and PROPOSING.md.
Mark each step done here, with the date and the evidence (link, commit, issue number).

## State on 2026-12-12

- `index.bs` builds with Bikeshed at `--die-on=warning` (`make`). Status `w3c/UD`, unofficial draft.
- Repository is **public** (since 2026-12-12): `github.com/monperrus/well-known-sign-out-everywhere`;
  CI (`.github/workflows/pages.yml`) builds every push to `main` and deploys it to
  <https://monperrus.github.io/well-known-sign-out-everywhere/>. Nothing has been posted anywhere;
  the proposal text in PROPOSING.md is a draft.
- Prior art searched (IANA registry, WICG/proposals, w3c/webappsec, IETF datatracker, GitHub): none.
- Name chosen by the drafting agent: `manage-sessions` (rationale in README.md). The operator first
  asked for `sign-out-everywhere`; the name is not yet confirmed by the operator.
- Related work in sibling repositories (for context, not part of this hand-off):
  - `../password-rotation/well-known.py` already probes `change-password` and `passkey-endpoints` with
    the spec's reliability check; it is the natural client to probe `manage-sessions` too.
  - `../infostealer-experiments/plan-session-revocation.md` (`signout`) would consume the URL.

## Decisions the operator must take first (blocking)

1. Name: `manage-sessions` or `sign-out-everywhere`. If the latter, rename in `index.bs`
   (Title, Shortname, every URL, IANA template), README.md, PROPOSING.md.
2. ✅ 2026-12-12: operator approved making the repository public.
3. ✅ 2026-12-12: editor line is "Martin Monperrus, KTH Royal Institute of Technology,
   martin.monperrus@gmail.com" (commit 604ea38).

## Steps

Human-only steps need the operator's own accounts and acceptance of legal terms; an agent prepares
them but never performs them.

1. [agent] Re-run the prior-art search (it ages): IANA CSV
   <https://www.iana.org/assignments/well-known-uris/well-known-uris-1.csv>, WICG/proposals issues,
   w3c/webappsec issues, mozilla/WebKit standards-positions. → note the date and result here.
   ✅ 2026-12-12: IANA CSV (117 entries) has no suffix matching session/logout/sign-out/revoke.
   `gh search issues` for "manage-sessions", "sign out everywhere", "well-known logout",
   "well-known sessions" in the four repos: no such proposal. Nearest neighbour, to cite as a
   complementary defence: "TOTP-Based Session Cookies to defend against session hijacking"
   (WICG/proposals#204, w3c/webappsec#673), which prevents cookie replay rather than helping users
   end sessions. Re-run before step 6 if it is more than a month later.
2. [human] W3C account linked to GitHub; join WICG, accepting the W3C Community Contributor License
   Agreement; check whether the employer is a W3C member (PROPOSING.md steps 1–2).
3. [agent, after decision 2] `gh repo edit --visibility public`, enable GitHub Pages from the built
   `index.html` (a CI workflow that runs `make` and deploys), check
   <https://monperrus.github.io/well-known-sign-out-everywhere/> renders. → URL works.
   ✅ 2026-12-12: public, Pages from workflow (commit 0b68a0e); the URL returns 200 with the spec
   title and editor email.
4. [agent] Reference client: add `manage-sessions` to `../password-rotation/well-known.py` (same
   reliability check), run it on the sites of `rotation-knowledge.json`. → expected result today:
   none support it; this becomes the "deployment: 0 sites" baseline quoted in the proposal.
5. [agent] Explainer section in README.md (WICG expects one): user problem, proposed solution,
   alternatives considered, security/privacy self-review answers
   (<https://www.w3.org/TR/security-privacy-questionnaire/>).
6. [human] File the proposal issue at <https://github.com/WICG/proposals/issues/new/choose> with the
   text from PROPOSING.md (updated with steps 3–5). → record the issue number here.
7. [human, agent drafts the messages] Ask for implementer interest: mozilla/standards-positions and
   WebKit/standards-positions issues; password-manager vendors (Bitwarden is open source: an issue on
   its clients repository is the cheapest first signal); editors of change-password and
   passkey-endpoints; post to public-webappsec@w3.org (PROPOSING.md steps 5–6).
8. [agent] Track responses weekly with a `sched` job (project `well-known-sign-out-everywhere`) that
   lists new comments on the issues above; silent when none.
9. After adoption by WICG chairs: repository transfer to WICG, then WebAppSec; IANA registration
   email (PROPOSING.md steps 7–8).

## Done when

The WICG proposal issue exists and has at least one comment of interest from someone outside the
proposer's organization, or the operator closes the effort. Either way, record the outcome here.
