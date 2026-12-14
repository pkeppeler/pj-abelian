/*
 * fullgrid_ref.c - plain full-grid reference for cross-checking verify.c (referee RV1, line L34).
 *
 *   fullgrid_ref W H V.int64 E.raw
 *
 * Deliberately naive and deliberately different from verify.c:
 *   - both quarter files are read whole and expanded to the full W x H grid by explicit mirror indices;
 *   - Lap V is computed on the full grid with the sink as a zero border, in __int128;
 *   - recurrence is tested in the other form of the spec (sec. 2): stabilise e + beta and require that
 *     every cell topples exactly once and that the result is e again.
 * It has no symmetry reasoning at all, so it does not share the mirror rules of verify.c.
 * Memory is about 21 bytes per full-grid cell: for tests only.
 *
 * Output: "REF PASS" or "REF FAIL check=<size|1|2|3> cell=(x,y)" where (x, y) is the first failing cell of the
 * FULL grid in row-major order. For a symmetric input that cell lies in the top-left quarter in the same
 * quarter coordinates verify.c reports, except that rows are compared before columns on the full grid, which
 * gives the same first cell because the quarter is the top-left block and failures are mirror-symmetric.
 * Exit 0 on PASS, 1 on FAIL, 2 on error.
 */
#define _FILE_OFFSET_BITS 64
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static void *slurp(const char *path, size_t want, int *ok)
{
    FILE *f = fopen(path, "rb");
    if (!f) { perror(path); exit(2); }
    void *p = malloc(want + 1);
    if (!p) { fprintf(stderr, "out of memory\n"); exit(2); }
    size_t got = fread(p, 1, want + 1, f);
    fclose(f);
    *ok = got == want;
    return p;
}

int main(int argc, char **argv)
{
    if (argc != 5) { fprintf(stderr, "usage: fullgrid_ref W H V.int64 E.raw\n"); return 2; }
    long W = atol(argv[1]), H = atol(argv[2]);
    if (W < 1 || H < 1) return 2;
    long Wq = (W + 1) / 2, Hq = (H + 1) / 2;
    int okV, okE;
    int64_t *Vq = slurp(argv[3], (size_t)Wq * Hq * 8, &okV);
    uint8_t *Eq = slurp(argv[4], (size_t)Wq * Hq, &okE);
    if (!okV || !okE) { printf("REF FAIL check=size\n"); return 1; }

    /* full grid with a one-cell zero border: index (y+1)*(W+2) + (x+1) */
    long S = W + 2;
    size_t M = (size_t)S * (H + 2);
    int64_t *V = calloc(M, 8);
    int32_t *e = calloc(M, 4), *h = calloc(M, 4);
    uint8_t *cnt = calloc(M, 1);
    long *stack = malloc(sizeof(long) * (size_t)W * H + 8);
    if (!V || !e || !h || !cnt || !stack) { fprintf(stderr, "out of memory\n"); return 2; }
    for (long y = 0; y < H; y++)
        for (long x = 0; x < W; x++) {
            long qx = x < Wq ? x : W - 1 - x, qy = y < Hq ? y : H - 1 - y;
            V[(y + 1) * S + x + 1] = Vq[qy * Wq + qx];
            e[(y + 1) * S + x + 1] = Eq[qy * Wq + qx];
        }

    for (long y = 0; y < H; y++)
        for (long x = 0; x < W; x++)
            if (e[(y + 1) * S + x + 1] > 3) { printf("REF FAIL check=1 cell=(%ld,%ld)\n", x, y); return 1; }

    for (long y = 0; y < H; y++)
        for (long x = 0; x < W; x++) {
            long i = (y + 1) * S + x + 1;
            __int128 lap = (__int128)V[i - 1] + V[i + 1] + V[i - S] + V[i + S] - 4 * (__int128)V[i];
            if (lap != e[i]) { printf("REF FAIL check=2 cell=(%ld,%ld)\n", x, y); return 1; }
        }

    /* stabilise e + beta */
    long sp = 0;
    for (long y = 0; y < H; y++)
        for (long x = 0; x < W; x++) {
            long i = (y + 1) * S + x + 1;
            h[i] = e[i] + (x == 0) + (x == W - 1) + (y == 0) + (y == H - 1);
            if (h[i] >= 4) stack[sp++] = i;
        }
    while (sp) {
        long i = stack[--sp];
        long x = i % S - 1, y = i / S - 1;
        if (cnt[i] == 255) { printf("REF FAIL check=3 reason=toppled_255_times\n"); return 1; }
        h[i] -= 4;
        cnt[i]++;
        if (h[i] >= 4) stack[sp++] = i;
        long nb[4] = {i - 1, i + 1, i - S, i + S};
        int in[4] = {x > 0, x < W - 1, y > 0, y < H - 1};
        for (int k = 0; k < 4; k++)
            if (in[k] && ++h[nb[k]] == 4) stack[sp++] = nb[k];
    }
    for (long y = 0; y < H; y++)
        for (long x = 0; x < W; x++) {
            long i = (y + 1) * S + x + 1;
            if (cnt[i] != 1) { printf("REF FAIL check=3 cell=(%ld,%ld)\n", x, y); return 1; }
        }
    for (long y = 0; y < H; y++)
        for (long x = 0; x < W; x++) {
            long i = (y + 1) * S + x + 1;
            if (h[i] != e[i]) { printf("REF FAIL check=3 reason=not_returned cell=(%ld,%ld)\n", x, y); return 1; }
        }
    printf("REF PASS\n");
    return 0;
}
