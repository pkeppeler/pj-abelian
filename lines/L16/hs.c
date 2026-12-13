// Half-strip least function v_inf(W) (Lean: Switch.lean `vinf`, `capC`), computed exactly and certified.
//
// v_inf = least integer v >= 0 on {1..W} x {1,2,...} with Lap v <= 1, v(x,0) = g(x) = x(W+1-x), v(0,y) = v(W+1,y) = 0.
// Work on the box {1..W} x {1..D} with v = 0 on row D+1. With s = 2 + [y=1] g + Lap_box v (Lap_box: zero outside the box),
// Lap v <= 1  <=>  s <= 3, so the box problem is sandpile stabilisation of s0 = 2 + [y=1] g, and v is its odometer
// (least action principle). From any guess v0 >= 0 we run legal topplings from s0 + Lap_box v0 (gives an admissible v >= v0),
// then CERTIFY leastness with the peeling lemma (NOTES.md sec. 2):
//   an admissible v is least  <=>  no nonempty A in {v >= 1} has deg_A(p) >= s(p) + 1 for all p in A,
// checked by the burning algorithm (cells with v = 0 start burnt; p burns when s(p) >= #unburnt nbrs). If cells
// survive, A = survivors is removable: v -= 1_A keeps admissibility; repeat ("descent"). Ends at the least box solution.
// Box -> half-strip: if row D of the result is 0, the zero extension is in HalfAdm (Lap at row D+1 = v(.,D) = 0) and
// least there (same lemma: any removable A lies in supp v), so it equals v_inf, and c(W) = last nonzero row.
//
// Modes:
//   hs scan W1 W2 D0 out.tsv [dumpdir] : W1 from scratch (guess 0) or from dumpdir/v<W1-1>.bin if present, then
//        W1+1..W2 by the monotone guess v_{W+1}(x) >= max(v_W(x), v_W(x-1)) (NOTES sec. 2), each certified.
//   hs scale Wsrc src.bin W dfac margin rel out.tsv [dumpdir] : guess = (1-rel)*scaled stored solution - margin, certified.
// Env HS_SEAM=file: append the centre-column seam record (see seam()).
// Dumps (optional): dumpdir/v<W>.bin = int32 rows 1..c (c x W), only if W in a dump list (env HS_DUMP="w1,w2,..." or "all").
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>

typedef int32_t i32;
static int W, D;           // box W x D, index (y-1)*W + (x-1)
static i32 *v, *s, *stk;
static uint8_t *burnt;

static void build_s(void) {   // s = 2 + [y=1]g + Lap_box v
    for (int y = 1; y <= D; y++) for (int x = 1; x <= W; x++) {
        long i = (long)(y - 1) * W + (x - 1);
        long nb = 0;
        if (x > 1) nb += v[i - 1];
        if (x < W) nb += v[i + 1];
        if (y > 1) nb += v[i - W];
        if (y < D) nb += v[i + W];
        long val = 2 + nb - 4L * v[i] + (y == 1 ? (long)x * (W + 1 - x) : 0);
        s[i] = (i32)val;
    }
}

static long long topple(void) {
    long long sp = 0, t = 0, n = (long long)W * D;
    for (long long i = 0; i < n; i++) if (s[i] >= 4) stk[sp++] = (i32)i;
    while (sp) {
        i32 i = stk[--sp];
        i32 h = s[i];
        if (h < 4) continue;
        i32 q = h >> 2;
        s[i] = h & 3; v[i] += q; t += q;
        int x = i % W, y = i / W;
        if (x > 0)     { s[i - 1] += q; if (s[i - 1] >= 4 && s[i - 1] - q < 4) stk[sp++] = i - 1; }
        if (x < W - 1) { s[i + 1] += q; if (s[i + 1] >= 4 && s[i + 1] - q < 4) stk[sp++] = i + 1; }
        if (y > 0)     { s[i - W] += q; if (s[i - W] >= 4 && s[i - W] - q < 4) stk[sp++] = i - W; }
        if (y < D - 1) { s[i + W] += q; if (s[i + W] >= 4 && s[i + W] - q < 4) stk[sp++] = i + W; }
    }
    return t;
}

