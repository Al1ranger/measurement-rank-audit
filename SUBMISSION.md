# MeasurementRankAudit — Exact Identifiability from Published Measurements

**Contribution type** Builder → Intelligent Contracts

MeasurementRankAudit determines which quantities a set of published measurements actually fixes. It performs exact rational row reduction and returns a solution, ambiguity directions, or a contradiction witness. Readers can also query whether a particular linear combination has a unique value.

The leader and validators independently fetch the complete commit-pinned report and verify its SHA-256. Each uses an LLM to identify the positive and negative terms of the active measurement definitions. The contract normalizes the terms into a signed coefficient matrix. Consensus compares the full evidence and every coefficient exactly.

The fictional fixtures both contain readings of 10. A sum and a difference determine EAST as 10 and WEST as 0. Two copies of the sum determine only EAST plus WEST. The direction `[-1, 1]` leaves both readings unchanged and changes EAST, which gives a direct witness of ambiguity.

GenVM lint and five tests passed. The tests verify solutions, ranks, homogeneous directions, and contradiction witnesses across 729 small systems.

StudioNet finalized the deployment and both report registrations with majority agreement. Live reads verified both exact ranks and the ambiguity witness. The deployed source matched the pinned repository source.

[GitHub repository](https://github.com/Al1ranger/measurement-rank-audit) ·
[StudioNet deployment](https://explorer-studio.genlayer.com/address/0x25A83Aa09804E85d8797b14beE126cA359571416) ·
[Verified receipts](https://github.com/Al1ranger/measurement-rank-audit/blob/main/LIVE_PROOFS.md)
