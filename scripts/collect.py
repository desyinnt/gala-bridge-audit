"""Gala bridge: replay the owner wallet's calls, recover the message signer, list what left."""
from common import *

ARCHIVE = ("https://rpc.mevblocker.io", "https://eth.drpc.org")  # these serve old state
RPC["eth"] = ["https://ethereum-rpc.publicnode.com", "https://rpc.mevblocker.io", "https://eth.drpc.org"]

BRIDGE = "0x9f452b7cc24e6e6fa690fe77cf5dd2ba3dbf1ed9"
OWNER = "0x7c63e722a7d3ca4fafc29270d82b07e6b07fc564"
ADMIN = (
    ("pause", "0x89ae121fd7c13f16ffdfcb74d8778177b8c592e972b0e0e188e8f9c6ccf6de90"),
    ("unpause", "0xd880d30e1496f36d4c0a5308b8a2a2d5098b6f2640963544856bfddb98425663"),
    ("pause", "0x42085feed8bb0f9afab4cb38eec6c7efd9a2d52ef6c19b0ec7ee8823941be384"),
    ("transferOwnership", "0x10720e38d99250db37ac7804445f33ec7fc27db900a32da1853530ea97f2bc3d"))
FUNDING = [
    "0xdbbe51b237f8628516e69e3172241f3e7034ed712917543b28eac239ad856f97",
    "0xfb365c21d4c4cdb4a6a61daf4a8f445c0393f4cdd0c2bf99ac1c014f53beac62",
    "0xa5a24704daae82df822527d2c0f04e8867ef8216af4a4d566b0876c10a708734",
    "0x41d1050ce74f66d9409a1d2c61636a84e30c8fd3789ee652248b73dc52c80f1a",
    "0x3a24ca7a85c9a6589552258682a1d01a36ae9bf5d47e0e68d6cd9aba1e213838",
    "0x04828e2f414e1cafeec2b698222cf88c72297885ff5edccb2aa4fd55f586449b",
    "0xfce11fb2870e7050832f51e2a029296d57b23ec7fd151bf89ffa01c897ee4674",
    "0xe54e0650185d2f50ce475bb9cdc7e46a62e251dea93ea328154bdff7d25a2fc2",
    "0x4fffe2daaf0c3d41bf6072aa8b065c60710ed6a379deb52e5ee34e12be88a989",
    "0x28504d9a66939b6c27322bcb4ca726bedd0c87aef011be7f45e7d5180fa118f4"
]
WITHDRAWALS = [
    "0xc4fe828cad78b9c0ae720df76a3fff00d3e64bdb2271d991f971f4f1b898af5d",
    "0x14abd3b34eaa8833c0fcc665cbc3fa52043b58e8cf7fe065706acc1e6e58d423",
    "0x1f5a7824efbdf32dc73714368b7047c770250876352a30c4a8135442e76151d4",
    "0xe74949f6c84da229a48bec1f8f4ba18cc89828cf62def0b1c4dc5f4f9064c59a",
    "0xefd4623db57a911a9913646cf66f065ffb6dae02d7a354cda2c59f7c3d9b08e8",
    "0xf42777fc7f59c0b6755b32d448776ecc04a91080af3461e3c8bc30b101e4a737",
    "0xe18bbe48d8e615b16f4bcbdd5e78c785ca23c21a2b9172176650be99f2a28b6a",
    "0xade5bc205174e2f2589da3ae80ecc763ec3ac43aa3fb147f187571b943c41f9f",
    "0xc585e4ca29dd2aa1639befceaf9c549ca1186b2726623f7e2b26431163c75c3e",
    "0x71925bf9f420b2f3a0f9ccf86353218abd9a1982136136281a7b5e47ed734ed7",
    "0x50c6e80cd2a401f3d8e25e8f25f9bdf5f2f6ca7510802cb8facd71cc442d61e1",
    "0xc8f8873d98bb48f71e29a54ccb828b4d0c4b5891565cb0c4c626bf28bd6783a0",
    "0x977d760ec0e2814bedd6d83e2734f229265e9245aef44db12c1d0fed80ffc766",
    "0xb7c7f6373d81b7bd1e9a9131db2068c8e64856c50d5cc3e8ec0e6ca4fdc86e59",
    "0x83cb1d4c246e4d48073055dbf3b7d9648031f349bf477e741aafc4feb3d5e1ad",
    "0x5b7038697c2a9862dd355491027330abfd013a4e43a93805241616fae751a9f2",
    "0xa04a0931e876cbac9c7d2f5f1bb7a2d575559c4edfeeeeddd169bc1a5e1aa4d9",
    "0x44612bc8bf638d11f259c21dd6cdb9d6d533a825f4ee47f3efcdcca05275653a",
    "0x3faa82c5462c7bab3347ffdcbbd7b0d85e96792a129411156593adee7a84d1ee",
    "0x77c87fe0992d6b3732a43d3540f8250866cea534e874104689aaadc410251afb",
    "0xd3f00fc71fa1e486586bc7f57dd0b93cdf2f9d42442f07aef3837c9f4495cb27",
    "0x0e7c1bd7596b19f65599c9cb45129e07098e4707cd88f0b4074ed36c5521e3b3",
    "0x00e1f2d1e4a7ffdc8d1462394a7097bcb141300c5fcf20a000c49e5f721dd826",
    "0x5b69514b6a74d33a9ac44d9570bce4653d5286f5da286b88f06ffa58e4328a0d",
    "0xb4e56aacd463f8cddf0f73d455fe22fe2d582c1ce339b06013951be429cba72d",
    "0x5ae061ef2b6872e82a5ce99c1adca594df7b7de40c3d9e1459bfc0fafbd20a67",
    "0x5bf1f0c05aa2269c89a8d2775bec86c9d24a5c51b8346a8ffba32d1ce866232a",
    "0x2c89b93988cd73ffa43c88085d4fb76fa2396c11e8f5846f6ce033688c52f68b",
    "0xbf3fca70c8f8baca44798db4eb32604806859dd57913255cb7fc67738d13da7e",
    "0x0eb2ff4730d63976f0db3f52938a3b2a2b5604f07a6e8785e93750f7738895c8",
    "0x605da210bfbe3a14057b516f7fd826040dd1c8b0a7c5192a3a6c96054f3ebef0"
]