// burning on {v >= 1}; returns #survivors (0 = least); survivors marked burnt[i]==0 && v>=1
static long burn(void) {
    long long n = (long long)W * D, sp = 0;
    static i32 *deg = NULL; static long long cap = 0;
    if (cap < n) { free(deg); deg = malloc(sizeof(i32) * n); cap = n; }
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
    for (long long i = 0; i < n; i++) if (!burnt[i] && s[i] >= deg[i]) { burnt[i] = 2; stk[sp++] = (i32)i; }
    while (sp) {
        i32 i = stk[--sp];
        int x = i % W, y = i / W;
        i32 nbr[4]; int k = 0;
        if (x > 0) nbr[k++] = i - 1;
        if (x < W - 1) nbr[k++] = i + 1;
        if (y > 0) nbr[k++] = i - W;
        if (y < D - 1) nbr[k++] = i + W;
        for (int j = 0; j < k; j++) { i32 m = nbr[j]; if (!burnt[m]) { deg[m]--; if (s[m] >= deg[m]) { burnt[m] = 2; stk[sp++] = m; } } }
    }
    long surv = 0;
    for (long long i = 0; i < n; i++) if (!burnt[i]) surv++;
    return surv;
}

// full independent admissibility check: v >= 0, s in [?,3] recomputed from scratch, row D zero
static int check_adm(void) {
    build_s();
    long long n = (long long)W * D;
    for (long long i = 0; i < n; i++) if (v[i] < 0 || s[i] > 3) return 0;
    return 1;
}

typedef struct { long long topplings; int descents; long descent_cells; int c; int ok; int rowD_zero; } Res;

static Res solve(void) {   // v holds the guess (>= 0)
    Res r = {0};
    build_s();
    r.topplings = topple();
    for (;;) {
        long surv = burn();
        if (!surv) break;
        r.descents++; r.descent_cells += surv;
        long long n = (long long)W * D;
        for (long long i = 0; i < n; i++) if (!burnt[i]) v[i] -= 1;
        build_s();
    }
    r.ok = check_adm() && burn() == 0;
    r.rowD_zero = 1;
    for (int x = 0; x < W; x++) if (v[(long)(D - 1) * W + x]) r.rowD_zero = 0;
    r.c = 0;
    for (int y = D; y >= 1 && !r.c; y--) for (int x = 0; x < W; x++) if (v[(long)(y - 1) * W + x]) { r.c = y; break; }
    return r;
}

static void alloc(int Wn, int Dn) {
    W = Wn; D = Dn; long long n = (long long)W * D;
    v = calloc(n, 4); s = malloc(4 * n); stk = malloc(4 * (n + 8)); burnt = malloc(n);
}

static int want_dump(int w) {
    const char *e = getenv("HS_DUMP");
    if (!e) return 0;
    if (!strcmp(e, "all")) return 1;
    char buf[4096]; strncpy(buf, e, 4095); buf[4095] = 0;
    for (char *t = strtok(buf, ","); t; t = strtok(NULL, ",")) if (atoi(t) == w) return 1;
    return 0;
}
static void dump(const char *dir, int c) {
    char fn[1024]; snprintf(fn, sizeof fn, "%s/v%d.bin", dir, W);
    FILE *f = fopen(fn, "wb"); fwrite(v, 4, (size_t)c * W, f); fclose(f);
}
// summary of the cap region: row c pattern (v in {0,1} there): count of ones, first and last x with v != 0
static void summary(FILE *fo, Res r, double sec, const char *mode) {
    int c = r.c; long ones = 0; int xa = 0, xb = 0, mx = 0;
    long cnt1 = 0; int xa1 = 0, xb1 = 0;
    for (int x = 1; x <= W; x++) { i32 a = v[(long)(c - 1) * W + x - 1]; if (a) { ones++; if (!xa) xa = x; xb = x; if (a > mx) mx = a; } }
    if (c > 1) for (int x = 1; x <= W; x++) { i32 a = v[(long)(c - 2) * W + x - 1]; if (a) { cnt1++; if (!xa1) xa1 = x; xb1 = x; } }
    double h = 0.68139706993323; // only for the printed residual
    fprintf(fo, "%d\t%d\t%d\t%.6f\t%ld\t%d\t%d\t%d\t%ld\t%d\t%d\t%lld\t%d\t%ld\t%d\t%.2f\t%s\n", W, c, D, c - h * (W + 1),
            ones, xa, xb, mx, cnt1, xa1, xb1, r.topplings, r.descents, r.descent_cells, r.ok && r.rowD_zero, sec, mode);
    fflush(fo);
}

