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
// usage : qidc W H U0q.int64 out.raw [out.U]   (env QID_CKPT=path, QID_CKPT_SEC=seconds: checkpoint/resume)
// L14 change vs lines/L1/qid.c: periodic checkpoint of (h, odometer, topplings) during stabilisation, atomic
// (write tmp + rename), and resume from it. Abelian property: resuming from any intermediate (h, odometer) of a legal
// toppling sequence gives the same final configuration and odometer. The odometer is always tracked (needed to resume).
// exit 0 = VERIFIED IDENTITY, 2 = not the identity (guess overshot).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <unistd.h>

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

static const char *ckpt_path = NULL; static double ckpt_sec = 1800;
static long long t_done = 0;   // topplings done before this process (from a checkpoint)

static void write_ckpt(const int32_t *h, const int32_t *odo, long long t) {
    if (!ckpt_path) return;
    char tmp[4096]; snprintf(tmp, sizeof tmp, "%s.tmp", ckpt_path);
    FILE *f = fopen(tmp, "wb"); if (!f) { perror("ckpt"); return; }
    long long n = (long long)Wq * Hq; int32_t hdr[2] = {W, H};
    int ok = fwrite(hdr, sizeof hdr, 1, f) == 1 && fwrite(&t, sizeof t, 1, f) == 1 &&
             fwrite(h, sizeof(int32_t), n, f) == (size_t)n && fwrite(odo, sizeof(int32_t), n, f) == (size_t)n;
    ok = ok && fflush(f) == 0 && fsync(fileno(f)) == 0; fclose(f);
    if (ok) rename(tmp, ckpt_path); else fprintf(stderr, "checkpoint write failed\n");
    fprintf(stderr, "checkpoint: %lld topplings\n", t); fflush(stderr);
}

static int read_ckpt(int32_t *h, int32_t *odo) {
    if (!ckpt_path) return 0;
    FILE *f = fopen(ckpt_path, "rb"); if (!f) return 0;
    long long n = (long long)Wq * Hq; int32_t hdr[2]; long long t;
    int ok = fread(hdr, sizeof hdr, 1, f) == 1 && hdr[0] == W && hdr[1] == H && fread(&t, sizeof t, 1, f) == 1 &&
             fread(h, sizeof(int32_t), n, f) == (size_t)n && fread(odo, sizeof(int32_t), n, f) == (size_t)n;
    fclose(f);
    if (ok) { t_done = t; fprintf(stderr, "resumed from checkpoint at %lld topplings\n", t); }
    return ok;
}

