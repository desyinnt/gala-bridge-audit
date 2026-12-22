# Gala bridge on Ethereum: one signing key and one owner wallet (18 December 2026)

Unpause and 31 withdrawals, all in one block. An independent review from public data, with a read-only script that reproduces the on-chain evidence.

| | |
|---|---|
| What happened | The owner wallet unpaused the bridge and submitted 31 signed messages in the same block, minting 3.5 billion GALA and releasing 20 other tokens |
| Loss | 2,974 ETH, about $4.63 million (reported) |
| Root cause | The bridge had one registered signer and one owner wallet; both were used. How is not confirmed |
| Ruled out | Replayed signatures on this contract: it rejects any message it has already accepted |

- **[REPORT.md](REPORT.md)**: the full report, with timeline, evidence, root cause, findings and recommendations.
- **[evidence/](evidence/)**: the script's output (`evidence.json`, `run.log`).
- **[scripts/](scripts/)**: the script.

## Reproduce

Python 3.8 or later, standard library only. It takes about a minute.

```bash
python3 scripts/collect.py
```

The script only sends read requests to Ethereum public nodes. It signs and sends no transaction. Balances and other live values change over time, and free public nodes sometimes limit requests; if that happens, run it again.

## Notes

- GalaChain and Solana were not examined.
- Times are UTC. The report marks which facts were measured on-chain and which were only reported by others.
- No claim is made about the identity of any person behind any address.
