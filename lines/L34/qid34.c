// Quarter-symmetric sandpile identity from an integer potential guess (line L34).
//
// Same mathematics and same command line as lines/L14/qidc.c (which is lines/L1/qid.c plus checkpoints and peeling):
// stabilise h = Lap(U0) on orbit representatives by legal topplings, peel if asked, run Dhar's burning test.
// The neighbour and mirror rules are unchanged; see the header of lines/L1/qid.c for their derivation.
//
// L34 changes:
//  1. Certificate. After the last toppling the program re-reads U0 and checks h == Lap(U0 + odometer) on every cell,
//     in a code path separate from the toppling loop. The burning test proves "recurrent"; this proves "in the zero
//     class". Both are needed: a toppler that loses one update still ends recurrent. Output is accepted only if both pass.
//  2. U0 is never held in memory. Lap needs rows y-1, y, y+1 only, so the file is streamed with a three-row window.
//  3. Burning test in 2 bytes per cell (int8 heights, uint8 counts) with a breadth-first frontier instead of the
//     depth-first stack, which used to touch the whole 4-byte-per-cell stack. From a stable configuration (h <= 3)
//     no cell topples twice in a burning test (the first cell to do so would have received at most 4 chips), so
//     heights stay below 8 and a cell with h < 0 never topples. Negative heights are therefore clamped to -8; the
//     code aborts if a height ever leaves the int8 range.
//  4. Cell indices are 64-bit in all arithmetic. Stored indices are uint32 (quarter grid below 2^32 cells, W up to
//     about 107,000 at H = 1.5 W) or uint64 when built with -DIDX64.
//  5. out.raw is written in chunks, not through a second full-size buffer.
//
// Input : U0 quarter, int64, row-major Hq x Wq. Must be the restriction of a symmetric integer U0.
// Output: out.raw = quarter identity (uint8, Hq x Wq) if verified,
//         out.U   = exact integer potential U = U0 + odometer (int64, Hq x Wq) if requested.
// usage : qid34 W H U0q.int64 out.raw [out.U]
// env   : QID_CKPT=path, QID_CKPT_SEC=seconds (checkpoint/resume; same file format as L14 qidc)
//         QID_PEEL=max passes, QID_PEEL_K=k (as L14 qidc)
// exit 0 = VERIFIED IDENTITY, 2 = not verified, 1 = usage, I/O or overflow error.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <unistd.h>

#ifdef IDX64
typedef uint64_t idx_t;
#define IDX_LIMIT INT64_MAX
#else
typedef uint32_t idx_t;
#define IDX_LIMIT ((int64_t)UINT32_MAX)
#endif

static int W, H, Wq, Hq;
static int64_t N;            // quarter cells
static int32_t *exX, *exY;   // mirror target (rep index along axis) or -1

static void die(const char *msg) { fprintf(stderr, "%s\n", msg); exit(1); }

static void setup_axis(int L, int Lq, int32_t **ex) {
    *ex = malloc(sizeof(int32_t) * Lq);
    if (!*ex) die("out of memory");
    for (int x = 0; x < Lq; x++) {
        int y = L - 2 - x, partner = L - 1 - x;
        (*ex)[x] = (y >= 0 && y < Lq && partner >= Lq) ? y : -1;
    }
}

// mapped full neighbour index along an axis (rep), or -1 for sink
static inline int right_nb(int x, int L) { if (x + 1 > L - 1) return -1; int a = x + 1, b = L - 2 - x; return a < b ? a : b; }

// ---- streamed Laplacian of V = U0 (+ odometer) ---------------------------------------------------------------------
// Calls row_fn(y, lap_row, ctx) for y = 0..Hq-1 with lap_row[x] = Lap V at the representative (x, y), as int64.
// right_nb(y, H) is y+1, y or y-1, so three rows suffice.
typedef void (*row_fn)(int y, const int64_t *lap, void *ctx);

static void read_row(FILE *f, int64_t *buf, const int32_t *odo, int y) {
    if (fread(buf, sizeof(int64_t), Wq, f) != (size_t)Wq) die("U0 file too short");
    if (odo) { const int32_t *o = odo + (int64_t)y * Wq; for (int x = 0; x < Wq; x++) buf[x] += o[x]; }
}

