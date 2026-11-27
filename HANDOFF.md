# Publication handoff

Published the sanitized [repository](https://github.com/RahilBhavan/tokenized-stock-corp-actions) on main.

**DONE** · Prepared a single parentless publication root on `main`. It contains original research, a reduced evidence export, chain request pins and source references. The root uses Rahil Bhavan’s public GitHub noreply identity. The original captures are checksum-verified in ignored `data/evidence/`. Rahil approved the MIT License for project code on November 27, 2026. Third-party filings and data retain their own terms. [License](LICENSE)

**PARTLY DONE** · A clean checkout verifies 46 exported rows, including 22 unique measured deployment observations. Fresh chain checks matched Coinbase Apple, Ondo SOXXon including its pause boundary, issuer-anchored SPYx and RHJ COST. All 22 request recipes also matched the original captures in offline checks. Public verification does not rerun every historical market-data and issuer-source check. The restricted and volatile inputs block byte-for-byte public replay. Full private replay remains available for someone with authorized access to the originals.

**NOT DONE** · December follow-up measurements, and later quality fixes. Actual reinvestment prices, deductions, trading availability and fills remain unknown.

## Historical review provenance

These identifiers refer to the pre-publication local history. The root carries their attribution and findings as text. Sonnet’s **FAIL** applies to `863634e0a5343c6f3c50eee8110750629d3d41ed`. Sol implemented one repair at `4ced29e9d2e06d3af75a5c4ee1204c4e79d9f0a1`, which Astra verified. Opus scored the subsequent reviewed head `f06a340b2aef3ca88ccd69881686ad3accf2dde0` **6/10**. See [Decisions](docs/DECISIONS.md), [Quality review](docs/QUALITY.md) and [scorecard](QUALITY.json).

The old `main` tip was `c7f5300a8b911a397dd66f9430b8e5c0fd739f9a`. Earlier build IDs were `f6f0e0bc64be4f0e483265a877ccf60be4f692c4`, `f9f11afc254630d71e085f5942e6845dc2198892`, `6e8b5d706ef13cd7fac14f1b36a17182a69ab8aa` and `b234b0f99e66b84b3a5679275f2ba724e5c7af54`.

## Verify the publication tree

From the repository root:

```bash
git rev-list --count main
git rev-list --parents main
git log main --format='%an <%ae>%n%cn <%ce>'
git ls-tree -r --name-only main
git check-ignore data/evidence/slice1/rpc.json data/fresh/check.json
git remote -v
python3 scripts/verify_results.py
```

Expect one commit and no parent IDs. The tree should contain only the public reports, plan, request pins and hash index under `evidence/`. Check that raw source bundles and a `data/` tree are absent. Verify the [MIT License](LICENSE) and its copyright line. Run the [README commands](README.md#run-it) from a fresh export for the clean test count, offline arithmetic and chart SVG. Run the [exact replay commands](docs/SOURCES.md#fetch-and-replay) with the original cache. The original four replays matched byte for byte and the original slice 1 replay produced five rows. The registry fetch matched its recorded upstream SHA-256.

The baseline audit scanned 34 commits, 48 paths and 87 unique blobs reachable from local refs. It checked author and committer metadata, paths and content for private references, credential signatures and token-bearing URLs, and inspected image metadata. Private metadata was present in the old objects. The parentless publication tree and its commit metadata received a separate scan. Hex values retained in the public tree are evidence identifiers, request calldata or hashes. Legacy local refs and reflogs can still retain private history. Export or push only the explicit `main` ref. Avoid mirroring the repository or transferring its Git directory or ignored caches.

## Removed inputs and publication decision

The [source inventory](docs/SOURCES.md#original-evidence-inventory) maps the 30 original files and superseded variants to their source URLs, dates and SHA-256 values. The [rights review](docs/SOURCES.md#redistribution-review) covers provider payloads and projections, embedded catalog objects, historical price rows, ABI excerpts, and legal documents. Those originals are omitted from the public history. The PNG is the project’s original analysis figure. Font files are upstream dependencies. The tracked chart’s original SHA-256 is `3b5eb1f505f99679fbdca4846792ec1c45fa3f4749937ac9959ad55421af003d`.

Astra verified the sanitized root and pushed main. The candidate is for publication as a research report with conditional source replay. The source bundles require clear redistribution rights before inclusion. Public replay of volatile history remains conditional on source access. Product findings and the cutoff charts are historical. The December run remains manual.
