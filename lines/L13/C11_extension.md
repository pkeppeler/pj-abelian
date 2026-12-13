# L13 task 1: the C^{1,1} fill of an acute gap, with a complete proof

Replaces, for our use, the citation **C1(e)** (LPS Thm 7.2, whose C^{1,1} extension has a one-sentence proof in LPS)
and, as by-products, **C1(d)** (LPS Thm 7.1: the finite-level structure of the triangulation) and **C1(f)** (LPS
sec. 7.2: full measure), for the acute gaps of `lines/L9/PROOF.md`. Written to be refereed: numbered steps, every
hypothesis named, every cited input listed in sec. 9.

References: LPS = Levine-Pegden-Smart, *Apollonian structure in the abelian sandpile*, GAFA 2016, arXiv 1208.4839v2
(numbering as in v2). L12 = `lines/L12/NOTES.md` (de Rham curves). L10 = `lines/L10/NOTES.md`. Scripts and logs are in
`lines/L13/` (sec. 8).

----------------------------------------------------------------------------------------------------------------------

## 0. What is proved, and where PROOF.md uses it

**Setting (an acute gap of our construction).** Three outer quadratics phi_1, phi_2, phi_3 of u* (seam P side, seam Y
side, or a wall family) whose Hessians are m(C_1), m(C_2), m(C_3), C_s pairwise externally tangent proper circles of
the band packing (Ford circles of a Farey triple), C^1-matched pairwise at three non-collinear contacts x_1, x_2, x_3
(x_s = contact of the two pieces other than s), and satisfying the **chord rule**: the edge x_t x_u is perpendicular to
(o_s - o_0)^{1/2}, C_0 the successor (inner Soddy circle) of (C_1, C_2, C_3); equivalently, A2's matrix is
B = m(C_0)^- (referee 4, C2: without this hypothesis the reduction to K(omega) fails for general triples whose outer
Soddy circle is proper; for our Ford triples it is verified in sec. 7, Lean). R is the open region bounded by the three
fill arcs gamma_s = D(x_t, c_s, x_u) with tangent-rule apexes c_s (3.1, sec. 7) (gamma_s is the boundary arc of piece s
from x_t to x_u; (s, t, u) always denotes a permutation of (1, 2, 3)).

**Theorem F (fill theorem).** There is a function ubar on cl R such that:
* (F1) **matching:** ubar = phi_s and D ubar = D phi_s on gamma_s, for s = 1, 2, 3;
* (F2) **C^{1,1} with explicit constant:** ubar is differentiable on cl R (one-sided at the boundary) and for all
  x, y in cl R
      |D ubar(x) - D ubar(y)| <= L |x - y|,      |ubar(y) - ubar(x) - D ubar(x).(y - x)| <= (L/2) |y - x|^2,
  with L = 1 + rho/2, rho = max_s (|o_s| + r_s) (o_s, r_s = centre, radius of C_s);
* (F3) **structure:** cl R = N u (union of closed "Apollonian triangles" V_C), one for each circle C of the downward
  packing A^-(C_1, C_2, C_3) other than C_1, C_2, C_3; the V_C have pairwise disjoint interiors; ubar is a quadratic
  with Hessian m(C) on V_C; |N| = 0. Quantitatively, the part of cl R not covered by the pieces of the first k levels
  has area <= (13/15)^k |R|;
* (F4) **no singular part:** the distributional Hessian of ubar is the bounded function equal to m(C) a.e. on V_C;
  in particular D^2 ubar in {m(C)} subset dGamma a.e. in R (the last inclusion is C1(a)).

**Uses in PROOF.md.**
* sec. 4.4 (iii), ledger rows P2g and P3 (gasket pieces): (F1), (F2), (F4).
* sec. 4.6 ("no Cantor part" inside acute gaps): (F2) gives D ubar Lipschitz, hence (F4).
* Ledger row N0, citation C1(f): (F3) with the explicit kappa = 2/15.
* L10 Lemma T input (A) (fill region compact convex, bounded by three simple arcs meeting only at the contacts):
  Proposition T below (T1).

Theorem F is applied **directly to our outer pieces** (sec. 7). So sec. 4.4 (ii) (uniqueness of the outer data) and
the transport of LPS's u_0 in 4.4 (iii) are no longer needed. Sec. 4.4 (i) (the contact triangle is LPS's, the chord
rule, Lean) is still used: it is the level-0 input (sec. 7).

**What LPS actually prove, and where the gaps are.** LPS sec. 7.1 builds u_k on the level-k partial triangulation
S_k by the "Claim" (Lemmas 7.4, 7.5) and then says, in one sentence: "Letting U denote the topological closure of S, we
can extend the limit ubar: S -> R of the u_k to a C^{1,1} function u: U -> R". No argument is given for a Lipschitz
bound on Du that is uniform across infinitely many pieces, and this is not automatic: a C^1 function that is piecewise
quadratic with bounded Hessians off a null set can still have a Cantor part in D(Du) on that null set (L9 NOTES 4.2).
Classification: **a gap in the proof, claim true** (proved below). Further defects met on the way, all repaired here:
* the topology of Thm 7.1 ("the three Apollonian curves given by the claim bound an Apollonian triangle", the gaps
  splitting into three) is asserted, not argued: sec. 4 proves it;
* Lemma 7.4 is printed with wrong constants (tr B in place of tr B - 2, and the matching scalars): corrected in A4;
* the selection "B is the successor, not B_k" uses Prop. 4.5 (1), stated without proof: replaced by sec. 3
  (connectedness plus one exact computation);
* sec. 7.2 (full measure) cites "Observations 6.5, 6.6, and 7.6" (Obs. 6.5 rests on Prop. 4.5 (4), Obs. 6.6 on
  Prop. 4.5 (1), both stated without proof), uses an angle bound > pi/4 for the contact triangle with no source, and
  gives no value of kappa: replaced by closed-form area identities (sec. 5), kappa = 2/15. LPS's remark
  "mu(V) = 4/21 A(T)" is proved (M2);
* in the Claim's setup LPS write "B_i - B_0 = v_i (x) v_i"; it should read B_i - B_0^- = v_i (x) v_i (the same kind of
  misprint as the A^- factor).
(LPS numbering here and below is that of arXiv 1208.4839v2: Prop. 4.5 is the list of circle bounds, 4.4 is a Remark;
Lemma 6.4 is the 4/7 lemma; Obs. 6.5, 6.6 are the angle observations; Thm 5.4 is existence of Apollonian curves.)

----------------------------------------------------------------------------------------------------------------------

## 1. Conventions and the inputs used

1.1 **Matrices.** M(a, b, c) = (1/2) [[c + a, b], [b, c - a]]; every symmetric 2x2 matrix is some M(a, b, c), and
det M(a, b, c) = (c^2 - a^2 - b^2)/4, ||M(a, b, c)|| = (|c| + |(a, b)|)/2 when c >= 0 (operator norm; eigenvalues
(c +- |(a, b)|)/2). For a proper circle C (centre o, radius r): m(C) = M(o, r + 2). A^- := A - (tr A - 2) I (LPS sec.
2.2 prints a spurious factor 2; with the factor 1, A^- is the reflection of A in the trace-2 plane, as LPS intend).
So m(C)^- = M(o, 2 - r) and m(C) - m(C)^- = r I.

1.2 **Square roots.** Identify R^2 = C. For w != 0, w^{1/2} denotes either complex square root; only the line
R w^{1/2} is used unless a sign is fixed explicitly. Two facts, checked by expanding:
* (Q1) for v in R^2, v v^T = M(v^2, |v|^2), where v^2 is the complex square (LPS Obs. 2.5). Hence for w != 0 and the
  unit vector n along w^{1/2}: |w| n n^T = M(w, |w|).
* (Q2) the angle between the lines R w^{1/2} and R w'^{1/2} is half the angle between w and w' (an angle in [0, pi]
  maps to [0, pi/2]); R (-w)^{1/2} is perpendicular to R w^{1/2}.