static void stream_lap(const char *path, const int32_t *odo, row_fn fn, void *ctx) {
    FILE *f = fopen(path, "rb");
    if (!f) die("cannot open U0 file");
    int64_t *rows[3], *lap = malloc(sizeof(int64_t) * Wq);
    for (int k = 0; k < 3; k++) rows[k] = malloc(sizeof(int64_t) * Wq);
    if (!lap || !rows[0] || !rows[1] || !rows[2]) die("out of memory");
    int64_t *prev = rows[0], *cur = rows[1], *next = rows[2];
    read_row(f, cur, odo, 0);
    for (int y = 0; y < Hq; y++) {
        if (y + 1 < Hq) read_row(f, next, odo, y + 1);
        int d = right_nb(y, H);
        const int64_t *down = d < 0 ? NULL : d == y + 1 ? next : d == y ? cur : d == y - 1 ? prev : NULL;
        if (d >= 0 && !down) die("internal: unexpected mirror row");
        for (int x = 0; x < Wq; x++) {
            int64_t s = -4 * cur[x];
            if (x > 0) s += cur[x - 1];
            int r = right_nb(x, W); if (r >= 0) s += cur[r];
            if (y > 0) s += prev[x];
            if (down) s += down[x];
            lap[x] = s;
        }
        fn(y, lap, ctx);
        int64_t *t = prev; prev = cur; cur = next; next = t;
    }
    if (fgetc(f) != EOF) die("U0 file longer than Hq x Wq int64");
    fclose(f); free(lap); for (int k = 0; k < 3; k++) free(rows[k]);
}

struct init_ctx { int32_t *h; int64_t neg; };
static void init_row(int y, const int64_t *lap, void *p) {
    struct init_ctx *c = p; int32_t *h = c->h + (int64_t)y * Wq;
    for (int x = 0; x < Wq; x++) {
        if (lap[x] > INT32_MAX || lap[x] < INT32_MIN) die("Laplacian overflow");
        h[x] = (int32_t)lap[x]; c->neg += lap[x] < 0;
    }
}

struct cert_ctx { const int32_t *h; int64_t bad; };
static void cert_row(int y, const int64_t *lap, void *p) {
    struct cert_ctx *c = p; const int32_t *h = c->h + (int64_t)y * Wq;
    for (int x = 0; x < Wq; x++) c->bad += lap[x] != (int64_t)h[x];
}

// ---- checkpoints (format of L14 qidc) ------------------------------------------------------------------------------
static const char *ckpt_path = NULL; static double ckpt_sec = 1800;
static long long t_done = 0;   // topplings done before this process (from a checkpoint)

static void write_ckpt(const int32_t *h, const int32_t *odo, long long t) {
    if (!ckpt_path) return;
    char tmp[4096]; snprintf(tmp, sizeof tmp, "%s.tmp", ckpt_path);
    FILE *f = fopen(tmp, "wb"); if (!f) { perror("ckpt"); return; }
    int32_t hdr[2] = {W, H};
    int ok = fwrite(hdr, sizeof hdr, 1, f) == 1 && fwrite(&t, sizeof t, 1, f) == 1 &&
             fwrite(h, sizeof(int32_t), N, f) == (size_t)N && fwrite(odo, sizeof(int32_t), N, f) == (size_t)N;
    ok = ok && fflush(f) == 0 && fsync(fileno(f)) == 0; fclose(f);
    if (ok) rename(tmp, ckpt_path); else fprintf(stderr, "checkpoint write failed\n");
    fprintf(stderr, "checkpoint: %lld topplings\n", t); fflush(stderr);
}

static int read_ckpt(int32_t *h, int32_t *odo) {
    if (!ckpt_path) return 0;
    FILE *f = fopen(ckpt_path, "rb"); if (!f) return 0;
    int32_t hdr[2]; long long t;
    int ok = fread(hdr, sizeof hdr, 1, f) == 1 && hdr[0] == W && hdr[1] == H && fread(&t, sizeof t, 1, f) == 1 &&
             fread(h, sizeof(int32_t), N, f) == (size_t)N && fread(odo, sizeof(int32_t), N, f) == (size_t)N;
    fclose(f);
    if (ok) { t_done = t; fprintf(stderr, "resumed from checkpoint at %lld topplings\n", t); }
    else fprintf(stderr, "checkpoint present but unusable; it may have overwritten part of the state\n");
    return ok;
}

