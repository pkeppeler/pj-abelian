# L14 identities

Quarter identities of the W × H grid (sink at the boundary), in L1's format: the top-left quarter
(⌈W/2⌉ × ⌈H/2⌉ cells), 2 bits per cell, xz-compressed. Load with `sandpile.core.load(path, ⌈W/2⌉, ⌈H/2⌉)`.
Every file passed Dhar's burning test when it was produced, and each was regenerated independently with a
byte-identical result (see `../NOTES.md` sec. 5 and `FINDINGS.md`).

| File | Grid | Cap |
|---|---|---|
| `w19200_h28800.q.2bit.xz` | 19200 × 28800 | 13084 |
| `w24000_h36000.q.2bit.xz` | 24000 × 36000 | 16355 |
| `w28800_h43200.q.2bit.xz` | 28800 × 43200 | 19625 |
| `w33600_h50400.q.2bit.xz.part00`, `.part01` | 33600 × 50400 | 22896 |

The 33600 file (6,128,536 bytes) is over the repository's 5 MB per-file limit, so it is stored in two parts.
Reassemble and check it with:

    cat w33600_h50400.q.2bit.xz.part00 w33600_h50400.q.2bit.xz.part01 > w33600_h50400.q.2bit.xz
    sha256sum -c w33600_h50400.q.2bit.xz.SHA256SUMS

The whole file's sha256 is b3723c01ef21bb9188628d60ebeadadd7e7b251fe19662720db75984c721f6f8, the same as in
`../results/w33600_summary.json`. The decoded quarter (uint8, row-major) has sha256
a0674f484b2512e1fd15f4ba2e6674e0934a7d935fc65100e8cca08c41b31a8b.