// centre-column seam record: W c xc v(xc,0) v(xc,1) then runs "dxx:dyy:first:len" of U = B + v (dxx_U = 2 + dxx_v)
static FILE *seamf = NULL;
static void seam(int c) {
    if (!seamf) return;
    int xc = W / 2 + 1;
    #define VV(x, y) ((y) == 0 ? ((x) >= 1 && (x) <= W ? (long)(x) * (W + 1 - (x)) : 0L) : (((x) < 1 || (x) > W || (y) > D) ? 0L : (long)v[(long)((y) - 1) * W + (x) - 1]))
    fprintf(seamf, "%d\t%d\t%d\t%ld\t%ld\t", W, c, xc, VV(xc, 0), VV(xc, 1));
    int pk = 99, pl = 99, first = 0, len = 0;
    for (int y = 1; y <= c + 1; y++) {
        int kx = (int)(2 + VV(xc - 1, y) + VV(xc + 1, y) - 2 * VV(xc, y)), ky = (int)(VV(xc, y - 1) + VV(xc, y + 1) - 2 * VV(xc, y));
        if (y == c + 1) { kx = 99; }
        if (kx == pk && ky == pl) len++;
        else { if (len) fprintf(seamf, "%d:%d:%d:%d ", pk, pl, first, len); pk = kx; pl = ky; first = y; len = 1; }
    }
    fprintf(seamf, "\n"); fflush(seamf);
}

static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }

static void header(FILE *fo) {
    fprintf(fo, "W\tc\tD\tc_minus_hL\trowc_nnz\trowc_x0\trowc_x1\trowc_max\trowc1_nnz\trowc1_x0\trowc1_x1\ttopplings\tdescents\tdescent_cells\tcertified\tsec\tmode\n");
}

