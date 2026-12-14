"""Pack a verified quarter identity and measure its cap (line L34 cloud job).

usage: python3 record.py W H e.raw out.q.2bit
  e.raw       quarter identity, uint8, row-major, Hq x Wq (output of qid34)
  out.q.2bit  the project's packed format before xz: 2 bits per cell, cell k in bits 2(k mod 4).. of byte k div 4,
              zero padded (sandpile.core.save_2bit_xz writes the same bytes; the job compresses with xz afterwards)
Prints one JSON object: cap c (rows above the band of 2s that reaches the middle), value counts, sha256 of e.raw.
Works in row blocks; memory is a few hundred MB at any size.
"""
import hashlib, json, sys
import numpy as np

def main():
    W, H, src, dst = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
    Wq, Hq = (W + 1) // 2, (H + 1) // 2
    a = np.memmap(src, np.uint8, mode="r")
    assert a.size == Wq * Hq, ("size", a.size, Wq * Hq)
    a = a.reshape(Hq, Wq)
    sha = hashlib.sha256(); counts = np.zeros(4, np.int64); full2 = np.zeros(Hq, bool)
    carry = np.zeros(0, np.uint8)
    step = max(1, (1 << 26) // Wq)
    with open(dst, "wb") as fo:
        for r0 in range(0, Hq, step):
            blk = np.ascontiguousarray(a[r0:r0 + step])
            assert blk.max() <= 3
            sha.update(blk.tobytes())
            counts += np.bincount(blk.ravel(), minlength=4)[:4]
            full2[r0:r0 + step] = (blk == 2).all(axis=1)
            v = np.concatenate([carry, blk.ravel()])
            n4 = len(v) // 4 * 4
            carry = v[n4:].copy(); v = v[:n4].reshape(-1, 4)
            fo.write((v[:, 0] | (v[:, 1] << 2) | (v[:, 2] << 4) | (v[:, 3] << 6)).astype(np.uint8).tobytes())
        if len(carry):
            v = np.concatenate([carry, np.zeros(4 - len(carry), np.uint8)])
            fo.write(bytes([int(v[0] | (v[1] << 2) | (v[2] << 4) | (v[3] << 6))]))
    # cap: the last quarter row is the middle of the grid; the band of 2s must reach it
    c = None
    if full2[-1]:
        t = Hq - 1
        while t > 0 and full2[t - 1]: t -= 1
        c = int(t)
    print(json.dumps({"W": W, "H": H, "Wq": Wq, "Hq": Hq, "cap": c, "band_rows_in_quarter": (Hq - c) if c is not None else None,
                      "counts": [int(x) for x in counts], "sha256_quarter_raw": sha.hexdigest()}))

main()
