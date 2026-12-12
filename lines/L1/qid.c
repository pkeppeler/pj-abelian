// Quarter-symmetric sandpile identity from an integer potential guess.
//
// The identity on the W x H grid (sink = outer boundary) is invariant under both reflections,
// and so is any symmetric guess U0. We simulate the full legal stabilization of Lap(U0) on
// orbit representatives only: columns 0..Wq-1 (Wq = ceil(W/2)), rows 0..Hq-1 (Hq = ceil(H/2)).
// Toppling a representative q times means every cell of its orbit topples q times, which keeps
// the configuration symmetric, so the abelian property makes this exactly the full stabilization.
// Transfers along one axis (full length L, quarter length Lq, rep x):
//   to x-1 (if x > 0) weight 1, to x+1 (if x+1 < Lq) weight 1,
//   plus weight 1 to y = L-2-x when 0 <= y < Lq and its partner L-1-x >= Lq (the mirror image).
//   Even L: x = Lq-1 gets a self-loop. Odd L: centre c receives 2q from c-1, sends q back.
// The burning test is done the same way (sink neighbours of the representative cell).
// Every quarter cell's value equals the full configuration's value at that cell.
//
// Input : U0 quarter, int64, row-major Hq x Wq. Must be the restriction of a symmetric integer U0.
// Output: out.raw = quarter identity (uint8, Hq x Wq) if verified,
//         out.U   = exact integer potential U = U0 + odometer (int64, Hq x Wq) if requested.
// usage : qid W H U0q.int64 out.raw [out.U]
// exit 0 = VERIFIED IDENTITY, 2 = not the identity (guess overshot).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

static int W, H, Wq, Hq;
static int32_t *exX, *exY;   // mirror target (rep index along axis) or -1

static void setup_axis(int L, int Lq, int32_t **ex) {
    *ex = malloc(sizeof(int32_t) * Lq);
    for (int x = 0; x < Lq; x++) {
        int y = L - 2 - x, partner = L - 1 - x;
        (*ex)[x] = (y >= 0 && y < Lq && partner >= Lq) ? y : -1;
    }
}

// mapped full neighbour index along an axis (rep), or -1 for sink
static inline int right_nb(int x, int L) { if (x + 1 > L - 1) return -1; int a = x + 1, b = L - 2 - x; return a < b ? a : b; }

static long long stabilize(int32_t *h, int32_t *stack, int32_t *count) {
    long long sp = 0, t = 0, n = (long long)Wq * Hq;
    for (long long i = 0; i < n; i++) if (h[i] >= 4) stack[sp++] = (int32_t)i;
    while (sp) {
        int32_t i = stack[--sp];
        int32_t v = h[i];
        if (v < 4) continue;
        int32_t q = v >> 2;
        h[i] = v & 3;
        t += q;
        if (count) count[i] += q;
        int x = i % Wq, y = i / Wq;
#define BUMP(j) { int32_t jj = (j); int32_t o = h[jj]; h[jj] = o + q; if (o < 4 && o + q >= 4) stack[sp++] = jj; }
        if (x > 0) BUMP(i - 1);
        if (x + 1 < Wq) BUMP(i + 1);
        if (exX[x] >= 0) BUMP(i - x + exX[x]);
        if (y > 0) BUMP(i - Wq);
        if (y + 1 < Hq) BUMP(i + Wq);
        if (exY[y] >= 0) BUMP((int32_t)exY[y] * Wq + x);
#undef BUMP
    }
    return t;
}

static int burning_test(const int32_t *h, int32_t *stack) {
    long long n = (long long)Wq * Hq;
    int32_t *b = malloc(sizeof(int32_t) * n), *cnt = calloc(n, sizeof(int32_t));
    for (long long i = 0; i < n; i++) {
        int x = i % Wq, y = i / Wq;
        b[i] = h[i] + (x == 0) + (x == W - 1) + (y == 0) + (y == H - 1);
    }
    stabilize(b, stack, cnt);
    int ok = 1;
    for (long long i = 0; i < n; i++) if (cnt[i] != 1 || b[i] != h[i]) { ok = 0; break; }
    free(b); free(cnt);
    return ok;
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: %s W H U0q.int64 out.raw [out.U]\n", argv[0]); return 1; }
    W = atoi(argv[1]); H = atoi(argv[2]); Wq = (W + 1) / 2; Hq = (H + 1) / 2;
    long long n = (long long)Wq * Hq;
    if (n >= (1LL << 31) - 16) { fprintf(stderr, "quarter too large for int32 indices\n"); return 1; }
    setup_axis(W, Wq, &exX); setup_axis(H, Hq, &exY);
    int64_t *U = malloc(sizeof(int64_t) * n);
    FILE *fp = fopen(argv[3], "rb");
    if (!fp || fread(U, sizeof(int64_t), n, fp) != (size_t)n) { fprintf(stderr, "bad U0 file\n"); return 1; }
    fclose(fp);
    clock_t c0 = clock();
    int32_t *h = malloc(sizeof(int32_t) * n), *stack = malloc(sizeof(int32_t) * (n + 16));
    long long neg0 = 0;
    for (long long i = 0; i < n; i++) {
        int x = i % Wq, y = i / Wq;
        int64_t s = -4 * U[i];
        if (x > 0) s += U[i - 1];
        int r = right_nb(x, W); if (r >= 0) s += U[i - x + r];
        if (y > 0) s += U[i - Wq];
        int d = right_nb(y, H); if (d >= 0) s += U[(long long)d * Wq + x];
        if (s > INT32_MAX || s < INT32_MIN) { fprintf(stderr, "Laplacian overflow at %lld\n", i); return 1; }
        h[i] = (int32_t)s;
        if (s < 0) neg0++;
    }
    int want_U = argc > 5;
    int32_t *odo = want_U ? calloc(n, sizeof(int32_t)) : NULL;
    long long t = stabilize(h, stack, odo);
    int32_t mn = h[0], mx = h[0];
    for (long long i = 0; i < n; i++) { if (h[i] < mn) mn = h[i]; if (h[i] > mx) mx = h[i]; }
    int ok_range = (mn >= 0 && mx <= 3);
    int burn_ok = ok_range ? burning_test(h, stack) : 0;
    int ok = ok_range && burn_ok;
    if (ok) {
        uint8_t *out = malloc(n);
        for (long long i = 0; i < n; i++) out[i] = (uint8_t)h[i];
        fp = fopen(argv[4], "wb"); fwrite(out, 1, n, fp); fclose(fp); free(out);
        if (want_U) {
            for (long long i = 0; i < n; i++) U[i] += odo[i];
            fp = fopen(argv[5], "wb"); fwrite(U, sizeof(int64_t), n, fp); fclose(fp);
        }
    }
    int32_t omin = 0, omax = 0; double omean = 0;
    if (odo) { omin = omax = odo[0]; for (long long i = 0; i < n; i++) { if (odo[i] < omin) omin = odo[i]; if (odo[i] > omax) omax = odo[i]; omean += odo[i]; } omean /= n; }
    printf("%dx%d (quarter %dx%d): start had %lld negative cells; %lld topplings; odometer min %d mean %.1f max %d; "
           "final range [%d,%d]; burning test %s => %s; cpu %.1fs\n",
           W, H, Wq, Hq, neg0, t, omin, omean, omax, mn, mx, burn_ok ? "PASS" : "FAIL",
           ok ? "VERIFIED IDENTITY" : "NOT the identity (guess overshot)", (double)(clock() - c0) / CLOCKS_PER_SEC);
    return ok ? 0 : 2;
}
