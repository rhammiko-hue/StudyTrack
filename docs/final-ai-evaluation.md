# Final AI engineering evaluation

## Actual interactions and corrective decisions
| Phase | AI contribution | Human/evidence-based correction |
|---|---|---|
| Planning | ChatGPT planning and setup | Python installer returned 0x80070666; diagnostics showed Python 3.13.7 already installed |
| Requirements | ChatGPT SRS, personas, stories and traceability | Owner approved 15 groups, excluded CSV |
| Design | ChatGPT architecture and security; Claude P07/P07-B | Claude twice disclosed missing documents; owner accepted provisional review, clarified verified SMTP, deletion, date-only and server-local rules |
| Implementation | ChatGPT source and tests | DNS blocked dependency install; isolated checks passed; Codespaces resolved runtime blocker |
| Testing | Gemini P17, ChatGPT evaluation, Pytest and CI | Gemini's manifest-only review did not establish source defects; owner ran tests and rejected initial UI |
| Iteration | ChatGPT redesigned local CSS/templates | Owner supplied browser evidence and passing regression/CI results |
| Documentation | ChatGPT final synthesis | Approval 006; owner must verify evidence and public access |

## Gemini P17 review assessment
Gemini reported 73 archive entries and limited source-body inspection, with verdict “Conditionally Ready (Pending CI Test Execution & Missing Test Expansion).” It proposed CI installation, secret guards, priority/analytics/reminder tests and negative authentication checks. It did not execute the application.

| Finding | Disposition and evidence |
|---|---|
| Missing CI dependency installation | Rejected as a defect: v4 `.github/workflows/tests.yml` already runs `python -m pip install -r requirements.txt` before pytest. CI later passed. |
| Missing production secret guard | Rejected as stated: v4 `config.py` raises RuntimeError if production lacks SECRET_KEY; local key is generated randomly. Broader deployment review remains useful. |
| Missing priority tests | Partly incorrect: `tests/test_logic.py` already tests urgency boundaries, completion and tie order. More priority levels would improve coverage. |
| Analytics/reminder/negative tests | Partly accepted: empty analytics and selected negative ownership/CSRF checks exist; broader tests remain pending. |
| Minute-level overdue scenario | Rejected: approved date-only deadlines mean yesterday overdue, today not overdue. |
| Claim that application tests had passed at initial review | Corrected: initial full suite was blocked; later Codespaces results establish passing tests. |

## Lessons
Require reviewers to quote actual source lines and identify inaccessible inputs. A filename or plausible recommendation is not evidence of a defect. Preserve original responses, including incorrect claims, alongside corrections. Use executable tests and human observation to validate changes. The original UI was functional but the owner rejected its appearance; the redesigned interface improved visual hierarchy without changing the approved business logic. No independent model was given credit for running tests it did not run.

This document summarizes actual interactions; it is not a verbatim transcript. Earlier Claude response and review prompt are retained in the historical docs. The original Gemini response and prompt should be retained as screenshots. Exact prompts not preserved in files must be captured from the actual conversations, not reconstructed as evidence.
