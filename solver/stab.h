// Shared stabilizer for the abelian sandpile on a W x H grid, sink = outer boundary.
// Cells may start negative; they simply wait (legal toppling only at h >= 4).
// Indices are int32, so W*H must be < 2^31.
#pragma once
#include <stdint.h>

static long long stabilize(int32_t *h, int W, int H, int32_t *stack, int32_t *count) {
    long long sp = 0, t = 0, n = (long long)W * H;
    for (long long i = 0; i < n; i++)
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
#undef BUMP
    }
    return t;
}

// Dhar burning test: h stable and nonnegative; returns 1 iff recurrent.
static int burning_test(const int32_t *h, int W, int H, int32_t *stack) {
    long long n = (long long)W * H;
    int32_t *b = (int32_t *)malloc(sizeof(int32_t) * n), *cnt = (int32_t *)calloc(n, sizeof(int32_t));
    for (long long i = 0; i < n; i++) {
        int x = i % W, y = i / W;
        b[i] = h[i] + (x == 0) + (x == W - 1) + (y == 0) + (y == H - 1);
    }
    stabilize(b, W, H, stack, cnt);
    int ok = 1;
    for (long long i = 0; i < n; i++) if (cnt[i] != 1 || b[i] != h[i]) { ok = 0; break; }
    free(b); free(cnt);
    return ok;
}