// ---- stabilisation -------------------------------------------------------------------------------------------------
static long long stabilize(int32_t *h, idx_t *stack, int32_t *odo, int ckpt) {
    int64_t sp = 0; long long t = 0, it = 0;
    time_t last = time(NULL);
    for (int64_t i = 0; i < N; i++) if (h[i] >= 4) stack[sp++] = (idx_t)i;
    while (sp) {
        if (ckpt && ((++it) & ((1 << 26) - 1)) == 0 && difftime(time(NULL), last) >= ckpt_sec) {
            write_ckpt(h, odo, t_done + t); last = time(NULL);
        }
        idx_t i = stack[--sp];
        int32_t v = h[i];
        if (v < 4) continue;
        int32_t q = v >> 2;
        h[i] = v & 3;
        t += q;
        if (__builtin_add_overflow(odo[i], q, &odo[i])) die("odometer overflow (int32)");
        int x = (int)(i % (idx_t)Wq), y = (int)(i / (idx_t)Wq);
#define BUMP(j) { int64_t jj = (j); int32_t o = h[jj], s; if (__builtin_add_overflow(o, q, &s)) die("height overflow (int32)"); \
                  h[jj] = s; if (o < 4 && s >= 4) stack[sp++] = (idx_t)jj; }
#ifdef QID_FAULT   // test builds only: lose one chip transfer, to show what the certificate catches (see regress.py)
        static int faulted = 0;
        if (!faulted && t >= (QID_FAULT) && x > 0) { faulted = 1; h[i - 1] -= q; }
#endif
        if (x > 0) BUMP((int64_t)i - 1);
        if (x + 1 < Wq) BUMP((int64_t)i + 1);
        if (exX[x] >= 0) BUMP((int64_t)i - x + exX[x]);
        if (y > 0) BUMP((int64_t)i - Wq);
        if (y + 1 < Hq) BUMP((int64_t)i + Wq);
        if (exY[y] >= 0) BUMP((int64_t)exY[y] * Wq + x);
#undef BUMP
    }
    return t;
}

// ---- burning test --------------------------------------------------------------------------------------------------
// Add the sink firing to h and stabilise. Recurrent iff every cell topples exactly once and the result equals h.
// Returns the number of bad cells (0 = recurrent). cnt[i] = number of topplings of cell i (saturating at 255);
// the unburnt set (cnt == 0) is the removable set of the peeling lemma. Requires h <= 3 on entry (stable); cells with
// h < 0 are legal input (they occur after an overshooting guess), never topple, and count as bad.
struct vec { idx_t *a; int64_t n, cap; };
static inline void vpush(struct vec *v, int64_t i) {
    if (v->n == v->cap) {
        v->cap = v->cap ? 2 * v->cap : 1 << 16;
        v->a = realloc(v->a, sizeof(idx_t) * v->cap);
        if (!v->a) die("out of memory (burning frontier)");
    }
    v->a[v->n++] = (idx_t)i;
}

static int64_t burning(const int32_t *h, int8_t *b, uint8_t *cnt) {
    for (int y = 0; y < Hq; y++) {
        int64_t r = (int64_t)y * Wq;
        for (int x = 0; x < Wq; x++)
            b[r + x] = (int8_t)((h[r + x] < -8 ? -8 : h[r + x]) + (x == 0) + (x == W - 1) + (y == 0) + (y == H - 1));
    }
    memset(cnt, 0, N);
    struct vec cur = {0}, nxt = {0};
    for (int64_t i = 0; i < N; i++) if (b[i] >= 4) vpush(&cur, i);
    while (cur.n) {
        for (int64_t k = 0; k < cur.n; k++) {
            int64_t i = cur.a[k];
            int v = b[i];
            if (v < 4) continue;
            int q = v >> 2;
            b[i] = (int8_t)(v & 3);
            cnt[i] = (uint8_t)(cnt[i] + q > 255 ? 255 : cnt[i] + q);
            int x = (int)(i % Wq), y = (int)(i / Wq);
#define BUMP(j) { int64_t jj = (j); int o = b[jj], s = o + q; if (s > 127) die("burning test: height overflow"); \
                  b[jj] = (int8_t)s; if (o < 4 && s >= 4) vpush(&nxt, jj); }
            if (x > 0) BUMP(i - 1);
            if (x + 1 < Wq) BUMP(i + 1);
            if (exX[x] >= 0) BUMP(i - x + exX[x]);
            if (y > 0) BUMP(i - Wq);
            if (y + 1 < Hq) BUMP(i + Wq);
            if (exY[y] >= 0) BUMP((int64_t)exY[y] * Wq + x);
#undef BUMP
        }
        struct vec t = cur; cur = nxt; nxt = t; nxt.n = 0;
    }
    free(cur.a); free(nxt.a);
    int64_t bad = 0;
    for (int64_t i = 0; i < N; i++) bad += (cnt[i] != 1 || (int32_t)b[i] != h[i]);
    return bad;
}

