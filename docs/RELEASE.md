# Release acceptance and TradeAdviser distribution

There is no verified published TST distribution at this revision. This project has separate MT4 and MT5 source and must ship separate, fresh build artifacts. Source version declarations are historical identifiers, not release evidence.

## Release gate (fail closed)

- [ ] Rotate/revoke historically exposed credentials and complete an independent full-source and history security review.
- [ ] Review third-party include licenses and distribution rights; resolve dependency/installer provenance.
- [ ] Run the source safety CI and unit checks on the exact release commit.
- [ ] Independently compile each intended platform in the official corresponding MetaEditor. Record exact compiler/build version, OS, source commit, compilation result and dependency inventory. Do not use repository-tracked or previous compiled files.
- [ ] Test the exact binaries on clean isolated demo terminals, including initialization, private bot routing, unauthorized and duplicate events, restart, broker constraints, and full order lifecycle with independent broker reconciliation. Capture sanitized evidence. No real-money operation is permitted by this checklist.
- [ ] Complete independent security review and authorization/compliance acceptance for any proposed live execution scope.
- [ ] Prepare a versioned, platform-specific artifact from the verified compiler output only; publish SHA-256 and byte length. Do not include credentials, presets, account data, terminal logs, proprietary installer files or unrelated binaries.
- [ ] Verify that a download matches the reviewed artifact's exact byte length and digest. Record the exact release commit, tag, platform, version, artifact name, digest, size, compiler and demo evidence.
- [ ] Obtain owner release approval before creating a version tag, publishing a release or updating a production catalog entry.

## Planned distribution contract

The public customer entrypoint is [TradeAdviser.org/download](https://www.tradeadviser.org/download). The release catalog must remain unavailable until the full acceptance gate is satisfied. It may link to an approved, version-tagged GitHub release asset, with explicit platform, version, size and SHA-256 checksum. It must not link to a raw branch file, unverified historical EX4/EX5, moving latest-build URL or arbitrary external URL.

GitHub Actions in this repository perform source safety checks only. They do not create MetaTrader binaries, publish Docker images or confirm financial settlement. The legacy Dockerfiles and shell launcher are retained/documented for evaluation; they are not supported release methods.

After owner approval, download the immutable release asset and independently verify its checksum before catalog activation. Windows PowerShell users can use `Get-FileHash -Algorithm SHA256 <file>` locally. A matching digest authenticates correspondence with the reviewed bytes, not the absence of defects. Remove a catalog entry immediately if an artifact is revoked or a security problem is discovered.
