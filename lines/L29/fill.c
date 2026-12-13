// Least admissible fill of a region with fixed outside values (worklist Kleene from a lower bound).
// Files in dir: meta.txt (H W), G.i64 (H x W, start values; must be <= the least fill on the region and equal to the
// fixed values outside), M.u8 (1 = region cell; region cells never touch the array border).
// Output: G.out.i64, it.txt (number of raises).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static inline int64_t ceil4(int64_t a) { return a >= 0 ? (a + 3) / 4 : -((-a) / 4); }
int main(int argc, char **argv) {
    char p[4096]; const char *d = argv[1]; long long H, W;
    snprintf(p, sizeof p, "%s/meta.txt", d); FILE *f = fopen(p, "r"); if (fscanf(f, "%lld %lld", &H, &W) != 2) return 1; fclose(f);
    long long n = H * W; int64_t *G = malloc(8 * n); uint8_t *M = malloc(n);
    snprintf(p, sizeof p, "%s/G.i64", d); f = fopen(p, "rb"); if (fread(G, 8, n, f) != (size_t)n) return 1; fclose(f);
    snprintf(p, sizeof p, "%s/M.u8", d); f = fopen(p, "rb"); if (fread(M, 1, n, f) != (size_t)n) return 1; fclose(f);
    int32_t *q = malloc(4 * (n + 1)); uint8_t *inq = calloc(n, 1); long long h = 0, t = 0, cnt = 0, raises = 0;
    for (long long c = 0; c < n; c++) if (M[c]) { q[t++] = (int32_t)c; inq[c] = 1; cnt++; }
    while (cnt) {
        int32_t c = q[h]; h = h + 1 == n + 1 ? 0 : h + 1; cnt--; inq[c] = 0;
        int64_t s = G[c - 1] + G[c + 1] + G[c - W] + G[c + W];
        int64_t nd = ceil4(s - 3);
        if (nd > G[c]) {
            G[c] = nd; raises++;
            int32_t nb[4] = {c - 1, c + 1, (int32_t)(c - W), (int32_t)(c + W)};
            for (int e = 0; e < 4; e++) { int32_t j = nb[e]; if (M[j] && !inq[j]) { inq[j] = 1; q[t] = j; t = t + 1 == n + 1 ? 0 : t + 1; cnt++; } }
        }
    }
    snprintf(p, sizeof p, "%s/G.out.i64", d); f = fopen(p, "wb"); fwrite(G, 8, n, f); fclose(f);
    snprintf(p, sizeof p, "%s/it.txt", d); f = fopen(p, "w"); fprintf(f, "%lld\n", raises); fclose(f);
    return 0;
}