static long long stabilize(int32_t *h, int32_t *stack, int32_t *count, int ckpt) {
    long long sp = 0, t = 0, n = (long long)Wq * Hq, it = 0;
    time_t last = time(NULL);
    for (long long i = 0; i < n; i++) if (h[i] >= 4) stack[sp++] = (int32_t)i;
    while (sp) {
        if (ckpt && ((++it) & ((1 << 26) - 1)) == 0 && difftime(time(NULL), last) >= ckpt_sec) {
            write_ckpt(h, count, t_done + t); last = time(NULL);
        }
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

static int burning_test(const int32_t *h, int32_t *stack, const char *unburnt_path) {
    long long n = (long long)Wq * Hq;
    int32_t *b = malloc(sizeof(int32_t) * n), *cnt = calloc(n, sizeof(int32_t));
    if (!b || !cnt) { fprintf(stderr, "out of memory (burning test)\n"); exit(1); }
    for (long long i = 0; i < n; i++) {
        int x = i % Wq, y = i / Wq;
        b[i] = h[i] + (x == 0) + (x == W - 1) + (y == 0) + (y == H - 1);
    }
    stabilize(b, stack, cnt, 0);
    long long bad = 0;
    for (long long i = 0; i < n; i++) if (cnt[i] != 1 || b[i] != h[i]) bad++;
    if (bad && unburnt_path) {   // cells that did not topple exactly once (diagnostic for repairs)
        uint8_t *m = malloc(n);
        for (long long i = 0; i < n; i++) m[i] = (uint8_t)(cnt[i] == 1 ? 0 : (cnt[i] == 0 ? 1 : 2));
        FILE *f = fopen(unburnt_path, "wb"); fwrite(m, 1, n, f); fclose(f); free(m);
    }
    if (bad) fprintf(stderr, "burning test: %lld bad cells\n", bad);
    free(b); free(cnt);
    return bad == 0;
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: %s W H U0q.int64 out.raw [out.U]\n", argv[0]); return 1; }
    W = atoi(argv[1]); H = atoi(argv[2]); Wq = (W + 1) / 2; Hq = (H + 1) / 2;
    long long n = (long long)Wq * Hq;
    if (n >= (1LL << 31) - 16) { fprintf(stderr, "quarter too large for int32 indices\n"); return 1; }
    setup_axis(W, Wq, &exX); setup_axis(H, Hq, &exY);
    int64_t *U = malloc(sizeof(int64_t) * n);
    FILE *fp = fopen(argv[3], "rb");
    if (!U || !fp || fread(U, sizeof(int64_t), n, fp) != (size_t)n) { fprintf(stderr, "bad U0 file\n"); return 1; }
    fclose(fp);
    clock_t c0 = clock(); time_t w0 = time(NULL);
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
    free(U);   // memory: re-read U0 from file when writing U
    int want_U = argc > 5;
    ckpt_path = getenv("QID_CKPT"); if (getenv("QID_CKPT_SEC")) ckpt_sec = atof(getenv("QID_CKPT_SEC"));
    int32_t *odo = calloc(n, sizeof(int32_t));
    if (!h || !stack || !odo) { fprintf(stderr, "out of memory\n"); return 1; }
    read_ckpt(h, odo);
    long long t = t_done + stabilize(h, stack, odo, 1);
    int32_t mn = h[0], mx = h[0];
    for (long long i = 0; i < n; i++) { if (h[i] < mn) mn = h[i]; if (h[i] > mx) mx = h[i]; }
    int32_t omin = odo[0], omax = odo[0]; double omean = 0;
    for (long long i = 0; i < n; i++) { if (odo[i] < omin) omin = odo[i]; if (odo[i] > omax) omax = odo[i]; omean += odo[i]; }
    omean /= n;
    if (want_U) {   // U = U0 + odometer, written whether or not the result verifies (on failure it is an upper bound)
        FILE *fi = fopen(argv[3], "rb"), *fo = fopen(argv[5], "wb");
        long long CH = 1 << 22; int64_t *buf = malloc(sizeof(int64_t) * CH);
        for (long long i0 = 0; i0 < n; i0 += CH) {
            long long m = n - i0 < CH ? n - i0 : CH;
            if (fread(buf, sizeof(int64_t), m, fi) != (size_t)m) { fprintf(stderr, "U0 reread failed\n"); return 1; }
            for (long long k = 0; k < m; k++) buf[k] += odo[i0 + k];
            fwrite(buf, sizeof(int64_t), m, fo);
        }
        fclose(fi); fclose(fo); free(buf);
    }
    free(odo);
    int ok_range = (mn >= 0 && mx <= 3);
    char ub[4096]; snprintf(ub, sizeof ub, "%s.unburnt", argv[4]);
    int burn_ok = ok_range ? burning_test(h, stack, ub) : 0;
    int ok = ok_range && burn_ok;
    if (ok) {
        uint8_t *out = malloc(n);
        for (long long i = 0; i < n; i++) out[i] = (uint8_t)h[i];
        fp = fopen(argv[4], "wb"); fwrite(out, 1, n, fp); fclose(fp); free(out);
    }
    printf("%dx%d (quarter %dx%d): start had %lld negative cells; %lld topplings; odometer min %d mean %.1f max %d; "
           "final range [%d,%d]; burning test %s => %s; cpu %.1fs wall %.0fs\n",
           W, H, Wq, Hq, neg0, t, omin, omean, omax, mn, mx, burn_ok ? "PASS" : "FAIL",
           ok ? "VERIFIED IDENTITY" : "NOT the identity (guess overshot)", (double)(clock() - c0) / CLOCKS_PER_SEC,
           difftime(time(NULL), w0));
    return ok ? 0 : 2;
}
