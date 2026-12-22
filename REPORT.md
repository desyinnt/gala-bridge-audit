# Gala bridge on Ethereum: one signing key and one owner wallet (18 December 2026)

Independent review from public data. Times are UTC. "Measured" means read from the chain by the script in this repository; "reported" means taken from a source in section 9.

## 1. Summary

At 18:59:59 on 18 December 2026 the owner wallet of Gala's Ethereum bridge unpaused the contract and, **in the same block**, submitted 31 withdrawal messages. Eleven minted **3.5 billion GALA**. Twenty emptied the bridge's holdings of twenty other tokens to a single address. Six minutes later the same wallet paused the bridge again.

Every message carried one valid signature, and all 31 recover to `0xf6901089c82b056858eea367bd252615b7634af0`. At that time this was **the bridge's only registered authority**.

Two things were therefore needed: use of the owner wallet, and use of the signing key. Both were single keys. How they came to be used is not publicly confirmed.

| | |
|---|---|
| Severity | Critical |
| Loss | 2,974 ETH, about $4.63 million, sent to Tornado Cash (reported) |
| Class | Key or signing-system compromise; single point of failure |
| Bridge | `0x9f452b7cc24e6e6fa690fe77cf5dd2ba3dbf1ed9` |
| Status when checked (22 December) | Bridge paused; owner and authority both replaced |

## 2. Timeline

| Time | Block | Event |
|---|---|---|
| 18:50:59 | 26659142 | Owner wallet pauses the bridge (`0x89ae121fd7c13f16ffdfcb74d8778177b8c592e972b0e0e188e8f9c6ccf6de90`) |
| 18:54:35 to 18:59:23 | | Address `0x425c…ccae` sends 0.5 ETH ten times to wallets that are about to receive GALA |
| **18:59:59** | **26659186** | **Owner wallet unpauses (`0xd880d30e1496f36d4c0a5308b8a2a2d5098b6f2640963544856bfddb98425663`), then submits 31 `bridgeIn` calls at consecutive positions in the block** |
| 19:06:11 | 26659217 | Owner wallet pauses again (`0x42085feed8bb0f9afab4cb38eec6c7efd9a2d52ef6c19b0ec7ee8823941be384`) |
| 19:27:23 | 26659323 | Ownership moves to `0x4f879db6203a29c8c2c32bc164afa3138ae23f37` (`0x10720e38d99250db37ac7804445f33ec7fc27db900a32da1853530ea97f2bc3d`) |
| After block 26659400 | | The signing authority is replaced by `0x6a8f7b3db5296b34548bdc6bdc1e1ddb6966acc4` (in place by block 26665000) |

The funding transfers show the operation was prepared. The money came from the same address that then received the bridge's tokens.

## 3. What left the bridge

All measured. The full list with hashes is in `evidence/evidence.json`.

**Minted:** 10 × 210,000,000 GALA and 1 × 1,400,000,000 GALA, each to a different address.

**Released to `0x425c9ac2c7ff41a0018da7b15def4928a116ccae`:**

| Token | Amount | Token | Amount |
|---|---:|---|---:|
| WETH | 431.68 | CRV | 61,566.12 |
| WBTC | 11.722 | AAVE | 60.55 |
| WXRP | 206,649.86 | UNI | 1,133.46 |
| USDC | 121,279.91 | NEXO | 8,282.30 |
| USDT | 59,606.59 | ETHFI | 9,716.78 |
| FET | 985,548.96 | MEME | 9,569,638.1 |
| WLD | 252,584.14 | ARB | 21,925.04 |
| SHRAP | 282,291,260 | ENA | 20,121.77 |
| ONDO | 155,374.78 | SNX | 14,732.50 |
| CHZ | 3,862,962.1 | VIRTUAL | 48,558.59 |

## 4. Root cause

The bridge source is verified. `bridgeIn` accepts a message when `verifyMessage` finds enough valid signatures from the registered authorities. The rule is:

```solidity
return 3 * sigLength >= 2 * allKeys;
```

That is a two-thirds rule, and a sound one for a real group of signers. Here `authoritiesLength()` returned **1**, so one signature met it. The contract was built for a committee and run with a single key.

The owner role was also a single wallet, and the only one able to unpause. Together, the pause protected users only while both keys were safe.

**One theory can be ruled out.** A tracker suggested replayed signatures. The contract records the hash of each accepted message and rejects a second use (`BRIDGE_MESSAGE_USED`). All 31 calls succeeded, so none of the 31 messages had been accepted by this contract before. They were new messages with valid signatures.

**What remains open:** whether the keys were stolen, an internal signing service was abused, or someone with access acted. Gala confirmed the incident but had not published the cause.

## 5. Findings

| # | Severity | Finding |
|---|---|---|
| 1 | Critical | One registered authority, so one signature could release every asset |
| 2 | Critical | One ordinary wallet held the owner role, with no multisig and no time delay |
| 3 | High | Unpausing and withdrawing were possible in the same block |
| 4 | High | No cap on minting or releases; one message minted 1.4 billion GALA |
| 5 | Medium | The old signing key was still registered at block 26659400, 43 minutes after the theft, with only the pause preventing its use |

## 6. Where the money went

- Measured: 1,290.03 ETH left the receiving address for `0xb362e142793d933ff205e027e25d4a739eef467c` at 20:03:11 (`0x3b06f6de197c73f6144ef3eab96c136054088ab746bbbad9c772f90675412595`).
- Reported: 2,974 ETH in total went to Tornado Cash, and about 282 million SHRAP stayed in a linked wallet.
- Reported: a further 184.38 billion GALA was minted on Solana. We did not check Solana.
- Estimates of the loss run from $1.8 million (bridge assets only) to $5.8 million (including minted GALA).

## 7. Recommendations

1. Register at least five authorities on separate systems, and make the contract reject fewer than a fixed minimum.
2. Move the owner role to a multisig with a time delay. Let a separate key pause quickly, but never unpause.
3. After an unpause, wait a set period before accepting messages.
4. Cap mints and releases per token per day.
5. Replace signing keys at the same time as the owner after an incident, not later.
6. Alert on any `unpause` that was not scheduled.

## 8. Limits of this review

- The way the keys were used is unknown. "Compromise" is the likely reading, not a proven one.
- We did not examine GalaChain or Solana.
- Proceeds from selling the minted GALA were not calculated.
- No claim is made about who controls any address.

## 9. Sources

- GNcrypto, <https://www.gncrypto.news/news/gala-exploit-mints-3-5b-tokens-moves-4-6m-to-tornado-cash/>
- KuCoin news, <https://www.kucoin.com/news/flash/gala-games-confirms-security-incident-halts-galachain-and-cross-chain-bridge>
- DefiLlama hacks list, <https://defillama.com/hacks>
- Contract source from Sourcify (implementation `0x137d4247fe6dda542ded9e1eb617726a90f2d975`); transaction list from Ethplorer; Ethereum public nodes
