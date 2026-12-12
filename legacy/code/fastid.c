// Fast sandpile identity: start from zeta = Laplacian(U0) for an integer guess U0 <= U_e,
// stabilize by legal toppling (negative cells allowed), then verify the result rigorously:
// stable, nonnegative, and recurrent by Dhar's burning test. Since zeta is in the class of 0
// and each class has exactly one recurrent configuration, a passing result IS the identity.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static long long stabilize(int32_t *h, int W, int H, int32_t *stack, int32_t *count) {
    long long sp = 0, t = 0;
    for (long long i = 0; i < (long long)W * H; i++)
        if (h[i] >= 4) stack[sp++] = (int32_t)i;
    while (sp) {
        int32_t i = stack[--sp];
        int32_t v = h[i];
        if (v < 4) continue;
        int32_t q = v >> 2;
        h[i] = v & 3;
        t += q;
        if (count) count[i] += q;
        int x = i % W, y = i / W;
#define BUMP(j) { int32_t o = h[j]; h[j] = o + q; if (o < 4 && o + q >= 4) stack[sp++] = (j); }
        if (x > 0) BUMP(i - 1);
        if (x < W - 1) BUMP(i + 1);
        if (y > 0) BUMP(i - W);
        if (y < H - 1) BUMP(i + W);
    }
    return t;
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: %s W H U0.int64 out.raw\n", argv[0]); return 1; }
    int W = atoi(argv[1]), H = atoi(argv[2]);
    long long n = (long long)W * H;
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

    // Burning test: add one grain per sink edge; recurrent iff every site topples exactly once
    // and the configuration returns to itself.
    int burn_ok = 0;
    if (ok_range) {
        int32_t *b = malloc(sizeof(int32_t) * n), *cnt = calloc(n, sizeof(int32_t));
        for (long long i = 0; i < n; i++) {
            int x = i % W, y = i / W;
            b[i] = h[i] + (x == 0) + (x == W - 1) + (y == 0) + (y == H - 1);
        }
        stabilize(b, W, H, stack, cnt);
        burn_ok = 1;
        for (long long i = 0; i < n; i++) if (cnt[i] != 1 || b[i] != h[i]) { burn_ok = 0; break; }
        free(b); free(cnt);
    }

    if (ok_range) {
        uint8_t *out = malloc(n);
        for (long long i = 0; i < n; i++) out[i] = (uint8_t)h[i];
        fp = fopen(argv[4], "wb"); fwrite(out, 1, n, fp); fclose(fp);
    }
    printf("%dx%d: start had %lld negative cells; %lld topplings; final range [%d,%d]; burning test %s => %s\n",
           W, H, neg0, t, mn, mx, burn_ok ? "PASS" : "FAIL",
           (ok_range && burn_ok) ? "VERIFIED IDENTITY" : "NOT the identity (guess overshot)");
    return (ok_range && burn_ok) ? 0 : 2;
}
