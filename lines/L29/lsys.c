// Jacobi-Kleene iteration of the L29 piece-level system (see pieces.py for the definition and the proofs in
// PIECES.md sec. 1). Input/output via raw files in a directory:
//   meta.txt: n nv npairs maxit
//   nb.i32 (4 x n, -1 = sink), R.u8 (n), g.i64 (n), k.i64 (nv), vstart.i64 (nv+1), pc.i32 (npairs), pf.i64 (npairs)
//   cover.i64 (n+1) and cpair.i32 (npairs): CSR of pairs by cell (pair indices)
// Output: g.out.i64, k.out.i64, it.txt (iterations; -1 if maxit reached)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define INF ((int64_t)1 << 60)
static void *rd(const char *dir, const char *nm, size_t sz, size_t cnt) {
    char p[4096]; snprintf(p, sizeof p, "%s/%s", dir, nm);
    FILE *f = fopen(p, "rb"); if (!f) { fprintf(stderr, "open %s\n", p); exit(1); }
    void *b = malloc(sz * (cnt ? cnt : 1));
    if (fread(b, sz, cnt, f) != cnt) { fprintf(stderr, "short %s\n", p); exit(1); }
    fclose(f); return b;
}
static void wr(const char *dir, const char *nm, const void *b, size_t sz, size_t cnt) {
    char p[4096]; snprintf(p, sizeof p, "%s/%s", dir, nm);
    FILE *f = fopen(p, "wb"); fwrite(b, sz, cnt, f); fclose(f);
}
int main(int argc, char **argv) {
    const char *d = argv[1];
    char p[4096]; snprintf(p, sizeof p, "%s/meta.txt", d);
    FILE *f = fopen(p, "r"); long long n, nv, np, maxit;
    if (fscanf(f, "%lld %lld %lld %lld", &n, &nv, &np, &maxit) != 4) return 1; fclose(f);
    int32_t *nb = rd(d, "nb.i32", 4, 4 * n); uint8_t *R = rd(d, "R.u8", 1, n);
    int64_t *g = rd(d, "g.i64", 8, n), *k = rd(d, "k.i64", 8, nv), *vs = rd(d, "vstart.i64", 8, nv + 1);
    int32_t *pc = rd(d, "pc.i32", 4, np); int64_t *pf = rd(d, "pf.i64", 8, np);
    int64_t *cov = rd(d, "cover.i64", 8, n + 1); int32_t *cp = rd(d, "cpair.i32", 4, np);
    int32_t *pv = malloc(4 * (np ? np : 1));
    for (long long v = 0; v < nv; v++) for (long long t = vs[v]; t < vs[v + 1]; t++) pv[t] = (int32_t)v;
    int64_t *G = malloc(8 * n), *need = malloc(8 * n);
    long long it;
    for (it = 0; it < maxit; it++) {
        for (long long c = 0; c < n; c++) {
            int64_t m = R[c] ? g[c] : INF;
            for (long long t = cov[c]; t < cov[c + 1]; t++) { int32_t q = cp[t]; int64_t v = k[pv[q]] + pf[q]; if (v < m) m = v; }
            G[c] = m;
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
        for (long long v = 0; v < nv; v++) {
            int64_t km = k[v];
            for (long long t = vs[v]; t < vs[v + 1]; t++) { int64_t r = need[pc[t]] - pf[t]; if (r > km) km = r; }
            k[v] = km;
        }
        if (it % 2000 == 0) { fprintf(stderr, "it %lld viol %lld\n", it, viol); }
    }
    wr(d, "g.out.i64", g, 8, n); wr(d, "k.out.i64", k, 8, nv);
    snprintf(p, sizeof p, "%s/it.txt", d); f = fopen(p, "w"); fprintf(f, "%lld\n", it < maxit ? it : -1); fclose(f);
    return 0;
}
