// R23 (referee_24) patched copy of lines/L29/peel.c: neighbour multiplicity fix. Original header:
// Peel an admissible G >= U* down to U* (grid form of L16's Lemma P): repeat { Dhar burning on e = Lap G, cells burn
// when e(p) >= #unburnt neighbours (sink = burnt); the survivors A form the largest set with G - 1_A admissible;
// G -= 1_A } until every cell burns. Then G = U* [proved: PIECES.md sec. 1, Lemma 7].
// Files in dir: meta.txt (n), nb.i32 (4 x n, -1 = sink), G.i64 (n). Output: G.out.i64, peel.txt (rounds, total lowered).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv) {
    const char *d = argv[1]; char p[4096];
    snprintf(p, sizeof p, "%s/meta.txt", d); FILE *f = fopen(p, "r"); long long n; if (fscanf(f, "%lld", &n) != 1) return 1; fclose(f);
    int32_t *nb = malloc(16 * n); int64_t *G = malloc(8 * n);
    snprintf(p, sizeof p, "%s/nb.i32", d); f = fopen(p, "rb"); if (fread(nb, 4, 4 * n, f) != (size_t)(4 * n)) return 1; fclose(f);
    snprintf(p, sizeof p, "%s/G.i64", d); f = fopen(p, "rb"); if (fread(G, 8, n, f) != (size_t)n) return 1; fclose(f);
    int64_t *e = malloc(8 * n); int32_t *un = malloc(4 * n); uint8_t *burnt = malloc(n); int32_t *q = malloc(4 * n);
    long long rounds = 0, lowered = 0;
    for (;;) {
        for (long long c = 0; c < n; c++) {
            int64_t s = 0; for (int k = 0; k < 4; k++) { int32_t j = nb[k * n + c]; if (j >= 0) s += G[j]; }
            e[c] = s - 4 * G[c];
            if (e[c] > 3) { fprintf(stderr, "not admissible at %lld (e = %lld)\n", c, (long long)e[c]); return 2; }
        }
        long long qh = 0, qt = 0;
        for (long long c = 0; c < n; c++) {
            burnt[c] = 0; int u = 0; for (int k = 0; k < 4; k++) if (nb[k * n + c] >= 0) u++;
            un[c] = u;
            if (e[c] >= u) { burnt[c] = 1; q[qt++] = (int32_t)c; }
        }
        while (qh < qt) {
            int32_t c = q[qh++];
            for (int k = 0; k < 4; k++) {
                int32_t j = nb[k * n + c]; if (j < 0 || burnt[j]) continue;
                // R23 fix: decrement by the multiplicity of c in j's neighbour list (mirror cells on odd quarters);
                // skip a repeated j in c's own list so j is handled once
                int dup = 0; for (int k2 = 0; k2 < k; k2++) if (nb[k2 * n + c] == j) dup = 1;
                if (dup) continue;
                for (int k2 = 0; k2 < 4; k2++) if (nb[k2 * n + j] == c) un[j]--;
                if (e[j] >= un[j]) { burnt[j] = 1; q[qt++] = j; }
            }
        }
        long long a = n - qt;
        if (a == 0) break;
        for (long long c = 0; c < n; c++) if (!burnt[c]) G[c]--;
        rounds++; lowered += a;
    }
    snprintf(p, sizeof p, "%s/G.out.i64", d); f = fopen(p, "wb"); fwrite(G, 8, n, f); fclose(f);
    snprintf(p, sizeof p, "%s/peel.txt", d); f = fopen(p, "w"); fprintf(f, "%lld %lld\n", rounds, lowered); fclose(f);
    return 0;
}
