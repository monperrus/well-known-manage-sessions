# Hand-off: take `/.well-known/manage-sessions` from private draft to a WICG proposal

Whoever picks this up (a person or an agent): read this file, then README.md, EXPLAINER.md and PROPOSING.md.
Mark each step done here, with the date and the evidence (link, commit, issue number).

## State on 2026-12-12

- `index.bs` builds with Bikeshed at `--die-on=warning` (`make`). Status `w3c/UD`, unofficial draft.
- Repository is **public** (since 2026-12-12): `github.com/monperrus/well-known-manage-sessions`;
  CI (`.github/workflows/pages.yml`) builds every push to `main` and deploys it to
  <https://monperrus.github.io/well-known-manage-sessions/>.
- Proposal filed: <https://github.com/WICG/proposals/issues/327> (2026-12-12). Outreach messages are
  drafted, unsent, in OUTREACH.md.
- Prior art searched (IANA registry, WICG/proposals, w3c/webappsec, IETF datatracker, GitHub): none.
- Name: `manage-sessions` (rationale in EXPLAINER.md), confirmed by the operator on 2026-12-12; the
  GitHub repository is `well-known-manage-sessions`, the local checkout keeps its old directory name.
- Related work in sibling repositories (for context, not part of this hand-off):
  - `../password-rotation/well-known.py` (private repository) is the reference client: it probes
    `change-password`, `passkey-endpoints` and `manage-sessions` with the spec's client rules.
  - `../infostealer-experiments/plan-session-revocation.md` (`signout`) would consume the URL.

## Decisions the operator must take first (blocking)

1. ✅ 2026-12-12: name `manage-sessions`; repository renamed to `well-known-manage-sessions`.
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
   Checked 2026-12-12: KTH is not on <https://www.w3.org/membership/list/> (310 members), so the
   operator joins as an individual and signs the CLA on their own behalf; W3C staff may review the
   request (<https://www.w3.org/community/about/process/guidelines-for-evaluating-individual-requests-to-participate-in-a-group/>).
   ✅ 2026-12-12: done (operator); "Martin Monperrus" is on
   <https://www.w3.org/groups/cg/wicg/participants>. The GitHub link is the operator's word (not
   publicly checkable).
3. [agent, after decision 2] `gh repo edit --visibility public`, enable GitHub Pages from the built
   `index.html` (a CI workflow that runs `make` and deploys), check
   <https://monperrus.github.io/well-known-manage-sessions/> renders. → URL works.
   ✅ 2026-12-12: public, Pages from workflow (commit 0b68a0e); the URL returns 200 with the spec
   title and editor email.
4. [agent] Reference client: add `manage-sessions` to `../password-rotation/well-known.py` (same
   reliability check), run it on the sites of `rotation-knowledge.json`. → expected result today:
   none support it; this becomes the "deployment: 0 sites" baseline quoted in the proposal.
   ✅ 2026-12-12: password-rotation commits 3eb6dda (probe) and 0a4e276 (discount redirects that
   keep the path or go where any unknown path goes: without it all 14 hits were false
   positives; the rule is now in the spec's client requirements). 53 origins, 31 reliable:
   0 `manage-sessions`, 2 `change-password`, 1 `passkey-endpoints`.
   Quoted in EXPLAINER.md and PROPOSING.md.
5. [agent] Explainer (WICG expects one): user problem, proposed solution,
   alternatives considered, security/privacy self-review answers
   (<https://www.w3.org/TR/security-privacy-questionnaire/>).
   ✅ 2026-12-12: EXPLAINER.md.
6. [human] File the proposal issue at <https://github.com/WICG/proposals/issues/new/choose> with the
   text from PROPOSING.md (updated with steps 3–5). → record the issue number here.
   ✅ 2026-12-12: WICG/proposals#327, filed by the operator.
7. [human, agent drafts the messages] Ask for implementer interest: mozilla/standards-positions and
   WebKit/standards-positions issues; password-manager vendors (Bitwarden takes feature requests on
   its community forum, not as GitHub issues); editors of change-password and passkey-endpoints;
   post to public-webappsec@w3.org (PROPOSING.md steps 5–6).
   2026-12-12: all five drafted in OUTREACH.md, with the order to send them; none sent.
   Wake `w-time-1a729b6f` (2026-12-28 10:00, role `well-known-manage-sessions`) reminds the operator
   if A, B or E are still unsent.
8. [agent] Track responses weekly with a `sched` job (project `well-known-sign-out-everywhere`) that
   lists new comments on the issues above; silent when none.
   ✅ 2026-12-12: `track-responses.py` reads `tracked-issues.txt`; sched job `s-7d18e8d4`
   (`manage-sessions-responses`, Mondays 09:00) notifies `claude:@well-known-manage-sessions` only when
   it prints something. Whoever is woken: record the response in EXPLAINER.md "Stakeholder
   feedback", draft a reply for the operator, and say whether it counts toward "Done when".
9. After adoption by WICG chairs: repository transfer to WICG, then WebAppSec; IANA registration
   email (PROPOSING.md steps 7–8).

## Done when

The WICG proposal issue exists and has at least one comment of interest from someone outside the
proposer's organization, or the operator closes the effort. Either way, record the outcome here.
