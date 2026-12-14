# L37 notes (working file; the referee reads STATUS.md and the Lean only)

## 2026-12-14 setup
- Toolchain v4.37.0-rc2 unpacked from the GitHub release; `lake exe cache get` fetched Mathlib a7bad5ae from
  cache.mathlib.org (9187/9187 files; this works in this sandbox now, unlike L33's PHASE_A note).
- Papers read from arXiv (1208.4839v2, 1309.3267v4) in the session scratchpad; not committed.

## Plan (sent to the orchestrator 2026-12-14)
0. Conventions plus named statements for every C1 item (unblocks L36).
1. C1(a): AnnalsThm12 ⇒ C1a1, C1a2 (done), plus band packing membership for the circles L36 uses (Ford x = 0,
   wall Fords x = ±2, successors).
2. C1(c) Prop. 2.8, proved (generic in a closed downward-closed G).
3. C1(b) Thm 5.5 with Defs 5.1, 5.6-5.8.
4. C1(d)-(f) Thms 7.1, 7.2, Sec. 7.2. Risk: the C^{1,1} claim in 7.2 has a one-sentence proof in LPS.
   - Bounded piece Hessians do not give a uniform Lipschitz bound on Du_k, since S_k is not convex.
   - The residual set has Hausdorff dimension > 1, so Eilenberg / Lemma R does not apply inside fills.
   - A written proof is needed before Lean.