def admin(item):
    name, h = item
    t = tx("eth", h)
    n = int(t["blockNumber"], 16)
    return {"call": name, "tx": h, "block": n, "time": block_time("eth", n), "sender": t["from"],
            "nonce": int(t["nonce"], 16), "index": int(t["transactionIndex"], 16), "input": t["input"]}


def funding(h):
    t = tx("eth", h)
    n = int(t["blockNumber"], 16)
    return {"tx": h, "time": block_time("eth", n), "from": t["from"], "to": t["to"], "eth": int(t["value"], 16) / 1e18}


def withdrawal(h):
    t, r = tx("eth", h), receipt("eth", h)
    raw = bytes.fromhex(t["input"][10:])
    w = words(t["input"][10:])
    base = 32
    off = base + int(w[5], 16)
    size = int.from_bytes(raw[off:off + 32], "big")
    payload = raw[off + 32:off + 32 + size]
    digest = keccak(bytes.fromhex(w[1]) + int(w[2], 16).to_bytes(2, "big") + int(w[3], 16).to_bytes(8, "big")
                    + bytes.fromhex(w[4]) + payload)
    soff = base + int(w[6], 16)
    sigs = int.from_bytes(raw[soff:soff + 32], "big")
    s = raw[soff + 32:]
    signer = ecrecover("eth", digest, int.from_bytes(s[64:96], "big"), s[0:32].hex(), s[32:64].hex())
    moved = [l for l in r["logs"] if l["topics"][0] == TRANSFER and addr(l["topics"][1]) == BRIDGE]
    l = moved[0]
    sym, dec = token("eth", l["address"])
    minted = any(x["topics"][0] == TRANSFER and int(x["topics"][1], 16) == 0 for x in r["logs"])
    return {"tx": h, "block": int(t["blockNumber"], 16), "index": int(t["transactionIndex"], 16), "sender": t["from"],
            "nonce": int(t["nonce"], 16), "emitter": "0x" + w[1], "sequence": int(w[3], 16), "signatures": sigs,
            "signer": signer, "token": sym, "token_address": l["address"], "amount": int(l["data"], 16) / 10 ** dec,
            "minted": minted, "recipient": addr(l["topics"][2])}


def authority_at(block):
    def q(data):
        for i in range(6):
            try:
                d = http(ARCHIVE[i % 2], {"jsonrpc": "2.0", "id": 1, "method": "eth_call",
                                          "params": [{"to": BRIDGE, "data": data}, hex(block)]}, tries=1, timeout=10)
                if d.get("result"):
                    return d["result"]
            except RuntimeError:
                pass
            time.sleep(1)
        raise RuntimeError("no archive node answered for block %d" % block)
    k = int(q(selector("authoritiesLength()")), 16)
    return {"block": block, "owner": addr(q("0x8da5cb5b")),
            "authorities": [addr(q(selector("getAuthority(uint256)") + "%064x" % i)) for i in range(k)]}


history = pmap(authority_at, (26659141, 26659185, 26659323, 26665000), 2)
adm = pmap(admin, ADMIN)
fund = pmap(funding, FUNDING)
wd = sorted(pmap(withdrawal, WITHDRAWALS, 5), key=lambda x: x["nonce"])
for a in adm:
    print(a["time"], a["block"], a["index"], a["call"], a["sender"], "nonce", a["nonce"], a["tx"])
for f in fund:
    print("funding", f["time"], f["from"], "->", f["to"], f["eth"])
for x in wd:
    print("%d %d %s %.8g mint=%s -> %s signer %s seq %d sigs %d" % (x["nonce"], x["index"], x["token"], x["amount"], x["minted"], x["recipient"], x["signer"], x["sequence"], x["signatures"]))


for x in history:
    print("authority", x)
n = int(call("eth", BRIDGE, selector("authoritiesLength()")), 16)
now = {"authorities": [addr(call("eth", BRIDGE, selector("getAuthority(uint256)") + "%064x" % i)) for i in range(n)],
       "owner": addr(call("eth", BRIDGE, "0x8da5cb5b")), "paused": bool(int(call("eth", BRIDGE, "0x5c975abb"), 16))}
now["implementation"] = addr(rpc("eth", "eth_getStorageAt", [BRIDGE, "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc", "latest"]))
exit_tx = funding("0x3b06f6de197c73f6144ef3eab96c136054088ab746bbbad9c772f90675412595")
print("exit", exit_tx)
print("now", now)
save("evidence.json", {"checked": utc(time.time()), "admin_calls": adm, "prefunding": fund, "withdrawals": wd, "authority_history": history, "bridge_now": now, "largest_exit": exit_tx})