// solve for current W with guess in v; if row D not zero, enlarge D (guess copied) and redo
static Res solve_grow(const char *mode, FILE *fo, double t0) {
    for (;;) {
        Res r = solve();
        if (r.rowD_zero && r.c <= D - 2) { summary(fo, r, now() - t0, mode); seam(r.c); return r; }
        // grow: keep v, add rows
        int Dn = D + 16 + D / 8; long long n = (long long)W * Dn;
        i32 *nv = calloc(n, 4); memcpy(nv, v, 4L * W * D);
        free(v); free(s); free(stk); free(burnt);
        D = Dn; v = nv; s = malloc(4 * n); stk = malloc(4 * (n + 8)); burnt = malloc(n);
        fprintf(stderr, "W=%d: grew D to %d\n", W, D);
    }
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: see header\n"); return 1; }
    if (getenv("HS_SEAM")) seamf = fopen(getenv("HS_SEAM"), "a");
    if (!strcmp(argv[1], "scan")) {
        int W1 = atoi(argv[2]), W2 = atoi(argv[3]); double dfac = atof(argv[4]);
        FILE *fo = fopen(argv[5], "a"); const char *dir = argc > 6 ? argv[6] : NULL;
        if (ftell(fo) == 0) header(fo);
        int Dn = (int)(dfac * (W1 + 1)) + 4;
        alloc(W1, Dn);
        const char *mode = "zero";
        if (dir) {   // resume from v<W1-1>.bin (needs its c: file size / 4 / (W1-1))
            char fn[1024]; snprintf(fn, sizeof fn, "%s/v%d.bin", dir, W1 - 1);
            FILE *f = fopen(fn, "rb");
            if (f) {
                fseek(f, 0, SEEK_END); long sz = ftell(f); fseek(f, 0, SEEK_SET);
                int Wp = W1 - 1, cp = (int)(sz / 4 / Wp);
                i32 *p = malloc(sz); if (fread(p, 4, (size_t)cp * Wp, f) != (size_t)cp * Wp) return 3; fclose(f);
                for (int y = 1; y <= cp && y <= D; y++) for (int x = 1; x <= W1; x++) {
                    i32 a = x <= Wp ? p[(long)(y - 1) * Wp + x - 1] : 0, b = x >= 2 ? p[(long)(y - 1) * Wp + x - 2] : 0;
                    v[(long)(y - 1) * W1 + x - 1] = a > b ? a : b;
                }
                free(p); mode = "resume";
            }
        }
        for (int w = W1; w <= W2; w++) {
            double t0 = now();
            Res r = solve_grow(mode, fo, t0);
            if (!(r.ok && r.rowD_zero)) { fprintf(stderr, "W=%d NOT CERTIFIED\n", w); return 2; }
            if (dir && (want_dump(w) || w == W2)) dump(dir, r.c);
            if (dir && w > W1 && !want_dump(w - 1) && w - 1 != W2) { char fn[1024]; snprintf(fn, sizeof fn, "%s/v%d.bin", dir, w - 1); remove(fn); }
            if (dir) dump(dir, r.c);   // checkpoint (removed next step unless wanted)
            if (w == W2) break;
            // monotone guess for w+1
            int Wn = w + 1, Dn2 = (int)(dfac * (Wn + 1)) + 4; if (Dn2 < r.c + 3) Dn2 = r.c + 3;
            long long n = (long long)Wn * Dn2;
            i32 *nv = calloc(n, 4);
            for (int y = 1; y <= r.c && y <= Dn2; y++) for (int x = 1; x <= Wn; x++) {
                i32 a = x <= w ? v[(long)(y - 1) * w + x - 1] : 0, b = x >= 2 ? v[(long)(y - 1) * w + x - 2] : 0;
                nv[(long)(y - 1) * Wn + x - 1] = a > b ? a : b;
            }
            free(v); free(s); free(stk); free(burnt);
            W = Wn; D = Dn2; v = nv; s = malloc(4 * n); stk = malloc(4 * (n + 8)); burnt = malloc(n);
            mode = "mono";
        }
        fclose(fo);
        return 0;
    }
    if (!strcmp(argv[1], "scale")) {
        int Ws = atoi(argv[2]); const char *src = argv[3]; int Wt = atoi(argv[4]); double dfac = atof(argv[5]); int margin = atoi(argv[6]); double rel = atof(argv[7]);
        FILE *fo = fopen(argv[8], "a"); const char *dir = argc > 9 ? argv[9] : NULL;
        if (ftell(fo) == 0) header(fo);
        FILE *f = fopen(src, "rb"); fseek(f, 0, SEEK_END); long sz = ftell(f); fseek(f, 0, SEEK_SET);
        int cs = (int)(sz / 4 / Ws); i32 *p = malloc(sz); if (fread(p, 4, (size_t)cs * Ws, f) != (size_t)cs * Ws) return 3; fclose(f);
        alloc(Wt, (int)(dfac * (Wt + 1)) + 4);
        double k = (double)(Wt + 1) / (Ws + 1);
        for (int y = 1; y <= D; y++) for (int x = 1; x <= W; x++) {
            double X = x / k, Y = y / k;   // source coords (1-based)
            int x0 = (int)floor(X), y0 = (int)floor(Y); double fx = X - x0, fy = Y - y0;
            #define P(a, b) (((a) >= 1 && (a) <= Ws && (b) >= 1 && (b) <= cs) ? (double)p[(long)((b) - 1) * Ws + (a) - 1] : ((b) == 0 && (a) >= 1 && (a) <= Ws ? (double)(a) * (Ws + 1 - (a)) : 0.0))
            double val = (1 - fx) * (1 - fy) * P(x0, y0) + fx * (1 - fy) * P(x0 + 1, y0) + (1 - fx) * fy * P(x0, y0 + 1) + fx * fy * P(x0 + 1, y0 + 1);
            val = val * k * k * (1.0 - rel) - margin;
            v[(long)(y - 1) * W + x - 1] = val > 0 ? (i32)floor(val) : 0;
        }
        double t0 = now();
        Res r = solve_grow("scale", fo, t0);
        if (dir) dump(dir, r.c);
        fclose(fo);
        return (r.ok && r.rowD_zero) ? 0 : 2;
    }
    return 1;
}
