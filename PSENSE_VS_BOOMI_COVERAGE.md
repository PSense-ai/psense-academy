# PSense vs Boomi: topic coverage review (2 Dec 2026)

Nikhil's topics from 1 Dec: **SLAs, escalation matrix, rule-based decisions, presets, document processing**, plus other features where PSense is better. This file checks each one against the three episodes made so far and the plan (`PSENSE_VS_BOOMI_PLAN.md` E1–E11, `PSENSE_VS_BOOMI_ADVANTAGES.md` A1–A17).

## Made so far (all on SCD 1.2.90, captured from real runs)

| Ep | Title | What it shows |
|---|---|---|
| 1 | An order fails at 2 a.m. | retries that back off (A5) · a person in the flow (A1) · SLA deadline → ESCALATED by itself (A2) · operator queue (A3) · dry-run replay, then live (A6) |
| 2 | Nobody replied by Friday | approval inside a running flow (A1) · SLA preset file · deadline → ESCALATED · maker-checker: the requester is refused (A4) · who decided, and when |
| 3 | The AI copies. The database counts. | document processing with a vision model on this machine (A8, A9) · exact maths in MongoDB · mismatch → audit ticket |

## Topic by topic

| Topic | Covered? | Where | What's missing |
|---|---|---|---|
| **SLAs** | ✅ yes | ep 1, ep 2 | Only one clock (resolution) and one profile per episode. Not shown: warning threshold, a response clock next to a resolution clock, different targets by priority |
| **Escalation matrix** | ✅ **yes, ep 5** (2 Dec) | 5 | Built and filmed: matrix file (L0 approver 3 min → L1 head of sales 2 min → L2 finance director), a ladder flow (timer → open tickets → EscalationDispatcher → one e-mail + note per new level). Said aloud: the flow sends the e-mails, not the platform; the matrix reaches it through one launch setting. *Before ep 5:* both episodes showed **one step**: "ESCALATED by sla-monitor". A real matrix (level 0 on-call → level 1 manager → level 2 head, each with a grace time, each told by e-mail) is **not built**. Found in the 1.2.90 runtime: chains live in a project's `shared/escalations/overlay.yaml` or the org's `escalations/org.yaml`; contacts can be plain e-mail addresses; a breach can record the next level (`notify_escalation_engine`), and **Escalate with `notify: next_escalation_level`** sends the e-mail. Needs a build and a test (plan E4) |
| **Rule-based decisions** | ✅ **yes, ep 6** (2 Dec) | 6 | Decision node + DMN table (times received · credit · amount → fulfil / duplicate / hold / review, each with a reason on the ticket; no row fits → a person; a cell changed in SCD's DMN editor, relaunch, next order follows it). Publish gate: the 1.2.90 DMN editor 404 bug. *Before ep 6:* ep 2 (one route: ≥ $50,000), ep 3 (a judge mapping); the real feature was not shown: the **Decision node** with several outcomes and **DMN decision tables** with the editor in SCD (A7). Boomi's Decision step is true/false and its Business Rules step accepts or rejects (plan E6). Decision node was checked on 1.2.84 only; DMN demo not built |
| **Presets** | ✅ **yes, ep 7** (2 Dec) | 7 | Profile `order_review` added in SCD's editor → Workflow API ▸ Apply & Restart (4 s) → the next ORDER_REVIEW ticket got a 2-min clock and escalated at the deadline; the layers (core → industry → project → org on top); the "who may decide" preset shown; Boomi extensions credited. *Before ep 7:* ep 1, ep 2 show the SLA preset file ("one line, not code") | Not shown: changing a value and seeing new tickets follow it without touching the flow; the layers (platform → industry → project → org); the "who may decide" transition preset that made ep 2's maker-checker work (plan E5). Mostly ready; needs one rehearsal. Boomi has a real counterpart (process / environment extensions), so this episode must be fair |
| **Document processing** | ✅ yes (AI path) | ep 3 | Only the AI vision path. Not shown: plain OCR (Tesseract) and the PDF parser / document intake nodes (all load "ok" on 1.2.90), e.g. an invoice PDF without any model |
| **Other features** | | | |
| · Bring your Boomi process (A13) | ⏳ next | ep 4, in progress | ready: Act 3 green on 1.2.90 |
| · Test the real thing locally + flows in git (A12, A11) | ❌ | — | test part ready; git "every save is a commit" not yet checked on 1.2.90 |
| · Keep Boomi, PSense owns the exceptions (A14) | ❌ | — | kit overlay act; re-check on 1.2.90 |
| · Ask your processes in plain words (A15) | ❌ | — | risky (chat answers were off on 1.2.35); only if clean |
| · Everything with the Wi-Fi off (A10) | ❌ | — | needs a Wi-Fi-off take (Nikhil, on his Mac) |

## Recommended order from here

1. **Ep 4, Bring your Boomi process** (A13). Ready; already set up.
2. **Ep 5, The escalation matrix** (E4). Build a three-level chain (on-call → manager → head, short grace times for the demo), contacts as e-mail addresses in Mailpit, then film: the deadline passes → level 1 is e-mailed → still nobody → level 2 is e-mailed; the ticket shows the level and the history. First check how the Escalate action passes `notify` on 1.2.90.
3. **Ep 6, Rules, not just yes or no** (E6). The Decision node (re-check on 1.2.90) and a DMN table in SCD's editor: duplicate / hold / fulfil, with the rule that fired written on the ticket.
4. **Ep 7, Presets, not code** (E5). Change the SLA target in the preset, apply, and show the next ticket getting the new deadline; show the "who may decide" preset from ep 2.
5. Then optional: documents part 2 (OCR / PDF, no model), keep Boomi + PSense exceptions (A14), test locally + git (A12, A11).

The marketing plan's episode 5 (SSSPL renewals) needs the customer's consent; the gaps above can replace it.

## Escalation matrix: what 1.2.90 does today (checked in the runtime source, 2 Dec)

| Piece | Status |
|---|---|
| Chains with levels, grace minutes, contacts, channels (YAML) | ✅ in the engine. A project's `src/shared/escalations/overlay.yaml` is read **only** when the Workflow API has `PSENSE_ESCALATIONS_ROOT` (or `PSENSE_REGISTRY_ROOTS`) in its environment. The app's Workflow API settings have no field for it, so SCD must be **started with the variable** (`open -a "PSense SCD" --env PSENSE_ESCALATIONS_ROOT=…`), the same way the kit turns on role guards. The org-hub layer is not passed to the Workflow API either |
| Built-in default chains | `standard` (Low/Medium) and `critical_4hr` (fieldVisit): contacts are `${ticket.assigned_to.manager}` etc., which need an identity directory. Not usable for an e-mail demo |
| At the deadline | ✅ ESCALATED by sla-monitor. With `breach_actions: [transition_to:ESCALATED, notify_escalation_engine]` the engine also records the next level (`escalation.dispatched`, level, contact) on the ticket. **It sends nothing** |
| E-mail to the next level | only on `POST /tickets/{id}/transition {new_status: ESCALATED, notify: ["next_escalation_level"]}`: advances one level and sends the `escalation_notice` template to that level's contact. A contact that is an e-mail address needs no directory. Local mail goes to the dev sink (Mailpit :1025) because `PSENSE_ENV=local` (to confirm in a test) |
| The drawer's **Escalate** button | calls `/escalate`: status only, **no notice** to the next level |
| Moving up a level after the grace time, by itself | **not found**: the SLA reconciler acts once per breach, and no scheduler re-dispatches on grace |

**So an honest episode can show:** the chain file, the deadline escalation with the level recorded, and each next level e-mailed when an escalate-and-notify call is made. That call could come from a small PSense flow on a timer, built from nodes. Without that flow, "it climbs the ladder by itself" can't be claimed.