// Untopple every unburnt cell k times (orbit representatives): U -= k on A. Config: +4k at p, -k to each mapped
// neighbour (same multiplicities as a toppling, opposite sign).
static int64_t untopple(int32_t *h, int32_t *odo, const uint8_t *cnt, int32_t k) {
    int64_t c = 0;
    for (int64_t i = 0; i < N; i++) {
        if (cnt[i]) continue;
        c++; odo[i] -= k; h[i] += 4 * k;
        int x = (int)(i % Wq), y = (int)(i / Wq);
        if (x > 0) h[i - 1] -= k;
        if (x + 1 < Wq) h[i + 1] -= k;
        if (exX[x] >= 0) h[i - x + exX[x]] -= k;
        if (y > 0) h[i - Wq] -= k;
        if (y + 1 < Hq) h[i + Wq] -= k;
        if (exY[y] >= 0) h[(int64_t)exY[y] * Wq + x] -= k;
    }
    return c;
}

static void range_of(const int32_t *h, int32_t *mn, int32_t *mx) {
    *mn = *mx = h[0];
    for (int64_t i = 0; i < N; i++) { if (h[i] < *mn) *mn = h[i]; if (h[i] > *mx) *mx = h[i]; }
}

static const char *ub_path(const char *p) { static char b[4096]; snprintf(b, sizeof b, "%s.unburnt", p); return b; }

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: %s W H U0q.int64 out.raw [out.U]\n", argv[0]); return 1; }
    W = atoi(argv[1]); H = atoi(argv[2]);
    if (W < 1 || H < 1) die("W and H must be positive");
    Wq = (W + 1) / 2; Hq = (H + 1) / 2; N = (int64_t)Wq * Hq;
    if (N >= IDX_LIMIT - 16) die("quarter too large for this build's stored indices (rebuild with -DIDX64)");
    setup_axis(W, Wq, &exX); setup_axis(H, Hq, &exY);
    clock_t c0 = clock(); time_t w0 = time(NULL);
    const char *u0path = argv[3];

    int32_t *h = malloc(sizeof(int32_t) * N);
    idx_t *stack = malloc(sizeof(idx_t) * (N + 16));   // touched only as deep as the toppling order needs
    int32_t *odo = calloc(N, sizeof(int32_t));
    if (!h || !stack || !odo) die("out of memory");
    struct init_ctx ic = {h, 0};
    stream_lap(u0path, NULL, init_row, &ic);
    long long neg0 = ic.neg;

    ckpt_path = getenv("QID_CKPT"); if (getenv("QID_CKPT_SEC")) ckpt_sec = atof(getenv("QID_CKPT_SEC"));
    if (ckpt_path && !read_ckpt(h, odo) && access(ckpt_path, F_OK) == 0) {   // failed read may have clobbered h/odo
        memset(odo, 0, sizeof(int32_t) * N); ic.neg = 0; stream_lap(u0path, NULL, init_row, &ic);
    }
    long long t = t_done + stabilize(h, stack, odo, 1);

    // Peeling (two-sided correction; cf. Friedrich-Levine sec. 4, L16 Lemma P). After stabilisation U = U0 + odo is
    // admissible (Lap U <= 3), so U >= U* (U* is the least admissible function). If the burning test fails, its unburnt
    // set A has deg_A(p) >= c(p) + 1 on A, so U - 1_A is admissible, hence still >= U*. Repeat until the test passes:
    // each pass lowers max(U - U*) by >= 1, so passes <= max(U0 - U*)+. Correctness rests only on the final checks.
    // QID_PEEL_K = k > 1: lower U by k on A (may undershoot U*), then re-stabilise by legal topplings: the result is the
    // least admissible function >= U - k 1_A, which lies between U* and U - 1_A, so each pass still makes progress.
    long long peel_max = getenv("QID_PEEL") ? atoll(getenv("QID_PEEL")) : 0, peels = 0, peeled = 0;
    int32_t pk = getenv("QID_PEEL_K") ? atoi(getenv("QID_PEEL_K")) : 1;
    int32_t mn, mx; range_of(h, &mn, &mx);
    int8_t *b = malloc(N); uint8_t *cnt = malloc(N);
    if (!b || !cnt) die("out of memory (burning test)");
    if (mx > 3) die("internal: unstable after stabilisation");
    int64_t bad = burning(h, b, cnt);
    while (bad > 0 && peels < peel_max) {
        int64_t k = untopple(h, odo, cnt, pk);
        if (k == 0) break;
        if (pk > 1) t += stabilize(h, stack, odo, 0);
        peels++; peeled += k;
        if (peels % 10 == 1) { fprintf(stderr, "peel %lld: %lld cells\n", peels, (long long)k); fflush(stderr); }
        range_of(h, &mn, &mx);
        if (mx > 3) die("internal: unstable after a peel pass");
        bad = burning(h, b, cnt);
    }
    if (peel_max > 0) fprintf(stderr, "peeling: %lld passes, %lld cell-untopplings\n", peels, peeled);
    if (bad > 0) {                                      // unburnt mask, as L14 qidc writes it
        FILE *f = fopen(ub_path(argv[4]), "wb");
        if (f) { for (int64_t i = 0; i < N; i++) b[i] = (int8_t)(cnt[i] == 0); fwrite(b, 1, N, f); fclose(f); }
    }
    free(b); free(cnt); free(stack);

    // Certificate: h == Lap(U0 + odometer), recomputed from the file.
    struct cert_ctx cc = {h, 0};
    stream_lap(u0path, odo, cert_row, &cc);

    int32_t omin = odo[0], omax = odo[0]; double omean = 0;
    for (int64_t i = 0; i < N; i++) { if (odo[i] < omin) omin = odo[i]; if (odo[i] > omax) omax = odo[i]; omean += odo[i]; }
    omean /= N;

    enum { CH = 1 << 22 };
    if (argc > 5) {   // U = U0 + odometer, written whether or not the result verifies (on failure it is an upper bound)
        FILE *fi = fopen(u0path, "rb"), *fo = fopen(argv[5], "wb");
        int64_t *buf = malloc(sizeof(int64_t) * CH);
        if (!fi || !fo || !buf) die("cannot write U");
        for (int64_t i0 = 0; i0 < N; i0 += CH) {
            int64_t m = N - i0 < CH ? N - i0 : CH;
            if (fread(buf, sizeof(int64_t), m, fi) != (size_t)m) die("U0 reread failed");
            for (int64_t k = 0; k < m; k++) buf[k] += odo[i0 + k];
            if (fwrite(buf, sizeof(int64_t), m, fo) != (size_t)m) die("U write failed");
        }
        fclose(fi); if (fclose(fo) != 0) die("U write failed"); free(buf);
    }
    free(odo);

    int ok_range = (mn >= 0 && mx <= 3), burn_ok = (bad == 0), cert_ok = (cc.bad == 0);
    int ok = ok_range && burn_ok && cert_ok;
    if (ok) {
        FILE *fp = fopen(argv[4], "wb"); uint8_t *out = malloc(CH);
        if (!fp || !out) die("cannot write output");
        for (int64_t i0 = 0; i0 < N; i0 += CH) {
            int64_t m = N - i0 < CH ? N - i0 : CH;
            for (int64_t k = 0; k < m; k++) out[k] = (uint8_t)h[i0 + k];
            if (fwrite(out, 1, m, fp) != (size_t)m) die("output write failed");
        }
        if (fclose(fp) != 0) die("output write failed");
        free(out);
    }
    printf("%dx%d (quarter %dx%d): start had %lld negative cells; %lld topplings; %lld peel passes; odometer min %d mean %.1f max %d; "
           "final range [%d,%d]; burning test %s; certificate %s (%lld cells differ) => %s; cpu %.1fs wall %.0fs\n",
           W, H, Wq, Hq, neg0, t, peels, omin, omean, omax, mn, mx, burn_ok ? "PASS" : "FAIL",
           cert_ok ? "PASS" : "FAIL", (long long)cc.bad,
           ok ? "VERIFIED IDENTITY" : !cert_ok ? "NOT verified (certificate failed: solver or input error)"
                                               : "NOT the identity (guess overshot)",
           (double)(clock() - c0) / CLOCKS_PER_SEC, difftime(time(NULL), w0));
    return ok ? 0 : 2;
}
