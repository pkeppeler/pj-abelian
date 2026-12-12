# pj-abelian

Where does the identity of the abelian sandpile on a W x H rectangle switch from a central square to a
full-width band, and why at H/W = 1.3629? This repository tracks an attempt to **derive** that ratio.

* `docs/brief.md`: the problem, conventions, established facts, refuted ideas, rules. Start here.
* `FINDINGS.md`: running log of results, including failures.
* `docs/lines.md`: the parallel research lines, their briefs, branches and status.
* `solver/`: C tools (fast verified identity from a potential guess; brute force; burning test).
* `sandpile/`: Python numerics (DST Poisson, exact potential, loaders, measurements, pipelines).
* `analysis/`: scripts that produce the numbers quoted in FINDINGS.md.
* `data/`: verified identities and data summaries.
* `legacy/`: code and data from the earlier exploratory chat, kept verbatim for provenance.

Write-up (earlier state): https://claude.ai/artifact/7EdDiF875e535HvoG7egS5

## Quick start

```
pip install numpy scipy matplotlib
make -C solver
python -m sandpile.identity brute 100 150 /tmp/e.raw                 # reference identity
python analysis/verify_identities.py data/identities                # re-verify stored identities
```

An identity counts as verified only if it is stable, nonnegative, passes Dhar's burning test and is
Lap of an integer function (the class of 0). Each class has exactly one recurrent configuration, so a
pass proves the result whatever the guess that produced it.