1.3 **Circles.** Three proper circles are *mutually externally tangent* if |o_s - o_t| = r_s + r_t for all pairs. Then
the centres form a nondegenerate triangle (sides r_s + r_t satisfy the strict triangle inequality), the closed discs
cover its edges, and the bounded complementary region of the three discs (the interstice) lies in the open triangle of
centres. The *successor* C_0 is the circle in the interstice tangent to all three (Descartes:
k_0 = k_1 + k_2 + k_3 + 2 sqrt(k_1 k_2 + k_2 k_3 + k_3 k_1), k = 1/r). So **o_0 lies strictly inside the triangle
o_1 o_2 o_3**, and k_0 > k_1 + k_2 + k_3. If C_1, C_2, C_3 have successor C_0, then for each u the triple (C_s, C_t,
C_0) is again mutually externally tangent; its two Soddy circles are C_u and its own successor C'_u.

1.4 **De Rham curves** (L12 Thm 1, Cor. 2, Thm 4(a), Lemma 3; LPS sec. 6). For a nondegenerate triangle (p1, c, p2)
("control triangle", apex c), D(p1, c, p2) is the curve obtained by the recursion: s = (p1 + c + p2)/3 (centroid),
c1 = (2 p1 + c)/3, c2 = (2 p2 + c)/3, children (p1, c1, s), (s, c2, p2). Facts used:
* (D1) D(p1, c, p2) is a simple C^1 arc from p1 to p2, tangent to p1c at p1 and to c p2 at p2, strictly convex (a line
  meets it in at most two points; it contains no segment), contained in the closed triangle (p1, c, p2), and meeting
  the boundary of that triangle only at p1 and p2. [Containment: the child triangles lie in the parent; they meet the
  chord p1p2 only at p1, p2 (s is at height 1/3) and the side p1c only in [p1, c1] with |c1 - p1| = |c - p1|/3, so by
  recursion the curve meets p1c only at p1; same for c p2. C^1, simplicity, strict convexity: de Rham 1947 secs. 1-4 (the curve is de Rham's 1:1:1 trisection curve, L12 Thm 1)
  and LPS Thm 5.5 (C^1, strictly convex); also re-proved in L12 Thm 4(a), Cor. 2 (unrefereed).]
* (D2) D(p1, c, p2) = D(p1, c1, s) u D(s, c2, p2), the two halves meeting only at s; the tangent at s is parallel to
  p1p2 (s is the "splitting point").
* (D3) the region conv D(p1, c, p2) between the arc and its chord has area (3/7) area(p1, c, p2). [The region is the
  union, up to the null set D, of the triangles (p1', p2', s') over all control triangles of the recursion; area
  (p1', p2', s') = (1/3) area(p1', c', p2'), and the two children have total area (2/9) of their parent, so the total is
  (1/3)(1 + 2/9 + (2/9)^2 + ...) = 3/7 of area(p1, c, p2). This is LPS Lemma 6.4's computation. D has zero area since
  it is a convex arc.]
* (D4) the image of D under a homothety-translation x -> sigma x + tau (sigma real, nonzero) is the de Rham curve of
  the image control triangle (the recursion is affine-equivariant).

1.5 **Two published lemmas whose proofs in LPS are complete computations** (re-verified numerically, sec. 8):
* (Med) LPS Lemma 4.3 (median lemma). Let C, C_1, C_2 be pairwise tangent with Soddy circles S, S', and for a circle
  K tangent to C let z_K := (o_K - o_C)^{1/2}. In the triangle formed by the lines through a point P parallel to
  z_{C_1}, z_{C_2} and a third line parallel to z_S, the line through P parallel to z_{S'} is the median from P. (LPS
  state it with S = their C_0, S' = their C_3; the statement is symmetric in S, S' because the inversion in the circle
  through the three tangency points of C, C_1, C_2 fixes each of them, fixes their tangency points, and swaps S and S'.)
* None other: LPS Lemma 7.5 is re-proved as A2 below; Lemma 7.4 is corrected and re-proved as A4.

1.6 **Classical facts used.** Jordan curve theorem and the theta-curve theorem in the form: if J is a Jordan curve with
interior D and A is an arc with endpoints a != b on J and A minus {a, b} inside D, then D minus A has exactly two
components, the interiors of A u J' and A u J'', where J', J'' are the two arcs of J from a to b (e.g. Mohar-Thomassen,
*Graphs on Surfaces*, Lemma 2.1.5). The Tietze-Nakajima theorem: a closed connected locally convex subset of R^n is
convex. Rademacher's theorem and its corollary that a Lipschitz map's distributional derivative is its a.e. derivative.

----------------------------------------------------------------------------------------------------------------------

## 2. Algebra

**A1 (the two-point set).** Let C_1, C_2, C_3 be mutually externally tangent proper circles and
Sol := {B symmetric : rank(m(C_s) - B) <= 1 for s = 1, 2, 3}. Then Sol has at most two elements. It contains m(K)^- for
every proper circle K externally tangent to all three. In particular Sol(C_s, C_t, C_0) = {m(C'_u)^-, m(C_u)^-}, two
distinct matrices.

*Proof.* Write B = M(z, 2 - rho) (any B has this form). m(C_s) - B = M(o_s - z, r_s + rho), and rank <= 1 iff
det = 0 iff (F_s) |o_s - z|^2 = (r_s + rho)^2. Subtracting, (F_1) - (F_2) and (F_1) - (F_3) are linear in (z, rho) with
coefficient rows (2(o_2 - o_1), 2(r_2 - r_1)) and (2(o_3 - o_1), 2(r_3 - r_1)) (after expanding), which are independent
because o_2 - o_1, o_3 - o_1 are. So the solutions lie on a line ell in R^3, and Sol corresponds to ell intersected
with the quadric (F_1). If ell lay in that quadric, then all of ell would solve (F_1)-(F_3). ell contains P_0 := (o_0,
r_0) (C_0 is externally tangent to all three). Write ell = P_0 + tau (dz, drho). Expanding (F_s) at P_0 + tau(dz, drho)
and using |o_s - o_0| = r_s + r_0, the identity in tau forces |dz|^2 = drho^2 and -dz.(o_s - o_0) = (r_s + r_0) drho
for s = 1, 2, 3. If drho = 0 then dz = 0, impossible; scaling drho = 1 gives |dz| = 1 and dz.(o_s - o_0)/|o_s - o_0| =
-1, i.e. -dz is the unit vector from o_0 to o_s, for all three s. That is impossible, since o_0 is strictly inside the
triangle of centres (1.3) and the three directions are distinct. So the quadratic polynomial (F_1) restricted to ell is
not identically zero and has at most two roots. Any K externally tangent to all three gives a root (z, rho) = (o_K,
r_K). For the triple (C_s, C_t, C_0) both Soddy circles C_u and C'_u are proper and externally tangent to all three. []

**A2 (LPS Lemma 7.5, re-proved).** Let p_1, p_2, p_3 be non-collinear, q_i := p_k - p_j for (i, j, k) cyclic (the
edge opposite p_i), and m_i := q_i^perp (q_i^perp)^T. Let phi_1, phi_2, phi_3 be quadratics with Hessians A_i such that
phi_i, phi_j agree to first order (value and gradient) at p_k. Then there are a unique matrix B and unique reals
alpha_i with A_i = B + alpha_i m_i (i = 1, 2, 3).

*Proof.* Uniqueness: if B + alpha_i m_i = B' + alpha'_i m_i for all i, then B - B' = (alpha'_i - alpha_i) m_i for
i = 1, 2; m_1, m_2 are linearly independent (q_1, q_2 are not parallel), so B = B'. Existence: put D_i := A_i - A_3.
phi_1 - phi_3 vanishes to first order at p_2, so phi_1 - phi_3 = (1/2)(x - p_2)^T D_1 (x - p_2); likewise
phi_2 - phi_3 = (1/2)(x - p_1)^T D_2 (x - p_1). First-order agreement of phi_1, phi_2 at p_3 gives, with
a := p_3 - p_2 = q_1 and c := p_3 - p_1 = -q_2:
  (gradient) D_1 a = D_2 c =: w,      (value) a^T D_1 a = c^T D_2 c, i.e. a.w = c.w.
So w is perpendicular to a - c = p_1 - p_2 = -q_3, i.e. w is parallel to q_3^perp. Expand D_1 in the basis m_1, m_3,
sym_13 := q_1^perp (q_3^perp)^T + q_3^perp (q_1^perp)^T (a basis, as q_1^perp, q_3^perp are independent):
D_1 = alpha m_1 + beta m_3 + gamma sym_13. Since q_1^perp.a = 0, D_1 a = beta (q_3^perp.a) q_3^perp + gamma
(q_3^perp.a) q_1^perp, with q_3^perp.a != 0. D_1 a parallel to q_3^perp forces gamma = 0. So D_1 = alpha_1 m_1 -
alpha_3 m_3, and in the same way D_2 = alpha_2 m_2 - alpha'_3 m_3 (using c = -q_2). Comparing D_1 a = D_2 c and
q_3^perp.a = q_3^perp.c (as a - c = -q_3) gives alpha_3 = alpha'_3. Put B := A_3 - alpha_3 m_3. []

**A3 (normal form).** In A2, let n_i be a unit normal of the edge line ell_i through p_j, p_k, d_i(x) := n_i.(x - p_j),
and a_i := alpha_i |q_i|^2 (so alpha_i m_i = a_i n_i n_i^T). Then phi_i - (1/2) a_i d_i^2 is the same quadratic Q for
i = 1, 2, 3, and Hess Q = B.

*Proof.* psi_i := phi_i - (1/2) a_i d_i^2 has Hessian B for each i. At p_k: phi_i and phi_j agree to first order, and
(1/2) a_i d_i^2, (1/2) a_j d_j^2 both vanish to first order there (p_k lies on ell_i and on ell_j). So psi_i - psi_j has
zero Hessian and vanishes to first order at p_k, hence is 0. []

**A4 (LPS Lemma 7.4, corrected).** Let T = (x_1, x_2, x_3) be a nondegenerate triangle with outward unit normals n_s
(n_s normal to the edge e_s opposite x_s, pointing away from x_s), d_s(x) := n_s.(x - x_t), and for numbers
r_0, r_1, r_2, r_3 > 0 put k_i = 1/r_i, a_s := r_s + r_0, and phi_s := Q + (1/2) a_s d_s^2 with Q any quadratic. Let
lambda > 0 and X_0 be determined by: X_0 is the point inside T with distances h_s := lambda k_0 / sqrt(k_0 + k_s) to the
edge lines (i.e. d_s(X_0) = -h_s). Put
    t_s := lambda sqrt(k_0 + k_s),    y_s := X_0 + t_s n_s,    phi_0 := Q + (r_0/2) |x - X_0|^2 - lambda^2/2.
Then phi_0 and phi_s agree to first order at y_s (s = 1, 2, 3); Hess phi_0 = Hess Q + r_0 I; and d_s(y_s) = t_s - h_s > 0.

*Proof.* X_0 exists and lambda is unique: a point with positive distances (h_s) to the three edge lines on the inner
side exists iff sum_s |e_s| h_s = 2 area(T) (then X_0 = sum_s (|e_s| h_s / (2 area T)) x_s), which fixes lambda. On the
ray X_0 + tau n_s: d_s = tau - h_s, D(phi_s - Q) = a_s d_s n_s and D(phi_0 - Q) = r_0 tau n_s. Gradients agree at
tau = t_s iff r_0 t_s = a_s (t_s - h_s) iff t_s r_s = (r_s + r_0) h_s iff t_s/h_s = (k_0 + k_s)/k_0, which holds.
Values: then t_s - h_s = t_s r_0 / (r_s + r_0), so (1/2) a_s (t_s - h_s)^2 = (1/2) t_s^2 r_0^2/(r_s + r_0), and
(r_0/2) t_s^2 + K equals this iff K = -(1/2) t_s^2 r_0 r_s/(r_0 + r_s) = -(1/2) lambda^2 (k_0 + k_s)/(k_0 + k_s) =
-lambda^2/2, independent of s. Finally t_s - h_s = lambda k_s/sqrt(k_0 + k_s) > 0. []

(LPS's printed version has (1/2) tr(B) |x - X_0|^2 where r_0 = tr(B) - 2 is meant, and the trilinear coordinates
((tr A_i - tr B)/tr A_i)^{-1/2}, which in our normalisation are proportional to h_s only after the corrections.)

**A5 (angles).** Let C_1, C_2, C_3 be mutually externally tangent with successor C_0, theta_u := angle o_s o_0 o_t in
(0, pi) (so theta_1 + theta_2 + theta_3 = 2 pi), and let T be a triangle whose edge e_s is perpendicular to
v_s := (o_s - o_0)^{1/2}. Then the angle of T at x_u is theta_u/2, and

    sin^2(theta_u/2) = k_0^2 / ((k_0 + k_s)(k_0 + k_t)),   so   45 deg < theta_u/2 < 90 deg.

*Proof.* The three edge directions are pairwise non-parallel (by Q2, two of them are parallel iff the corresponding
o_s - o_0 have equal argument, impossible as o_0 is strictly inside the triangle of centres), so T exists. By Q2 the
angle between the lines of e_s and e_t is theta_u/2, so the angle A_u of T at x_u is theta_u/2 or pi - theta_u/2. The
theta_u/2 lie in (0, pi/2) and sum to pi; flipping one or three of them gives a sum 2 pi - 2 theta_u/2 != pi or
3 pi - pi != pi, and flipping two gives pi + 2 theta_w/2 != pi. So A_u = theta_u/2. Law of cosines in the triangle
o_s o_0 o_t with sides r_s + r_0, r_t + r_0, r_s + r_t: 2 (r_s + r_0)(r_t + r_0)(1 - cos theta_u) = (r_s + r_t)^2 -
(r_s - r_t)^2 = 4 r_s r_t, i.e. sin^2(theta_u/2) = r_s r_t/((r_s + r_0)(r_t + r_0)), which is the formula. For the bound:
k_0 >= k_s + k_t + 2 sqrt(k_s k_t) (Descartes, dropping k_u >= 0 terms), so k_0^2 > k_0 (k_s + k_t) + k_s k_t, i.e.
sin^2 > 1/2. [] (This proves uniform acuteness of the contact triangles with the bound 45 deg, which LPS sec. 7.2 uses ("> pi/4")
without a source; LPS Obs. 6.5's bound arctan(3/4) concerns vertex triangles of Apollonian triangles.)

----------------------------------------------------------------------------------------------------------------------

## 3. The standard configuration and the connectedness argument

3.1 **Definition (K(omega)).** Let omega = (C_1, C_2, C_3) be mutually externally tangent proper circles, C_0 their
successor, B := m(C_0)^-, v_s := (o_s - o_0)^{1/2}. The *standard configuration* K(omega) consists of:
* a contact triangle T = (x_1, x_2, x_3) whose edge e_s (opposite x_s) is perpendicular to v_s (A5: exists, unique up
  to translation and real scaling; we normalise: incentre 0, inradius 1; the remaining sign is a point reflection);
  n_s, d_s as in A4;
* quadratics phi_s := (1/2) x^T B x + (1/2) a_s d_s^2 with a_s = r_s + r_0. By Q1, a_s n_s n_s^T =
  M(o_s - o_0, |o_s - o_0|) = M(o_s - o_0, r_s + r_0), so Hess phi_s = M(o_0, 2 - r_0) + M(o_s - o_0, r_s + r_0) =
  m(C_s). They agree pairwise to first order at the contacts (the extra terms vanish to first order on the edges);
* apexes c_s := intersection of the line through x_u along (o_t - o_s)^{1/2} and the line through x_t along
  (o_u - o_s)^{1/2} (LPS's tangent rule, Thm 5.5); arcs gamma_s := D(x_t, c_s, x_u);
* the LPS step of A4 with Q = (1/2) x^T B x: X_0, y_s, phi_0, with Hess phi_0 = B + r_0 I = m(C_0).
The *gap* g(omega) is the open region bounded by gamma_1 u gamma_2 u gamma_3 (a Jordan curve by Proposition T).

A *transported* standard configuration is the image of K(omega) under x -> sigma x + tau (sigma != 0 real), with the
quadratics phi(x) replaced by sigma^2 phi((x - tau)/sigma) + A(x), A one common affine function. Hessians are unchanged,
first-order contacts and de Rham arcs are carried along (D4). Reflecting the circle plane (o -> conj o) corresponds to
reflecting the domain (M(a, -b, c) = D M(a, b, c) D, D = diag(1, -1)) and conjugates all square roots, so every
statement below is invariant under it, under similarities of the circle plane, and under relabelling.

3.2 **The two discrete facts.** For omega as above:
* (ii) for each s: d_s(c_s) > 0, d_t(c_s) < 0, d_u(c_s) < 0;
* (E) for each u: the points x_u, y_s, y_t are not collinear, and the matrix B'_u given by A2 for the quadratics
  (phi_0, phi_s, phi_t) at the points (x_u, y_t, y_s) (phi_0 opposite x_u, phi_s opposite y_t, phi_t opposite y_s;
  they agree pairwise to first order there by 3.1 and A4) equals m(C'_u)^-, where C'_u is the successor of
  (C_s, C_t, C_0).

**Lemma K1 (non-degeneracy).** For every omega: (a) the apexes c_s are well defined; (b) none of d_s(c_s), d_t(c_s),
d_u(c_s) vanishes; (c) x_u != c_s.
*Proof.* (a) The two lines defining c_s have directions (o_t - o_s)^{1/2}, (o_u - o_s)^{1/2}, parallel only if
o_t - o_s, o_u - o_s have the same argument; they do not. (c) If c_s = x_u, the line through x_t along
(o_u - o_s)^{1/2} passes through x_u, so equals ell_s, whose direction is (o_0 - o_s)^{1/2} (Q2: perpendicular to
v_s); then o_u - o_s and o_0 - o_s have equal argument, impossible (o_0 inside the triangle of centres). Likewise
c_s != x_t. (b) d_s(c_s) = 0 means c_s on ell_s; as c_s != x_u, the tangent line at x_u would be ell_s, so
o_t - o_s and o_0 - o_s would have equal argument: impossible. d_t(c_s) = 0 means c_s on ell_t (the line through
x_u, x_s, direction (o_0 - o_t)^{1/2}); as c_s != x_u, the line through x_u along (o_t - o_s)^{1/2} would be ell_t, so
o_t - o_s and o_0 - o_t would have equal argument, i.e. o_0 would lie on the ray from o_t pointing away from o_s,
which lies outside the triangle of centres: impossible. d_u(c_s) is the same at x_t. []

**Lemma K2. (ii) and (E) hold for every omega.**
*Proof.* Parametrise ordered triples up to similarity and reflection by Omega := {(r_1, r_2, r_3) : r_i > 0}, with o_1 = 0,
o_2 = (r_1 + r_2, 0), o_3 in the upper half plane. Omega is connected (convex). All objects of 3.1 are continuous on
Omega: o_0, r_0 (Descartes); the lines of v_s; T (it solves a nonsingular 2x2 system per vertex once the outward
normals are fixed; the unit normal field can be chosen continuously because Omega is simply connected, and the other
choice is a point reflection, under which (ii) and (E) are invariant); c_s (K1a); lambda, X_0, h_s, t_s, y_s (explicit,
positive denominators); C'_u (Descartes); and, on the open set where (x_u, y_s, y_t) is non-collinear, B'_u (the
formulas in the proof of A2 have the nonzero denominator q_3^perp.a).
* (ii): by K1(b) the three continuous functions never vanish, so their signs are constant on Omega.
* (E): let G be the set of omega where (E) holds at a given u. G is **open**: non-collinearity is open; on that set
  B'_u is continuous with values in Sol(C_s, C_t, C_0) = {m(C'_u)^-, m(C_u)^-} (A1: A2's B'_u satisfies
  rank(A - B'_u) <= 1), two distinct continuous values, so B'_u = m(C'_u)^- is open there. G is **closed** in Omega:
  let omega_n -> omega*, omega_n in G. At omega_n, A2 gives m(C_s) - m(C'_u)^- = alpha (y_s - x_u)^perp
  ((y_s - x_u)^perp)^T; the left side is M(o_s - o', r_s + r') != 0 (o', r' for C'_u), of rank one with image along
  (o_s - o')^{1/2} (Q1). So y_s - x_u is perpendicular to (o_s - o')^{1/2}; likewise y_t - x_u perpendicular to
  (o_t - o')^{1/2} and y_s - y_t perpendicular to (o_0 - o')^{1/2}. These perpendicularities are closed conditions and
  pass to omega*. At omega* the three vectors y_s - x_u, y_t - x_u, y_s - y_t (summing to zero up to sign) lie on three
  pairwise non-parallel lines (o' strictly inside the triangle o_s o_t o_0, 1.3), so either all vanish or the three
  points are non-collinear; y_s != x_u because d_s(y_s) > 0 = d_s(x_u) (A4). So (x_u, y_s, y_t) is non-collinear at
  omega*, B'_u is continuous near omega*, and B'_u(omega*) = lim m(C'_u)^-(omega_n) = m(C'_u)^-(omega*).
* G is nonempty: at omega_0 = (1, 1/4, 1) (the Ford triple of our P-side gap (-1, -1/2, 0)) (E) and (ii) hold, by an
  exact computation in Q(sqrt 13) (`anchor_exact.py`, log `anchor_exact.log`: all three corners; B'_u = m(C'_u)^-
  exactly, with C'_u of curvatures 33, 24, 33; the determinants are 11 sqrt13/27 + 187/108, 8 sqrt13/27 + 34/27,
  11 sqrt13/27 + 187/108; the (ii) signs are explicit elements of Q(sqrt13)).
So G = Omega. Reflected triples follow by the reflection invariance of 3.1. []

**Lemma K3 ([Y]: the new contacts are the splitting points).** For every omega and s: y_s = (x_t + c_s + x_u)/3, the
splitting point of gamma_s.
*Proof.* By (E) at corner u (proof of K2), y_s - x_u is perpendicular to (o_s - o'_u)^{1/2}, i.e. (Q2) parallel to
(o'_u - o_s)^{1/2}. Consider the triangle (x_u, c_s, x_t). Its sides from x_u are along (o_t - o_s)^{1/2} (the tangent
line, 3.1) and (o_0 - o_s)^{1/2} (the edge ell_s, Q2); its third side c_s x_t is along (o_u - o_s)^{1/2}. Apply (Med)
with C = C_s, C_1 = C_t, C_2 = C_0, whose Soddy circles are C_u and C'_u: the line through x_u along
(o'_u - o_s)^{1/2} is the median from x_u. So y_s is on the median from x_u. By (E) at corner t, with C_1 = C_u, y_s is
on the median from x_t. Two medians of a nondegenerate triangle meet only at the centroid. []

**Proposition K (every gap is standard).** Start from a transported K(omega) (level 0). Define recursively: each gap of
level k, a transported K(omega'), receives the new piece V_0 (below) and the three new gaps at its corners, which are the
gaps of level k + 1. Then every gap of every level is a transported K(omega''), omega'' its circle triple, and the new
piece of a gap with triple (C_1, C_2, C_3) is the closed region V_0 bounded by
    sigma_u := D(y_t, X_0, y_s),   u = 1, 2, 3   (all three apexes equal X_0),
carrying the quadratic phi_0 with Hessian m(C_0).

*Proof* (induction; work in K(omega) by transport). The gap at corner x_u has pieces (0, s, t) with circles (C_0, C_s,
C_t), contacts x_u (of s, t), y_s (of 0, s), y_t (of 0, t), and boundary arcs: the part of gamma_s from y_s to x_u,
the part of gamma_t from x_u to y_t, and sigma_u.
1. *Contact triangle.* By (E) its edges are perpendicular to (o_0 - o')^{1/2}, (o_s - o')^{1/2}, (o_t - o')^{1/2}
   (o' = centre of C'_u, the successor of the new triple), i.e. it has the edge directions of the standard contact
   triangle of (C_0, C_s, C_t); a triangle with three given pairwise non-parallel edge directions is unique up to
   translation and real scaling. So it is the transported standard triangle.
2. *Quadratics.* phi_0, phi_s, phi_t agree pairwise to first order at the new contacts, and (E) gives B'_u = m(C'_u)^-.
   By A3 they are Q' + (1/2) a'_i d'_i^2 with Hess Q' = m(C'_u)^- and a'_i n'_i n'_i^T = Hess phi_i - m(C'_u)^-, which by
   Q1 equals (r_i + r') n'_i n'_i^T: the standard quadratics, transported, plus the common affine part of Q'.
3. *Arcs.* By K3 and (D2), gamma_s splits at y_s into D(x_t, (2x_t + c_s)/3, y_s) and D(y_s, (2x_u + c_s)/3, x_u). The
   apex (2x_u + c_s)/3 lies on the line x_u c_s (the tangent-rule line of piece s at its contact with t) and on the line
   through y_s parallel to x_t x_u (since (2x_u + c_s)/3 - (x_t + c_s + x_u)/3 = (x_u - x_t)/3), whose direction is
   (o_0 - o_s)^{1/2} (Q2), the tangent-rule direction of piece s at its contact with C_0. So it is the standard apex.
   Same for gamma_t. For piece 0: the tangent-rule lines at y_s and y_t are along (o_s - o_0)^{1/2} and
   (o_t - o_0)^{1/2}, i.e. along n_s and n_t; by A4 both pass through X_0 (y_s = X_0 + t_s n_s). So the standard
   apex is X_0 and the arc is sigma_u.
So the new gap is the transported K(C_0, C_s, C_t) (with the labels permuted), and 1-3 also identify V_0. []

----------------------------------------------------------------------------------------------------------------------

## 4. Topology: the tiling at each level

**Proposition T.** For every transported K(omega):
* (T1) cl g = K_g := T u conv(gamma_1) u conv(gamma_2) u conv(gamma_3). K_g is convex, its boundary is the Jordan curve
  gamma_1 u gamma_2 u gamma_3, the arcs meet only at the contacts (consecutive arcs at one contact each), and the
  interior angle at each contact is pi/2.
* (T2) cl g = V_0 u cl g'_1 u cl g'_2 u cl g'_3, where g'_u is the gap at corner x_u; int V_0, g'_1, g'_2, g'_3 are
  pairwise disjoint; V_0 meets dg exactly in {y_1, y_2, y_3}; V_0 meets cl g'_u exactly in sigma_u; cl g'_u and
  cl g'_v meet exactly in {y_w} ({u, v, w} = {1, 2, 3}); and the boundaries have zero area.

*Proof of T1.* Let Delta_s := conv(x_t, c_s, x_u). By (ii), c_s satisfies d_s > 0, d_t < 0, d_u < 0, and x_t, x_u
satisfy d_s = 0, d_t <= 0, d_u <= 0; so (half-planes are convex) Delta_s is in {d_s >= 0, d_t <= 0, d_u <= 0}, and
Delta_s meets ell_t only at x_u and ell_u only at x_t. By (D1), gamma_s and conv(gamma_s) lie in Delta_s, and
gamma_s meets ell_s only at x_t, x_u. Hence: T = {d_1, d_2, d_3 <= 0} and conv(gamma_s) meet exactly in the edge e_s;
conv(gamma_s) and conv(gamma_t) meet exactly in {x_u} (they are separated by ell_t, and Delta_s meets ell_t only at
x_u); gamma_s and gamma_t meet only at x_u; gamma_1, gamma_2, gamma_3 form a Jordan curve. K_g is compact and connected.
Local convexity: at an interior point of T or of a cap conv(gamma_s), clear; at a relative-interior point of e_s, K_g
is locally T u conv(gamma_s), a disc (gamma_s is at positive distance from the open edge by D1); at a relative-interior
point p of gamma_s, d_s(p) > 0, and T and the other caps lie in {d_s <= 0}, so K_g is locally conv(gamma_s). At x_u:
the tangents of gamma_s and gamma_t at x_u are the lines x_u c_s, x_u c_t, which are perpendicular (their directions
(o_t - o_s)^{1/2} and (o_s - o_t)^{1/2} are perpendicular by Q2). Perpendicularity alone allows the corner angle through
T to be 3 pi/2 (referee 4, B1); we show it is pi/2. Let beta be the angle of Delta_s at x_u (between the rays x_u -> x_t
and x_u -> c_s) and gamma the angle of Delta_t at x_u (between x_u -> x_s and x_u -> c_t). By (ii), c_s lies in the
wedge {d_s > 0, d_t < 0} at x_u and c_t in {d_t > 0, d_s < 0}, so the angle swept from the ray x_u -> c_t through T to
the ray x_u -> c_s is gamma + A_u + beta, with beta, gamma in (0, pi). By Q2, beta is phi/2 or pi - phi/2 with
phi = angle o_t o_s o_0 (the lines are ell_s along (o_0 - o_s)^{1/2} and the tangent along (o_t - o_s)^{1/2}); likewise
gamma is psi/2 or pi - psi/2 with psi = angle o_s o_t o_0; and A_u = theta_u/2 (A5), with phi + psi + theta_u = pi (the
angles of the triangle o_s o_t o_0, which contains no other circle centre in its interior... it is a nondegenerate
triangle since o_0 is off the line o_s o_t, 1.3). The sum is pi/2 (no flip), or 3 pi/2 - phi or 3 pi/2 - psi (one flip),
or 3 pi/2 + theta_u (two flips). Perpendicularity forces the sum to be pi/2 or 3 pi/2: one flip would need phi or psi in
{0, pi}, impossible; two flips give a sum > 3 pi/2. So the sum is pi/2, beta = phi/2, gamma = psi/2, and the rays
x_u -> x_s and x_u -> x_t lie strictly inside the right angle between the rays x_u -> c_t and x_u -> c_s (the corner of
K_g at x_u has interior angle pi/2). (Referee 4 checked this at 50 digits on 60 triples.)
Take coordinates at x_u with x_u -> c_s along +e1 and x_u -> c_t along +e2. Near x_u, gamma_s is a graph y = f(x),
x in [0, eps), f convex with f(0) = f'(0) = 0 (D1: C^1, convex, tangent to e1, bending toward the chord direction,
which points into the open first quadrant), and gamma_t is a graph x = g(y) with the same properties. Near x_u,
K_g = {y >= f(x), x >= g(y)}: T is the sector between the two chords, the caps fill the regions between each chord and
its arc. This is an intersection of two convex sets. By Tietze-Nakajima, K_g is convex. Its boundary is the union of
the arcs, its interior is the bounded component of the complement of the Jordan curve, i.e. g, and cl g = K_g. []

*Proof of T2.* (a) By A4, X_0 = sum_s mu_s y_s with mu_s proportional to |e_s|/t_s > 0 (from sum_s |e_s| n_s = 0), so
X_0 is inside the triangle Y := (y_1, y_2, y_3), and Y is the union of the three triangles Y_u := (y_t, X_0, y_s) with
disjoint interiors. By (D1), sigma_u lies in Y_u, is tangent to X_0 y_s at y_s and to X_0 y_t at y_t, and meets the
boundary of Y_u only at y_s, y_t. Hence sigma_u and sigma_v meet only at their common endpoint, and the closed curve
J_0 := sigma_1 u sigma_2 u sigma_3 is a Jordan curve in Y. (b) y_s is on gamma_s (K3) and is not a contact (D2), so
y_s is in dK_g. K_g is convex (T1), so Y is in K_g; a point of Y other than a vertex that lay on dK_g would force a
segment of dK_g (a supporting line through a relative-interior point of a segment of K_g contains the segment), but
dK_g contains no segment (strictly convex arcs, D1, meeting at right-angle corners). So Y minus {y_1, y_2, y_3} lies in
g, and J_0 meets dg exactly in {y_1, y_2, y_3}. (c) Each sigma_u is an arc with endpoints y_s, y_t on dg and interior in
g. Cut g successively by sigma_1, sigma_2, sigma_3 (theta-curve theorem, 1.6): sigma_u separates off the Jordan
domain bounded by sigma_u and the arc of dg from y_s through x_u to y_t, which is the boundary of the new gap g'_u
(Proposition K); the arcs sigma_v, sigma_w lie in the other component, since they meet sigma_u only at endpoints and
start at y_v, y_w which are on the other arc of dg. After three cuts, the remaining component is bounded by J_0: its
closure is V_0. (d) The intersections listed follow from the construction (two components of a cut meet only along
the cutting arc; the new gaps at u and v share only y_w, the common endpoint of their boundary arcs on dg, since
sigma_u and sigma_v meet only at y_w). Boundaries are finite unions of de Rham arcs, of zero area (D3). []

**Corollary T3 (finite levels).** For every k, cl R is the union of the pieces V of levels 1..k and the closed gaps of
level k; interiors are pairwise disjoint; two distinct pieces meet at most in one contact point, where their quadratics
agree to first order (A4 or the level-0 matching); a piece and a closed gap meet only in points of the gap's boundary
arcs; two distinct closed gaps meet at most in a common contact. Every point in the relative interior of a boundary arc
of a gap g, belonging to piece s, has a neighbourhood contained in g u gamma_s u int(piece s).
*Proof.* Induction on k with T2. The last sentence is the local picture at a non-contact point of a Jordan arc
separating g from the piece (T1, T2). It implies the meeting statements: a piece other than s, or another gap, cannot
come near such a point. []

----------------------------------------------------------------------------------------------------------------------

## 5. Areas and the explicit kappa (C1(f))

**Proposition M.** For every gap with triple (C_1, C_2, C_3) and successor C_0 (curvatures k_i):
* (M1) area(Delta_s) = (k_s/k_0) area(T);
* (M2) area(Y) = (1/3) area(T), hence area(V_0) = (4/7) area(Y) = (4/21) area(T) (LPS's unproved remark);
* (M3) area(cl g) = area(T) (1 + (3/7)(k_1 + k_2 + k_3)/k_0) < (10/7) area(T);
* (M4) kappa(omega) := area(V_0)/area(cl g) = 4 k_0 / (3 (7 k_0 + 3 (k_1 + k_2 + k_3))) > 2/15.
Consequently, if U_k is the total area of the closed gaps of level k, U_{k+1} <= (13/15) U_k, U_k <= (13/15)^k |R|, and
the residual N := intersection over k of the union of level-k closed gaps has area 0. The union S of all pieces is dense
in cl R.

*Proof.* Write A_u := theta_u/2 for the angles of T (A5), sin A_u = k_0 / sqrt((k_0 + k_s)(k_0 + k_t)), and R_T for the
circumradius of T, so |e_s| = 2 R_T sin A_s and area(T) = 2 R_T^2 prod sin A. Let P := sqrt(prod_i (k_0 + k_i)).
* (M2) The angle between n_s and n_t is pi - A_u, and X_0 is inside Y, so area(Y) = (1/2) sum_u t_s t_t sin A_u =
  (1/2) sum_u lambda^2 sqrt((k_0 + k_s)(k_0 + k_t)) k_0 / sqrt((k_0 + k_s)(k_0 + k_t)) = (3/2) lambda^2 k_0. From
  2 area(T) = sum_s |e_s| h_s = 2 R_T lambda k_0 sum_s sin A_s / sqrt(k_0 + k_s) = 2 R_T lambda k_0 (3 k_0/P) and
  area(T) = 2 R_T^2 k_0^3/P^2 we get R_T = 3 lambda P/(2 k_0) and area(T) = (9/2) lambda^2 k_0. Ratio 1/3. V_0 is Y
  minus the three open caps between sigma_u and the chords y_t y_s (T2(a)), each of area (3/7) area(Y_u) (D3), and the
  Y_u tile Y; so area(V_0) = (4/7) area(Y).
* (M1) Delta_s has base e_s and base angles beta (at x_u) and beta' (at x_t). The lines at x_u are ell_s (direction
  (o_0 - o_s)^{1/2}) and the tangent (direction (o_t - o_s)^{1/2}), so by Q2 beta is phi/2 or pi - phi/2 with
  phi = angle o_t o_s o_0; by the corner argument in the proof of T1, beta = phi/2. Likewise beta' = phi'/2, phi' = angle o_u o_s o_0, and phi + phi' = angle o_t o_s o_u.
  The same law-of-cosines computation as in A5, centred at o_s, gives sin(phi/2) = k_s / sqrt((k_s + k_t)(k_s + k_0)),
  sin(phi'/2) = k_s / sqrt((k_s + k_u)(k_s + k_0)), sin((phi + phi')/2) = k_s / sqrt((k_s + k_t)(k_s + k_u)). Then
  area(Delta_s) = |e_s|^2 sin beta sin beta' / (2 sin(beta + beta')) = 2 R_T^2 sin^2 A_s * k_s/(k_s + k_0), and
  area(Delta_s)/area(T) = [sin A_s/(sin A_t sin A_u)] k_s/(k_s + k_0) = [(k_0 + k_s)/k_0] k_s/(k_s + k_0) = k_s/k_0.
* (M3) T1 and D3: area(cl g) = area(T) + (3/7) sum_s area(Delta_s). And k_0 > k_1 + k_2 + k_3 (1.3).
* (M4) Divide (M2) by (M3).
Recursion: by T2, area(cl g) = area(V_0) + sum_u area(cl g'_u), so the level-(k+1) gaps inside g have total area
(1 - kappa) area(cl g) <= (13/15) area(cl g). A ball in cl R disjoint from S would lie in N, which has area 0. []

Checks: (M1) at our anchor gives k_s/k_0 = 1/12, 1/3, 1/12 (sum 1/2, which is L10 Theorem 5's area(Z) = (3/2) area(T));
`omega_scan.py` confirms M1, M2, M4 and the angle formula on 1681 triples with radius ratios up to 10^{+-5}
(errors <= 3e-8, kappa in [0.1336, 0.1589], approaching 2/15 as one radius -> 0); `anchor_exact.py` proves M1, M2 exactly
at the anchor. LPS's figure 4/21 is area(V_0)/area(T); kappa refers to the gap, which is larger than T.

----------------------------------------------------------------------------------------------------------------------

## 6. The C^{1,1} extension (the step LPS give in one sentence)

**Lemma H (half-plane containment).** For every gap g with contacts x_s, normals n_s, d_s as in A4, and every s:
gamma_s lies in {d_s >= 0} n {d_t <= 0} n {d_u <= 0}, and cl g lies in T u Delta_1 u Delta_2 u Delta_3, where at most
one d_i is positive at any point.
*Proof.* T1's proof (gamma_s and conv(gamma_s) lie in Delta_s, which lies in those half-planes, by (ii) and D1). On
Delta_s only d_s can be positive; on T none. []

**Lemma B (uniform Hessian bound).** Let rho := max_s (|o_s| + r_s) over the three root circles. For every circle C of
the downward packing A^-(C_1, C_2, C_3) (roots included), ||m(C)|| <= 1 + rho/2 and ||m(C)^-|| <= 1 + rho/2.
*Proof.* Every such C other than the roots lies in the closed interstice of the roots (the successor lies in the
interstice of its parents, and the three new interstices lie in the old one), which lies in the convex hull of the root
discs, which lies in the closed disc of radius rho about 0. So |o_C| + r_C <= rho. Then ||m(C)|| = (r + 2 + |o|)/2 <=
1 + rho/2 and ||m(C)^-|| = (|2 - r| + |o|)/2 <= (2 + r + |o|)/2 <= 1 + rho/2 (1.1). []

**The fillers.** For a gap g (transported K(omega)) with bordering quadratics phi_s = Q_g + (1/2) a_s d_s^2 (A3, Prop.
K), define on R^2
    f_g := Q_g + (1/2) sum_s a_s (d_s^+)^2,      d^+ := max(d, 0).
f_g is C^1 with D f_g = D Q_g + sum_s a_s d_s^+ n_s, and D f_g is Lipschitz on R^2.

**Lemma F (filler properties).** (a) f_g = phi_s and D f_g = D phi_s on gamma_s. (b) For every segment I contained in
cl g with unit direction e, the map tau -> D f_g(z(tau)) along I is Lipschitz with derivative of norm <= L := 1 + rho/2
almost everywhere.
*Proof.* (a) On gamma_s, d_s >= 0 and d_t, d_u <= 0 (Lemma H), so the formula reduces to phi_s and its gradient. (b)
d/dtau D f_g(z(tau)) = B_g e + sum_i a_i 1{d_i(z(tau)) > 0} (n_i.e) n_i except at the at most three tau where z(tau)
crosses a line {d_i = 0} transversally (if I lies in such a line, that d_i^+ vanishes identically along I and its term
drops out). On cl g at most one d_i is positive (Lemma H), so the derivative is B_g e or (B_g + a_i n_i n_i^T) e =
Hess(phi_i) e. Here B_g = m(C'_g)^- with C'_g the successor of the gap's triple (Prop. K, step 2, and at level 0 by
sec. 7), and Hess phi_i = m(C_i); by Lemma B both have norm <= L. []

**Theorem E (C^{1,1} on cl R).** Define u on S* := (union of all pieces of all levels >= 1) u dR by u := phi_V on the
piece V and u := phi_s on gamma_s, and Du := D phi_V, D phi_s correspondingly. Then:
(E1) u and Du are well defined (pieces meeting at a point agree there to first order);
(E2) for all x, y in S*: |Du(x) - Du(y)| <= L |x - y| and |u(y) - u(x) - Du(x).(y - x)| <= (L/2) |y - x|^2.
Consequently Theorem F holds with ubar := the unique continuous extension of u to cl R.

*Proof.* (E1) By Corollary T3 and the first-order contacts at contact points (A4; level 0 by hypothesis).
**Step 1 (the level-k extension U_k).** Fix k. By T3, cl R is the finite union of the closed pieces V of levels 1..k
and the closed gaps of level k. Define U_k := phi_V on V and U_k := f_g on cl g, with gradient field G_k := D phi_V,
D f_g. On overlaps these agree to first order: piece-piece at contacts (E1); piece-gap on boundary arcs of g, where f_g
equals the bordering quadratic to first order (Lemma F(a)) and a piece other than the bordering one meets the arc only
at contacts (T3), where all quadratics present agree to first order; gap-gap at common contacts, likewise. By the
pasting lemma (finitely many closed sets), U_k and G_k are continuous on cl R.
**Step 2 (Lipschitz along segments).** Let x, y in cl R; the segment I = [x, y] lies in cl R (convex, T1). Each closed
set W of Step 1 has boundary in a finite union of de Rham arcs, and a line meets a de Rham arc in at most two points
(D1, strict convexity). So I meets the boundaries in finitely many points; the open subintervals between them lie each in one interior or outside each W, so I is a finite union of
closed subintervals I_1, ..., I_m (consecutive, sharing endpoints) with I_j contained in one W_j. On I_j, G_k = D F_j
with F_j = phi_V (Hessian norm <= L, Lemma B) or f_g (Lemma F(b)); in both cases |G_k(end of I_j) - G_k(start of I_j)|
<= L |I_j|. Summing, with continuity of G_k at the junctions: |G_k(x) - G_k(y)| <= L |x - y|. Likewise U_k is C^1 along
I with derivative G_k.e (piecewise, continuous at junctions), so U_k(y) - U_k(x) = int_0^1 G_k(x + tau (y - x)).(y - x)
dtau and |U_k(y) - U_k(x) - G_k(x).(y - x)| <= (L/2)|y - x|^2.
**Step 3 (pass to S*).** Let x, y in S*. Points of dR: by Lemma F(a) and T3, U_k = phi_s and G_k = D phi_s on gamma_s
for every k. Points of pieces: if x, y lie in pieces of levels <= k, then U_k = u and G_k = Du at x and y. So (E2)
follows from Step 2.
**Step 4 (extension).** S* is dense in cl R (Proposition M). By (E2), Du is L-Lipschitz on S* and u is Lipschitz on S*
(Du is bounded on the bounded set S*), so both extend uniquely to continuous ubar, G on cl R, and both inequalities of
(E2) hold on cl R by continuity. The second one says that ubar is differentiable at every point of cl R (one-sided at
boundary points) with gradient G. This is (F2), and (F1) holds because dR is in S*.
**Step 5 (F3, F4).** (F3): pieces V_C, one per circle C of A^-(C_1, C_2, C_3) minus the roots (each such C is the
successor of exactly one triple of the recursion), interiors disjoint (T3), residual of area 0 with the stated rate
(Proposition M). (F4): G = D ubar is Lipschitz, so (Rademacher) it is differentiable a.e. and its distributional
derivative is the bounded a.e. derivative; on int V_C, G = D phi_V has derivative m(C); the union of the int V_C has
full measure (Proposition M, T2: boundaries are null). So the distributional Hessian is the L^infinity function equal to
m(C) on int V_C, with no singular (jump or Cantor) part. m(C) in dGamma is C1(a). []

Remark (why this is the missing step). The bound in Step 2 uses that D^2 U_k takes values in {m(C)} u {m(C')^-} on
cl R, a set bounded uniformly in k (Lemma B), **and** that U_k is defined on a convex set containing all of S, so the
Lipschitz bound holds along straight segments that cross infinitely many pieces in the limit. LPS's u_k is defined only
on S_k, whose complement has infinitely many components in the limit; the fillers f_g are what makes the argument go
through.

----------------------------------------------------------------------------------------------------------------------

## 7. Application to our gaps (level 0)

For an acute gap of our construction (Farey triple (a, m, b) on the seam P side, the seam Y side, or a wall), the level-0
data are a transported K(omega) with omega = (C_a, C_m, C_b), the three Ford circles of the band packing (P_c: centre
(1/k^2, 2c), radius 1/k^2; Y_c: centre (-1/k^2, 2c); walls: P shifted by (-2, 0); L10 Theorem 3, 6, referee C1):
* *Contact triangle*: edges perpendicular to (o_s - o_G)^{1/2}, G the inner Soddy circle (= successor C_0): PROOF.md
  4.4 (i), L10 Theorem 6, **Lean** (`Hexagon2.lean` `chord_rule_P`, `chord_rule_Y`, `wall_tangentDir`); scale factors
  c Lam_P > 0, c Lam_Y (either sign: point reflection), Dw/(3(1 + r)) > 0 (L10 Theorem 2, 3; Lam_Y != 0 Lean).
* *Quadratics*: our phi_s are C^1-matched at the three non-collinear contacts (L10 2a, ledger P2a), with Hessians
  m(C_s). The standard quadratics of K(omega), transported to our contact triangle, have the same Hessians and are
  C^1-matched at the same points. A2's pair (B, alpha) depends only on the Hessians and the points (uniqueness in A2),
  so our B is the standard one, B = m(G)^-, and by A3 our phi_s are the transported standard quadratics plus one common
  affine function.
* *Arcs*: our fill arcs are **defined** as gamma_s := D(x_t, c_s, x_u), the de Rham curves whose apexes c_s are given by
  the tangent rule (3.1). In closed form these apexes are the hexagon apexes c_a, c_m, c_b of L10 Theorem 5 (**Lean**
  `Hexagon.lean`, `Hexagon2.lean`; right angles at the contacts exact), so our patches are bounded by exactly these
  arcs. With this definition no identification with LPS's circle-defined curves (Def. 5.1, Thm 5.5, sec. 6) is used.
So Theorem F applies, with R the region bounded by the three arcs (L10's "newly filled set R = Z minus the outer
degenerate triangles"). The numerical run `fill_c11_check.py` (sec. 8) builds the recursion directly from L10's actual
pieces (not from K(omega)) and checks every hypothesis at every gap to depth 6.

----------------------------------------------------------------------------------------------------------------------

## 8. Scripts and logs (all in `lines/L13/`; each exits nonzero on failure)

| script | what it checks | result |
|---|---|---|
| `anchor_exact.py` / `.log` | exact (sympy, Q(sqrt13)) at the anchor omega_0 = our P gap (-1, -1/2, 0): (ii), right angles, normal form, A4 matching, [Y], (E) at all three corners (B'_u = m(C'_u)^-, != m(C_u)^-, non-collinear), M1, M2 | PASS |
| `omega_scan.py` / `.log` | float, 1681 triples, radius ratios 10^-5..10^5: (ii) signs, right angles, (E) (non-collinear, selection), [Y], A5 angle formula, M1, M2, M4, kappa > 2/15 | PASS; angles in [45.09, 89.82] deg; kappa in [0.13359, 0.15888]; identity errors <= 3e-8 |
| `fill_c11_check.py 6` / `.log` | float, recursion from L10's actual pieces (P side and Y side for 4 Farey triples, top wall for 2), depth 6 (1093 gaps each): normal form at every gap, common Q, touching point = splitting point, first-order matching at new contacts, right angles and tangent rule, Lemma H on sampled arcs, apex signs; Lipschitz ratio of D U_6 on random and close pairs vs L | PASS; max errors 3e-13 (normal form), 1e-10 ([Y]), 3e-10 (angles), H3 violation 1e-16; Lipschitz ratio <= L in all 10 cases (attained to 1e-6 on close pairs) |
| `lpsgap.py` | helper (standard configuration, Lemma 7.5 solver) | - |

Caveats (referee 4, C5): the "right angle" checks in `anchor_exact.py` and `omega_scan.py` test perpendicularity only,
not the orientation of the corner (pi/2 versus 3 pi/2; that is now proved in T1, and referee 4's `indep_identities.py`
checks it). `fill_c11_check.py` computes the level-0 apexes from the tangent rule, not from L10's hexagon formulas
(they agree, L10 8.1, to 7e-9).

`fill_c11_check.py` reports kappa from polygonal approximations of the arcs (min 0.1434 over 10930 gaps); the exact values
are given by M4.

----------------------------------------------------------------------------------------------------------------------

## 9. Dependencies and residual risk

Inputs of Theorem F, with status:
1. **De Rham curve facts (D1)-(D4)**: classical (de Rham 1947 secs. 1-4, 1959; `docs/literature_apollonian.md`) and
   LPS Thm 5.5 (C^1, strictly convex; LPS's proof uses only Def. 5.1 and density, Obs. 5.3); also re-proved in L12
   Thm 1, 4(a) (side line, unrefereed). Low risk.
2. **Median lemma (Med)**, LPS Lemma 4.3: published, with a complete computational proof (Moebius normalisation plus a
   trigonometric identity). Used only in K3. Its conclusion [Y] is checked exactly at the anchor and numerically on 1681
   triples and 10930 of our gaps. Low risk.
3. **Anchor computation** (`anchor_exact.py`): exact arithmetic, sympy. Low risk; a referee can rerun it in seconds.
4. **Classical**: Descartes' theorem and the successor's position (1.3); Jordan / theta-curve theorem; Tietze-Nakajima;
   Rademacher. Standard.
5. **Level-0 identification** (sec. 7): PROOF.md 4.4 (i) (Lean chord rule), L10 Theorem 5 (Lean hexagons), C^1 matching
   (written, exact algebra, ledger P2a).
6. **C1(a)** for the final inclusion m(C) in dGamma (task 3 of L13, `docs/citations_hardening.md`).

No input of Theorem F rests on LPS's Thm 7.1, Thm 7.2, sec. 7.2, Prop. 4.5, Obs. 6.5, 6.6, Def. 5.1 (circle-defined
Apollonian curves) or Thm 5.4 as stated (Thm 5.5 is cited only as one source for the classical D1); the tangent rule enters only as the *definition* of the apexes (3.1),
and consistency of that definition through the recursion is Proposition K.

Residual risk: **low**. The places a referee should push: (i) Lemma K2's closedness step (the passage of the
perpendicularity relations to the limit, and that B'_u is continuous near omega*); (ii) T1's local convexity at the
corners and T2's use of the theta-curve theorem; (iii) Step 2 of Theorem E (finite crossings, the filler bound only on
cl g); (iv) that every circle of the recursion lies in the root interstice (Lemma B).

----------------------------------------------------------------------------------------------------------------------

## 10. Relation to the Whitney-Glaeser extension route (orchestrator / librarian suggestion)

The suggested route was: verify the Whitney-Glaeser C^{1,1} condition for the 1-jet (u, Du) on the union of filled
pieces, then cite an explicit extension theorem (Wells, J. Diff. Geom. 8 (1973); Le Gruyer, GAFA 19 (2009);
Azagra-Le Gruyer-Mudarra, arXiv 1706.02235, 1706.01721).
* **The condition is exactly Theorem E (E2).** On S* (the pieces of all levels plus dR):
  |Du(x) - Du(y)| <= L|x - y| and |u(y) - u(x) - Du(x).(y - x)| <= (L/2)|x - y|^2. This is the Whitney-Glaeser C^{1,1}
  condition with constant L = 1 + rho/2. Le Gruyer's 2009 condition (the minimal constant Gamma(f, G)) is implied, up to
  a factor at most 2 or so, by these two inequalities; I did not compute the optimal constant, since it is not needed.
* **The hard part is the same in both routes.** It is checking the inequalities for pairs x, y in *different* pieces,
  across infinitely many pieces and the residual set. Piecewise Hessian bounds give this only along paths inside the
  filled set, which is not path-connected through interiors. Step 2 of Theorem E does it with the fillers f_g on the
  level-k gaps, which make U_k C^{1,1} on the whole convex region. An extension theorem does not replace that step; it
  only takes over the final extension.
* **The extension theorem is not needed.** S* is dense in cl R (Proposition M), so the jet extends uniquely by
  continuity (Step 4), and the extension is *the* limit object, not some C^{1,1} function. If S* were not dense, a
  Whitney extension would still give a C^{1,1} function, but its Hessian off S* would be uncontrolled. That would break
  "D^2 u in dGamma a.e.", which needs full measure anyway.
* **What PROOF.md 4.4 / 4.6 need beyond "some C^{1,1} extension":**
  * (1) Du Lipschitz on the gap: gives "no Cantor part" (Rademacher: the distributional Hessian is the bounded a.e.
    Hessian);
  * (2) D^2 u = m(C) a.e.: needs the pieces to have full measure (Proposition M, kappa = 2/15);
  * (3) first-order matching on the arcs (F1);
  * (4) u = the given quadratics on the pieces.
  Theorem F gives all four. A Whitney extension alone gives only (1), and (4) on S*.
So the librarian's route and Theorem F agree. The cited extension theorems are a valid optional substitute for Step 4
only, and Step 4 is two lines.
