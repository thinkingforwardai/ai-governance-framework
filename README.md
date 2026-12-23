[![Thinking Forward](https://raw.githubusercontent.com/thinkingforwardai/.github/master/profile/assets/thinking-forward-banner.png)](https://thinkingforward.ai/)

# AI Governance Framework

Document pilot boundaries, approval evidence, escalation and rollback in an offline workflow review.

## A pilot review that ends with a decision

Use this review before a supervised trial. The local checker flags missing information and failed controls. The accountable owner still decides whether the pilot can proceed. It does not certify compliance.

1. Copy [review.json](review.json) outside this repository. Name the workflow, owner and allowed actions. Use internal evidence references and keep the evidence in your own system.
2. Agree on a baseline, benefit threshold, error ceiling and stop conditions before examining the results.
3. Ask the named reviewers to test each control below. Record a reference and set its status to `pass` or `fail`. Leave unresolved checks as `pending`.
4. Run `python3 check.py /path/to/review.json` with Python 3.10+. Exit 0 means the record is ready for human review, 1 means hold and 2 means invalid input.
5. Record the human decision and expiry in your own change system. Repeat the review after changes to the model, data, scope or permissions.

| Control | Evidence | Stop condition |
|---|---|---|
| access | Data owner confirms scope and an out-of-scope test | Any cross-customer disclosure |
| quality | Process lead compares matched cases and exceptions | Error ceiling exceeded |
| economics | Finance reconciles realized costs and rework | Missing baseline or benefit below threshold |
| human_review | Operations tests rejection and override | Any consequential action without approval |
| recovery | Service owner rehearses fallback and reconciliation | An outstanding operation cannot be traced |
| monitoring | On-call owner receives a trial alert | A critical exception reaches no owner |

## Example decision

A team wants to recommend changes to fibre installation appointments. The dispatcher must approve the exact slot. During a test, a retry creates two bookings. Set recovery to fail and keep the existing manual process. Reconcile both bookings, correct retry handling and repeat the test with a fresh evidence reference. A favorable cost estimate cannot override the failure.

Use [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) for a broader risk review. The control names above are our own. See [architecture examples](https://github.com/thinkingforwardai/enterprise-ai-architecture) for test scenarios.


## Sources and citation

[Jakub Polec](https://jakubpolec.com/) · [Thinking Forward](https://thinkingforward.ai/)

[Interactive report](https://thinkingforward.ai/value-2027/) · [PDF](https://thinkingforward.ai/value-2027/playbook.pdf) · [Hugging Face](https://huggingface.co/datasets/jpolec/enterprise-ai-value-index-2027) · [Kaggle](https://www.kaggle.com/datasets/jakubpolec/enterprise-ai-value-index-2027)

[Citation](CITATION.cff) · [BibTeX](CITATION.bib) · [MIT](LICENSE) for original repository material. External works retain their own terms.
