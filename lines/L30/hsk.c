// L30: half-strip least function with a per-cell constraint shift (perturbed caps), exact and certified.
//
// Problem P(delta): least integer v >= 0 on {1..W} x {1,2,...} with Lap v <= 1 + delta(p), v(x,0) = g(x) = x(W+1-x),
// v = 0 on columns 0 and W+1. delta = 0 is L16's v_inf (lines/L16/hs.c, Lean `vinf`).
// Monotonicity [proved, WINDOW.md sec. 1]: delta1 <= delta2 pointwise  =>  v(delta1) >= v(delta2)
// (v(delta1) is admissible for delta2). So with delta = -1_R (resp. +1_R):  v_minus <= v_inf <= v_plus.
//
// Method (same as hs.c, generalised): s = 2 + [y=1] g + Lap_box v, cap kappa(p) = 3 + delta(p).
//  * legal topplings from a guess v0: p topples while s(p) > kappa(p). Gives the least admissible v >= v0.
//  * certificate (peeling lemma, general caps): admissible v is least iff no nonempty A in {v >= 1} has
//    deg_A(p) >= s(p) + 4 - kappa(p) for all p in A. Burning: zero set burnt; p burns when
//    s(p) + 3 - kappa(p) >= #unburnt nbrs. Survivors are removable (v -= 1_A keeps admissibility); repeat.
//  * box -> strip: row D identically 0 and delta = 0 on rows >= D - 1 (checked) => zero extension is the strip optimum.
//
// Env HSK_OBSTACLE=1: obstacle mode. Returns the least admissible v >= guess (legal topplings from the guess, least
// action principle); no descents, and the burning test is skipped (the result need not be the global least).
// usage: hsk W guess.bin mask.bin D out_prefix
//   guess.bin: int32 rows 1..cg (cg x W), any v0 >= 0 (rows beyond cg = 0).
//   mask.bin : int8  rows 1..cm (cm x W), delta in {-1,0,1} (rows beyond cm = 0).
// Prints: W c certified xc v(xc,y) for y = floor(0.45 L), plus topplings/descents. Writes out_prefix.bin (c x W int32).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef int32_t i32;
static int W, D;
static i32 *v, *s, *stk;
static int8_t *dl;
static uint8_t *burnt;
static i32 *deg;

static long long gval(int x) { return (long long)x * (W + 1 - x); }

static void build_s(void) {
    for (int y = 1; y <= D; y++) for (int x = 1; x <= W; x++) {
        long i = (long)(y - 1) * W + (x - 1);
        long long nb = 0;
        if (x > 1) nb += v[i - 1];
        if (x < W) nb += v[i + 1];
        if (y > 1) nb += v[i - W];
        if (y < D) nb += v[i + W];
        s[i] = (i32)(2 + nb - 4LL * v[i] + (y == 1 ? gval(x) : 0));
    }
}
static inline int kap(long i) { return 3 + dl[i]; }

static long long topple(void) {
    long long sp = 0, t = 0, n = (long long)W * D;
    for (long long i = 0; i < n; i++) if (s[i] > kap(i)) stk[sp++] = (i32)i;
    while (sp) {
        i32 i = stk[--sp];
        int k = kap(i);
        if (s[i] <= k) continue;
        i32 q = (s[i] - k + 3) / 4;
        s[i] -= 4 * q; v[i] += q; t += q;
        int x = i % W, y = i / W;
        i32 nb[4]; int m = 0;
        if (x > 0) nb[m++] = i - 1;
        if (x < W - 1) nb[m++] = i + 1;
        if (y > 0) nb[m++] = i - W;
        if (y < D - 1) nb[m++] = i + W;
        for (int j = 0; j < m; j++) { i32 u = nb[j]; int was = s[u] > kap(u); s[u] += q; if (!was && s[u] > kap(u)) stk[sp++] = u; }
    }
    return t;
}

