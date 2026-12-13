// Jacobi-Kleene iteration of the L29 piece-level system (definition and proofs: PIECES.md sec. 1; Python reference:
// psys.System.solve). Versions come in groups sharing a domain. Files in a directory:
//   meta.txt: n nv ng maxit
//   nb.i32 (4 x n, -1 = sink), R.u8 (n), g.i64 (n), k.i64 (nv)
//   gstart.i64 (ng+1): offsets of the groups' cells in gcells.i32;  gfirst.i64 (ng+1): first version of each group
//   F.i32: for each group, its versions' values on its cells, version-major
// Output: g.out.i64, k.out.i64, it.txt (iterations; -1 if maxit reached)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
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
    int32_t *F = rd(d, "F.i32", 4, npairs);
    int64_t *G = malloc(8 * n), *need = malloc(8 * n);
    long long it;
    for (it = 0; it < maxit; it++) {
        for (long long c = 0; c < n; c++) G[c] = R[c] ? g[c] : INF;
        for (long long q = 0; q < ng; q++) {
            long long nc = gs[q + 1] - gs[q]; const int32_t *cl = gc + gs[q];
            for (long long v = gf[q]; v < gf[q + 1]; v++) {
                const int32_t *Fv = F + foff[q] + (v - gf[q]) * nc; int64_t kv = k[v];
                for (long long j = 0; j < nc; j++) { int64_t x = kv + Fv[j]; if (x < G[cl[j]]) G[cl[j]] = x; }
            }
        }
        long long viol = 0;
        for (long long c = 0; c < n; c++) {
            int64_t s = 0;
            for (int e = 0; e < 4; e++) { int32_t j = nb[e * n + c]; if (j >= 0) s += G[j]; }
            int64_t a = s - 3; int64_t nd = a >= 0 ? (a + 3) / 4 : -((-a) / 4);   // ceil(a / 4)
            need[c] = nd;
            if (nd > G[c]) { viol++; if (R[c] && nd > g[c]) g[c] = nd; }
        }
        if (!viol) break;
        for (long long q = 0; q < ng; q++) {
            long long nc = gs[q + 1] - gs[q]; const int32_t *cl = gc + gs[q];
            for (long long v = gf[q]; v < gf[q + 1]; v++) {
                const int32_t *Fv = F + foff[q] + (v - gf[q]) * nc; int64_t km = k[v];
                for (long long j = 0; j < nc; j++) { int64_t r = need[cl[j]] - Fv[j]; if (r > km) km = r; }
                k[v] = km;
            }
        }
        if (it % 2000 == 0) { fprintf(stderr, "it %lld viol %lld\n", it, viol); }
    }
    wr(d, "g.out.i64", g, 8, n); wr(d, "k.out.i64", k, 8, nv);
    snprintf(p, sizeof p, "%s/it.txt", d); f = fopen(p, "w"); fprintf(f, "%lld\n", it < maxit ? it : -1); fclose(f);
    return 0;
}
