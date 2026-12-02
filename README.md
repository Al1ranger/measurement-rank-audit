# MeasurementRankAudit

MeasurementRankAudit determines which quantities are fixed by a set of published measurements. It uses exact rational row reduction and returns a checkable solution, nullspace basis, or contradiction.

`index_report(coordinate, commitment)` takes a GitHub commit path and the SHA-256 of a report. The report contains two to four named quantities and one to six readings with integer values and prose definitions. The leader and validators independently fetch and verify the full report. Each uses an LLM to extract the positive and negative terms of each active definition. The contract converts those terms to coefficients in alphabetical quantity order. Consensus compares the full evidence and exact coefficient matrix.

`get_report(commitment)` returns the evidence and analysis. A unique analysis has a particular solution and no free directions. An ambiguous analysis exposes a nullspace basis. An inconsistent analysis gives multipliers that annihilate every coefficient column while combining the readings to a nonzero result. An unresolved row makes the report unknown.

`identify(commitment, contrast)` accepts JSON integer weights in quantity order, each between −4 and 4. If every free direction leaves the contrast unchanged, the query returns its exact value. Otherwise it returns a direction and a nonzero change. Rational values are pairs of numerator and positive denominator.

The fictional fixtures contain two readings of 10. Interpreting the second reading as a difference determines both quantities. Interpreting it as a repeated sum leaves the individual quantities ambiguous while still determining their sum.

Install `requirements-dev.txt`, then run `python -m pytest tests -q` and `genvm-lint check contracts/MeasurementRankAudit.py`.

[Submission](SUBMISSION.md) · [StudioNet proofs](LIVE_PROOFS.md)
