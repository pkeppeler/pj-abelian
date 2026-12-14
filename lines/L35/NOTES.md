# L35 working notes

## Plan (sizes are rough Lean line counts)

1. Definitions + non-vacuity (done: Defs, Gamma, Touch, NonVacuity).
2. Step A at this pin (done: StepA/*, copied from L8 with two proof-line fixes).
3. C2 glue (~700): our test-function notions -> the viscosity library's semijet notions through an operator
   G(X) := infDist X (int Γ₃)ᶜ - infDist X (cl Γ₃) on the symmetric part (G ≥ 0 iff X ∈ cl Γ₃, G ≤ 0 iff
   X ∉ int Γ₃); closed semijets; Ishii relation => X ≤ Y; CIL Lemma 3.1 (penalisation), which the library
   does not state on its own.
4. (G2), barriers 2.2 for u_n (~300).
5. Lemma L 2.3 (diagonal compactness through integrality) (~500).
6. Half-relaxed limits, and the minimiser / maximiser lemma (~600).
7. 2.4 (u_* super), 2.5 (u^* sub) (~1000).
8. 2.6 comparison, T1, uniqueness (~600).
9. 2.7 half-strip (~300).
10. Step C: Lemma 3.1 barrier below a row, T3, and H_switch(W)/W -> 2 h_inf (~600).

## Viscosity library at our pin

One-token break in JetsAndFTC.lean:92 (smulRightL signature). See STATUS. Relevant library facts:
- `ViscositySolns.Comparator.challenge_ishii_lemma` (quadratic-penalty Ishii lemma, Aleksandrov discharged).
- `hessian/IshiiMatrixRelation -> X <= Y`: Comparison/MatrixInequalities/QuadraticModel.lean:394.
- `viscositySubsolution_iff_smoothTestFunctionSubsolution` (and super): CIL sec. 2.
- Semijet negation, shifts, closures: Semijets/Calculus/ShiftsClosedness.lean.
