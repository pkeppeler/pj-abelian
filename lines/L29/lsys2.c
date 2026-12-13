// Faster schedule for the same monotone system (PIECES.md sec. 1): outer passes update the version constants
// (k_v <- max(k_v, max_{D_v} (need - F_v))), and between them the free cells are relaxed to equilibrium by a worklist
// (g_p <- max(g_p, need(p))). Every update is one of Theorem 4's safe updates, so the result is the same least
// fixed point theta* (any order of safe updates converges to it from below).
// Files as lsys.c. F.i32 may be large: it is memory-mapped.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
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
int main(int argc, char **argv) {
    const char *d = argv[1];
    char p[4096]; snprintf(p, sizeof p, "%s/meta.txt", d);
    FILE *f = fopen(p, "r"); long long n, nv, ng, maxit;
    if (fscanf(f, "%lld %lld %lld %lld", &n, &nv, &ng, &maxit) != 4) return 1; fclose(f);
    int32_t *nb = rd(d, "nb.i32", 4, 4 * n); uint8_t *R = rd(d, "R.u8", 1, n);
    int64_t *g = rd(d, "g.i64", 8, n), *k = rd(d, "k.i64", 8, nv);
    int64_t *gs = rd(d, "gstart.i64", 8, ng + 1), *gf = rd(d, "gfirst.i64", 8, ng + 1);
    int32_t *gc = rd(d, "gcells.i32", 4, gs[ng]);
    long long npairs = 0; int64_t *foff = malloc(8 * (ng + 1));
    for (long long q = 0; q < ng; q++) { foff[q] = npairs; npairs += (gf[q + 1] - gf[q]) * (gs[q + 1] - gs[q]); }
    snprintf(p, sizeof p, "%s/F.i32", d);
    int fd = open(p, O_RDONLY); const int32_t *F = npairs ? mmap(NULL, 4 * npairs, PROT_READ, MAP_PRIVATE, fd, 0) : NULL;
    int64_t *VG = malloc(8 * n), *G = malloc(8 * n), *need = malloc(8 * n);
    int32_t *wl = malloc(4 * (n + 1)); uint8_t *inq = calloc(n, 1);
    long long outer, inner_total = 0;
    for (outer = 0; outer < maxit; outer++) {
        for (long long c = 0; c < n; c++) VG[c] = INF;
        for (long long q = 0; q < ng; q++) {
            long long nc = gs[q + 1] - gs[q]; const int32_t *cl = gc + gs[q];
            for (long long v = gf[q]; v < gf[q + 1]; v++) {
                const int32_t *Fv = F + foff[q] + (v - gf[q]) * nc; int64_t kv = k[v];
                for (long long j = 0; j < nc; j++) { int64_t x = kv + Fv[j]; if (x < VG[cl[j]]) VG[cl[j]] = x; }
            }
        }
        for (long long c = 0; c < n; c++) G[c] = (R[c] && g[c] < VG[c]) ? g[c] : VG[c];
        // inner: free-cell worklist (circular queue)
        long long head = 0, tail = 0, cnt = 0;
        for (long long c = 0; c < n; c++) if (R[c]) { wl[tail] = (int32_t)c; tail = (tail + 1) % (n + 1); inq[c] = 1; cnt++; }
        while (cnt) {
            int32_t c = wl[head]; head = (head + 1) % (n + 1); cnt--; inq[c] = 0;
            int64_t s = 0; for (int e = 0; e < 4; e++) { int32_t j = nb[e * n + c]; if (j >= 0) s += G[j]; }
            int64_t nd = ceil4(s - 3);
            if (nd > g[c]) {
                g[c] = nd; inner_total++;
                int64_t ng2 = g[c] < VG[c] ? g[c] : VG[c];
                if (ng2 != G[c]) {
                    G[c] = ng2;
                    for (int e = 0; e < 4; e++) { int32_t j = nb[e * n + c]; if (j >= 0 && R[j] && !inq[j]) { wl[tail] = j; tail = (tail + 1) % (n + 1); inq[j] = 1; cnt++; } }
                }
            }
        }
        long long viol = 0;
        for (long long c = 0; c < n; c++) {
            int64_t s = 0; for (int e = 0; e < 4; e++) { int32_t j = nb[e * n + c]; if (j >= 0) s += G[j]; }
            need[c] = ceil4(s - 3);
            if (need[c] > G[c]) viol++;
        }
        if (!viol) break;
        long long raised = 0;
        for (long long q = 0; q < ng; q++) {
            long long nc = gs[q + 1] - gs[q]; const int32_t *cl = gc + gs[q];
            for (long long v = gf[q]; v < gf[q + 1]; v++) {
                const int32_t *Fv = F + foff[q] + (v - gf[q]) * nc; int64_t km = k[v];
                for (long long j = 0; j < nc; j++) { int64_t r = need[cl[j]] - Fv[j]; if (r > km) km = r; }
                if (km > k[v]) { k[v] = km; raised++; }
            }
        }
        fprintf(stderr, "outer %lld: violations %lld, versions raised %lld, free updates so far %lld\n", outer, viol, raised, inner_total);
    }
    wr(d, "g.out.i64", g, 8, n); wr(d, "k.out.i64", k, 8, nv);
    snprintf(p, sizeof p, "%s/it.txt", d); f = fopen(p, "w"); fprintf(f, "%lld %lld\n", outer < maxit ? outer : -1, inner_total); fclose(f);
    return 0;
}
