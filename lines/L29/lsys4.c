// Event-driven schedule for the monotone piece system (PIECES.md sec. 1, Theorem 4). A worklist of cells; at a cell
// whose need exceeds G, every unknown covering it is raised to need (free value and every version of its group:
// k_v <- max(k_v, need - F_v(c))). These are Theorem 4's safe updates, so the end point is the same least fixed point.
// Hybrid (lsys4): bulk passes (free-cell worklist to equilibrium, then all versions raised to their domain's max need
// deficit, then VG recomputed) while more than SWITCH cells violate; then the event-driven tail.
// Requires every cell to lie in at most one group (true for continuum-piece domains, possibly split in blocks).
// Files as lsys.c (F.i32 is memory-mapped). Output also as lsys.c; it.txt = "pops raises".
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <unistd.h>
#define INF ((int64_t)1 << 60)
static void *rd(const char *dir, const char *nm, size_t sz, size_t cnt) {
    char p[4096]; snprintf(p, sizeof p, "%s/%s", dir, nm);
    FILE *f = fopen(p, "rb"); if (!f) { fprintf(stderr, "open %s\n", p); exit(1); }
    void *b = malloc(sz * (cnt ? cnt : 1));
    if (cnt && fread(b, sz, cnt, f) != cnt) { fprintf(stderr, "short %s\n", p); exit(1); }
    fclose(f); return b;
}
static void wr(const char *dir, const char *nm, const void *b, size_t sz, size_t cnt) {
    char p[4096]; snprintf(p, sizeof p, "%s/%s", dir, nm);
    FILE *f = fopen(p, "wb"); fwrite(b, sz, cnt, f); fclose(f);
}
static inline int64_t ceil4(int64_t a) { return a >= 0 ? (a + 3) / 4 : -((-a) / 4); }
static long long n; static int32_t *wl; static uint8_t *inq; static long long head, tail, cnt;
static inline void push(int32_t c) { if (!inq[c]) { inq[c] = 1; wl[tail] = c; tail = tail + 1 == n + 1 ? 0 : tail + 1; cnt++; } }
int main(int argc, char **argv) {
    const char *d = argv[1];
    char p[4096]; snprintf(p, sizeof p, "%s/meta.txt", d);
    FILE *f = fopen(p, "r"); long long nv, ng, maxit;
    if (fscanf(f, "%lld %lld %lld %lld", &n, &nv, &ng, &maxit) != 4) return 1; fclose(f);
    int32_t *nb = rd(d, "nb.i32", 4, 4 * n); uint8_t *R = rd(d, "R.u8", 1, n);
    int64_t *g = rd(d, "g.i64", 8, n), *k = rd(d, "k.i64", 8, nv);
    int64_t *gs = rd(d, "gstart.i64", 8, ng + 1), *gf = rd(d, "gfirst.i64", 8, ng + 1);
    int32_t *gc = rd(d, "gcells.i32", 4, gs[ng]);
    long long npairs = 0; int64_t *foff = malloc(8 * (ng + 1));
    for (long long q = 0; q < ng; q++) { foff[q] = npairs; npairs += (gf[q + 1] - gf[q]) * (gs[q + 1] - gs[q]); }
    snprintf(p, sizeof p, "%s/F.i32", d);
    int fd = open(p, O_RDONLY); const int32_t *F = npairs ? mmap(NULL, 4 * npairs, PROT_READ, MAP_PRIVATE, fd, 0) : NULL;
    int32_t *cg = malloc(4 * n), *cpos = malloc(4 * n);
    for (long long c = 0; c < n; c++) cg[c] = -1;
    for (long long q = 0; q < ng; q++) for (long long j = gs[q]; j < gs[q + 1]; j++) {
        int32_t c = gc[j]; if (cg[c] >= 0) { fprintf(stderr, "cell %d in two groups\n", c); return 3; }
        cg[c] = (int32_t)q; cpos[c] = (int32_t)(j - gs[q]);
    }
    int64_t *VG = malloc(8 * n), *G = malloc(8 * n); int32_t *am = malloc(4 * n);
    for (long long c = 0; c < n; c++) {
        VG[c] = INF; am[c] = -1;
        int32_t q = cg[c];
        if (q >= 0) {
            long long nc = gs[q + 1] - gs[q];
            for (long long v = gf[q]; v < gf[q + 1]; v++) {
                int64_t x = k[v] + F[foff[q] + (v - gf[q]) * nc + cpos[c]];
                if (x < VG[c]) { VG[c] = x; am[c] = (int32_t)v; }
            }
        }
        G[c] = (R[c] && g[c] < VG[c]) ? g[c] : VG[c];
    }
    wl = malloc(4 * (n + 1)); inq = calloc(n, 1); head = tail = cnt = 0;
    long long SWITCH = getenv("L29_SWITCH") ? atoll(getenv("L29_SWITCH")) : 2000, passes = 0;
    int64_t *need = malloc(8 * n);
    for (;;) {
        // free cells to equilibrium against fixed versions
        for (long long c = 0; c < n; c++) if (R[c]) push((int32_t)c);
        while (cnt) {
            int32_t c = wl[head]; head = head + 1 == n + 1 ? 0 : head + 1; cnt--; inq[c] = 0;
            int64_t s = 0; for (int e = 0; e < 4; e++) { int32_t j = nb[e * n + c]; if (j >= 0) s += G[j]; }
            int64_t nd = ceil4(s - 3);
            if (nd > g[c]) {
                g[c] = nd;
                int64_t ng2 = g[c] < VG[c] ? g[c] : VG[c];
                if (ng2 != G[c]) { G[c] = ng2; for (int e = 0; e < 4; e++) { int32_t jj = nb[e * n + c]; if (jj >= 0 && R[jj]) push(jj); } }
            }
        }
        long long viol = 0;
        for (long long c = 0; c < n; c++) {
            int64_t s = 0; for (int e = 0; e < 4; e++) { int32_t j = nb[e * n + c]; if (j >= 0) s += G[j]; }
            need[c] = ceil4(s - 3); if (need[c] > G[c]) viol++;
        }
        passes++;
        fprintf(stderr, "bulk pass %lld: violations %lld\n", passes, viol);
        if (viol <= SWITCH) break;
        for (long long q = 0; q < ng; q++) {
            long long nc = gs[q + 1] - gs[q]; const int32_t *cl = gc + gs[q];
            for (long long v = gf[q]; v < gf[q + 1]; v++) {
                const int32_t *Fv = F + foff[q] + (v - gf[q]) * nc; int64_t km = k[v];
                for (long long j = 0; j < nc; j++) { int64_t r = need[cl[j]] - Fv[j]; if (r > km) km = r; }
                k[v] = km;
            }
        }
        for (long long c = 0; c < n; c++) { VG[c] = INF; am[c] = -1; }
        for (long long q = 0; q < ng; q++) {
            long long nc = gs[q + 1] - gs[q]; const int32_t *cl = gc + gs[q];
            for (long long v = gf[q]; v < gf[q + 1]; v++) {
                const int32_t *Fv = F + foff[q] + (v - gf[q]) * nc; int64_t kv = k[v];
                for (long long j = 0; j < nc; j++) { int64_t x = kv + Fv[j]; if (x < VG[cl[j]]) { VG[cl[j]] = x; am[cl[j]] = (int32_t)v; } }
            }
        }
        for (long long c = 0; c < n; c++) G[c] = (R[c] && g[c] < VG[c]) ? g[c] : VG[c];
    }
    free(need);
    for (long long c = 0; c < n; c++) push((int32_t)c);
    long long pops = 0, raises = 0;
    int64_t *raised = malloc(8 * (nv ? nv : 1)); long long nr; uint8_t *rflag = calloc(nv ? nv : 1, 1);
    while (cnt) {
        int32_t c = wl[head]; head = head + 1 == n + 1 ? 0 : head + 1; cnt--; inq[c] = 0; pops++;
        int64_t s = 0; for (int e = 0; e < 4; e++) { int32_t j = nb[e * n + c]; if (j >= 0) s += G[j]; }
        int64_t nd = ceil4(s - 3);
        if (nd <= G[c]) continue;
        if (R[c] && g[c] < nd) g[c] = nd;
        int32_t q = cg[c];
        if (q >= 0) {
            long long nc = gs[q + 1] - gs[q]; nr = 0;
            for (long long v = gf[q]; v < gf[q + 1]; v++) {
                int64_t fv = F[foff[q] + (v - gf[q]) * nc + cpos[c]];
                if (k[v] + fv < nd) { k[v] = nd - fv; raised[nr++] = v; rflag[v] = 1; raises++; }
            }
            if (nr) {
                // recompute VG where a raised version was the argmin
                for (long long j = 0; j < nc; j++) {
                    int32_t cc = gc[gs[q] + j]; int32_t a = am[cc];
                    if (a < 0 || !rflag[a]) continue;
                    int64_t m = INF; int32_t am2 = -1;
                    for (long long v = gf[q]; v < gf[q + 1]; v++) { int64_t x = k[v] + F[foff[q] + (v - gf[q]) * nc + j]; if (x < m) { m = x; am2 = (int32_t)v; } }
                    VG[cc] = m; am[cc] = am2;
                    int64_t ng2 = (R[cc] && g[cc] < m) ? g[cc] : m;
                    if (ng2 != G[cc]) { G[cc] = ng2; for (int e = 0; e < 4; e++) { int32_t jj = nb[e * n + cc]; if (jj >= 0) push(jj); } }
                }
                for (long long t = 0; t < nr; t++) rflag[raised[t]] = 0;
            }
        }
        int64_t ng2 = (R[c] && g[c] < VG[c]) ? g[c] : VG[c];
        if (ng2 != G[c]) { G[c] = ng2; for (int e = 0; e < 4; e++) { int32_t jj = nb[e * n + c]; if (jj >= 0) push(jj); } }
        if ((pops & ((1LL << 28) - 1)) == 0) fprintf(stderr, "pops %lld raises %lld queue %lld\n", pops, raises, cnt);
    }
    wr(d, "g.out.i64", g, 8, n); wr(d, "k.out.i64", k, 8, nv);
    snprintf(p, sizeof p, "%s/it.txt", d); f = fopen(p, "w"); fprintf(f, "%lld %lld %lld\n", pops, raises, passes); fclose(f);
    return 0;
}
