// Recurrence certificate for a candidate lower bound o (Lemma C, grid form; PIECES.md sec. 3g):
// o is recurrent iff Dhar burning on e = Lap o (sink = 0, every value of e allowed) burns every cell, where a cell burns
// when e(p) >= its number of unburnt neighbours. A recurrent o with o <= 0 on the sink satisfies o <= U*.
// Files in dir: meta.txt (n), nb.i32 (4 x n, -1 = sink; mirror cells may repeat a neighbour), G.i64 (n).
// Output: burn.txt: "unburnt_cells min_e max_e rounds lowered"; with argv[2] = "repair", repeat {lower o by 1 on the
// unburnt set} until every cell burns (each round keeps o a candidate; the end point is recurrent, hence <= U*), and
// write the repaired o to G.out.i64.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv) {
    const char *d = argv[1]; char p[4096];
    snprintf(p, sizeof p, "%s/meta.txt", d); FILE *f = fopen(p, "r"); long long n; if (fscanf(f, "%lld", &n) != 1) return 1; fclose(f);
    int32_t *nb = malloc(16 * n); int64_t *G = malloc(8 * n);
    snprintf(p, sizeof p, "%s/nb.i32", d); f = fopen(p, "rb"); if (fread(nb, 4, 4 * n, f) != (size_t)(4 * n)) return 1; fclose(f);
    snprintf(p, sizeof p, "%s/G.i64", d); f = fopen(p, "rb"); if (fread(G, 8, n, f) != (size_t)n) return 1; fclose(f);
    int repair = argc > 2 && argv[2][0] == 'r';
    int64_t *e = malloc(8 * n); int32_t *un = malloc(4 * n); uint8_t *burnt = calloc(n, 1); int32_t *q = malloc(4 * n);
    int64_t mn = INT64_MAX, mx = INT64_MIN; long long rounds = 0, lowered = 0, unb = 0;
    for (;;) {
    mn = INT64_MAX; mx = INT64_MIN;
    for (long long c = 0; c < n; c++) {
        int64_t s = 0; for (int k = 0; k < 4; k++) { int32_t j = nb[k * n + c]; if (j >= 0) s += G[j]; }
        e[c] = s - 4 * G[c]; if (e[c] < mn) mn = e[c]; if (e[c] > mx) mx = e[c]; burnt[c] = 0;
    }
    long long qh = 0, qt = 0;
    for (long long c = 0; c < n; c++) {
        int u = 0; for (int k = 0; k < 4; k++) if (nb[k * n + c] >= 0) u++;
        un[c] = u;
        if (e[c] >= u) { burnt[c] = 1; q[qt++] = (int32_t)c; }
    }
    while (qh < qt) {
        int32_t c = q[qh++];
        for (int k = 0; k < 4; k++) {
            int32_t j = nb[k * n + c]; if (j < 0 || burnt[j]) continue;
            int dup = 0; for (int k2 = 0; k2 < k; k2++) if (nb[k2 * n + c] == j) dup = 1;
            if (dup) continue;
            for (int k2 = 0; k2 < 4; k2++) if (nb[k2 * n + j] == c) un[j]--;
            if (e[j] >= un[j]) { burnt[j] = 1; q[qt++] = j; }
        }
    }
    unb = n - qt;
    if (!repair || unb == 0) break;
    for (long long c = 0; c < n; c++) if (!burnt[c]) G[c]--;
    rounds++; lowered += unb;
    if (rounds % 1000 == 0) fprintf(stderr, "repair round %lld unburnt %lld\n", rounds, unb);
    }
    if (repair) { snprintf(p, sizeof p, "%s/G.out.i64", d); f = fopen(p, "wb"); fwrite(G, 8, n, f); fclose(f); }
    snprintf(p, sizeof p, "%s/burn.txt", d); f = fopen(p, "w"); fprintf(f, "%lld %lld %lld %lld %lld\n", unb, (long long)mn, (long long)mx, rounds, lowered); fclose(f);
    return 0;
}