static long burn(void) {
    long long n = (long long)W * D, sp = 0;
    for (long long i = 0; i < n; i++) burnt[i] = v[i] <= 0;
    for (long long i = 0; i < n; i++) {
        if (burnt[i]) continue;
        int x = i % W, y = i / W, d = 0;
        if (x > 0 && !burnt[i - 1]) d++;
        if (x < W - 1 && !burnt[i + 1]) d++;
        if (y > 0 && !burnt[i - W]) d++;
        if (y < D - 1 && !burnt[i + W]) d++;
        deg[i] = d;
    }
    for (long long i = 0; i < n; i++) if (!burnt[i] && s[i] + 3 - kap(i) >= deg[i]) { burnt[i] = 2; stk[sp++] = (i32)i; }
    while (sp) {
        i32 i = stk[--sp];
        int x = i % W, y = i / W;
        i32 nb[4]; int m = 0;
        if (x > 0) nb[m++] = i - 1;
        if (x < W - 1) nb[m++] = i + 1;
        if (y > 0) nb[m++] = i - W;
        if (y < D - 1) nb[m++] = i + W;
        for (int j = 0; j < m; j++) { i32 u = nb[j]; if (!burnt[u]) { deg[u]--; if (s[u] + 3 - kap(u) >= deg[u]) { burnt[u] = 2; stk[sp++] = u; } } }
    }
    long surv = 0;
    for (long long i = 0; i < n; i++) if (!burnt[i]) surv++;
    return surv;
}

static void alloc_all(void) {
    long long n = (long long)W * D;
    s = malloc(4 * n); stk = malloc(4 * (n + 8)); burnt = malloc(n); deg = malloc(4 * n);
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: hsk W guess.bin mask.bin D out_prefix\n"); return 1; }
    W = atoi(argv[1]); D = atoi(argv[4]);
    FILE *f = fopen(argv[2], "rb"); fseek(f, 0, SEEK_END); long sz = ftell(f); fseek(f, 0, SEEK_SET);
    int cg = (int)(sz / 4 / W); i32 *g0 = malloc(sz); if (fread(g0, 4, (size_t)cg * W, f) != (size_t)cg * W) return 3; fclose(f);
    f = fopen(argv[3], "rb"); fseek(f, 0, SEEK_END); sz = ftell(f); fseek(f, 0, SEEK_SET);
    int cm = (int)(sz / W); int8_t *m0 = malloc(sz); if (fread(m0, 1, (size_t)cm * W, f) != (size_t)cm * W) return 3; fclose(f);
    if (D < cg + 3) D = cg + 3;
    if (D < cm + 3) D = cm + 3;
    long long topp = 0; int desc = 0; long desc_cells = 0;
    for (;;) {
        long long n = (long long)W * D;
        v = calloc(n, 4); dl = calloc(n, 1);
        for (int y = 1; y <= cg && y <= D; y++) memcpy(v + (long)(y - 1) * W, g0 + (long)(y - 1) * W, 4L * W);
        for (int y = 1; y <= cm && y <= D; y++) memcpy(dl + (long)(y - 1) * W, m0 + (long)(y - 1) * W, W);
        alloc_all();
        build_s();
        topp = topple(); desc = 0; desc_cells = 0;
        int nodesc = getenv("HSK_OBSTACLE") != NULL;   // obstacle mode: least admissible v >= guess = topplings only
        for (; !nodesc;) {
            long surv = burn();
            if (!surv) break;
            desc++; desc_cells += surv;
            for (long long i = 0; i < n; i++) if (!burnt[i]) v[i] -= 1;
            build_s();
        }
        int zero = 1;
        for (int x = 0; x < W; x++) if (v[(long)(D - 1) * W + x] || v[(long)(D - 2) * W + x]) zero = 0;
        if (zero) break;
        // grow and restart from the current solution (it is <= the strip optimum only if it is a toppling result;
        // restarting from the original guess keeps the argument simple)
        free(v); free(dl); free(s); free(stk); free(burnt); free(deg);
        D = D + 16 + D / 4;
        fprintf(stderr, "grow D -> %d\n", D);
    }
    // independent final check: v >= 0, s <= kappa everywhere, least (burn == 0)
    build_s();
    long long n = (long long)W * D; int ok = 1;
    for (long long i = 0; i < n; i++) if (v[i] < 0 || s[i] > kap(i)) ok = 0;
    if (!getenv("HSK_OBSTACLE") && burn() != 0) ok = 0;
    int c = 0;
    for (int y = D; y >= 1 && !c; y--) for (int x = 0; x < W; x++) if (v[(long)(y - 1) * W + x]) { c = y; break; }
    int xc = W / 2 + 1, L = W + 1, ys = (int)(0.45 * L);
    printf("W=%d c=%d certified=%d xc=%d ys=%d v_axis=%d topplings=%lld descents=%d descent_cells=%ld\n",
           W, c, ok, xc, ys, v[(long)(ys - 1) * W + xc - 1], topp, desc, desc_cells);
    char fn[1024]; snprintf(fn, sizeof fn, "%s.bin", argv[5]);
    f = fopen(fn, "wb"); fwrite(v, 4, (size_t)c * W, f); fclose(f);
    return ok ? 0 : 2;
}
