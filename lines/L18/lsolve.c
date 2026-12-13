/* Local least-action solve (line L18).
   Given a rectangle of int64 values V (row-major, H x W) and a mask M (1 = free cell, 0 = fixed boundary value),
   compute the least integer function V* on the free cells with  Lap V*(x) <= 3  (4-neighbour Laplacian; fixed cells
   keep their values), starting from V0 <= V* (the caller supplies a lower bound, e.g. floor of the Poisson solution
   with Lap = 3). Monotone iteration V <- max(V, ceil((sum of neighbours - 3)/4)) with a FIFO worklist; it stays
   <= V* (monotonicity) and stops at a fixed point, which is then the least solution.
   Free cells must not touch the rectangle border.
   I/O: stdin: H W, then H*W int64 (V0), then H*W uint8 (M); stdout: H*W int64 (V*). Binary, native endian. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

static int64_t cdiv4(int64_t a) { /* ceil(a/4) */
    int64_t q = a / 4; if (q * 4 < a) q++; return q;
}

int main(void) {
    int32_t hw[2];
    if (fread(hw, 4, 2, stdin) != 2) return 1;
    int H = hw[0], W = hw[1]; size_t n = (size_t)H * W;
    int64_t *V = malloc(n * 8); uint8_t *M = malloc(n); uint8_t *inq = calloc(n, 1);
    int32_t *q = malloc((n + 1) * 4);
    if (fread(V, 8, n, stdin) != n || fread(M, 1, n, stdin) != n) return 2;
    size_t head = 0, tail = 0, cnt = 0;
    for (size_t i = 0; i < n; i++) if (M[i]) {
        int r = i / W, c = i % W;
        if (r == 0 || c == 0 || r == H - 1 || c == W - 1) { fprintf(stderr, "free cell on border\n"); return 3; }
        q[tail++] = i; inq[i] = 1; cnt++;
    }
    size_t cap = n + 1; long long updates = 0;
    while (cnt) {
        int32_t i = q[head]; head = (head + 1) % cap; cnt--; inq[i] = 0;
        int64_t s = V[i - 1] + V[i + 1] + V[i - W] + V[i + W];
        int64_t need = cdiv4(s - 3);
        if (need > V[i]) {
            V[i] = need; updates++;
            int32_t nb[4] = {i - 1, i + 1, i - W, i + W};
            for (int k = 0; k < 4; k++) {
                int32_t j = nb[k];
                if (M[j] && !inq[j]) { q[tail] = j; tail = (tail + 1) % cap; inq[j] = 1; cnt++; }
            }
        }
    }
    fwrite(V, 8, n, stdout);
    fprintf(stderr, "updates %lld\n", updates);
    return 0;
}
