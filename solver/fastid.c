// Fast sandpile identity from a potential guess.
// Input: integer guess U0 (int64, row-major H x W, U <= 0 convention, U0 <= U_e pointwise).
// h = Laplacian(U0) (sink = 0) is in the class of 0; stabilize legally (negative cells wait).
// By least action, if U0 <= U_e the result is exactly e. Whatever the guess, the output is
// VERIFIED as the identity iff it is stable, nonnegative and passes Dhar's burning test,
// because each class has exactly one recurrent configuration.
// usage: fastid W H U0.int64 out.raw      exit 0 = verified identity, 2 = guess overshot
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "stab.h"

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: %s W H U0.int64 out.raw\n", argv[0]); return 1; }
    int W = atoi(argv[1]), H = atoi(argv[2]);
    long long n = (long long)W * H;
    if (n >= (1LL << 31)) { fprintf(stderr, "grid too large for int32 indices\n"); return 1; }
    int64_t *U = malloc(sizeof(int64_t) * n);
    FILE *fp = fopen(argv[3], "rb");
    if (!fp || fread(U, sizeof(int64_t), n, fp) != (size_t)n) { fprintf(stderr, "bad U0 file\n"); return 1; }
    fclose(fp);
    int32_t *h = malloc(sizeof(int32_t) * n), *stack = malloc(sizeof(int32_t) * (n + 8));
    long long neg0 = 0;
    for (long long i = 0; i < n; i++) {
        int x = i % W, y = i / W;
        int64_t s = -4 * U[i];
        if (x > 0) s += U[i - 1];
        if (x < W - 1) s += U[i + 1];
        if (y > 0) s += U[i - W];
        if (y < H - 1) s += U[i + W];
        h[i] = (int32_t)s;
        if (s < 0) neg0++;
    }
    free(U);
    long long t = stabilize(h, W, H, stack, NULL);
    int32_t mn = h[0], mx = h[0];
    for (long long i = 0; i < n; i++) { if (h[i] < mn) mn = h[i]; if (h[i] > mx) mx = h[i]; }
    int ok_range = (mn >= 0 && mx <= 3);
    int burn_ok = ok_range ? burning_test(h, W, H, stack) : 0;
    if (ok_range) {
        uint8_t *out = malloc(n);
        for (long long i = 0; i < n; i++) out[i] = (uint8_t)h[i];
        fp = fopen(argv[4], "wb"); fwrite(out, 1, n, fp); fclose(fp); free(out);
    }
    printf("%dx%d: start had %lld negative cells; %lld topplings; final range [%d,%d]; burning test %s => %s\n",
           W, H, neg0, t, mn, mx, burn_ok ? "PASS" : "FAIL",
           (ok_range && burn_ok) ? "VERIFIED IDENTITY" : "NOT the identity (guess overshot)");
    return (ok_range && burn_ok) ? 0 : 2;
}
