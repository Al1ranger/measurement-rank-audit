# StudioNet proofs

[Deployed contract](https://explorer-studio.genlayer.com/address/0x25A83Aa09804E85d8797b14beE126cA359571416) ·
[Pinned source](https://github.com/Al1ranger/measurement-rank-audit/blob/e4dc61d1893d8f1bd1b41bce0f51819bb464aec2/contracts/MeasurementRankAudit.py) ·
[Machine-readable receipts and readbacks](PROOFS.json)

All three transactions finalized with `SUCCESS`, `MAJORITY_AGREE`, and recorded validator execution. Deployed source matched the pinned source after line-ending normalization. Both report readbacks matched the complete pinned source and exact coefficients.

| Transaction | Rank | EAST plus WEST | EAST |
| --- | ---: | --- | --- |
| [Deploy](https://explorer-studio.genlayer.com/tx/0xf40a68148f6051e19fa0faf5e938f5a658e24c9a0d0df974b8171fde8aa31d0e) | — | — | — |
| [Index sum and difference](https://explorer-studio.genlayer.com/tx/0x55aea7ba78e15d07c59e8313af203c6a4ea7a9339fd932625f0259308537f391) | 2 | 10 | 10 |
| [Index repeated sum](https://explorer-studio.genlayer.com/tx/0xb76b7e28939c86426d45c42b9d3c175a6a9e2cab9a61519ae58a211dd7b3cf6c) | 1 | 10 | Unidentifiable |

The repeated-sum report returned direction `[-1, 1]`. Independent checks confirmed that this direction leaves both measurement rows fixed and changes EAST by −1. Both reports use fictional readings and the same values.

`npm ci` followed by `node scripts/live.mjs --verify-only` rechecks the three receipts, deployed source, evidence, and exact witnesses.
