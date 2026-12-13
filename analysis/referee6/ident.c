/* Referee 6: independent identity generator for the W x W sandpile with wired boundary (sink outside).
   e = (6 - (6)°)°, computed by in-place multi-toppling sweeps while recording odometers v1, v2.
   Then U = v2 - v1 satisfies Lap U = e exactly (Lap f(x) = sum_{y~x} (f(y) - f(x)), f = 0 off the grid),
   with no linear solve. The output is checked independently: 0 <= e <= 3, Lap U == e recomputed, and
   the burning algorithm (recurrence). A stable recurrent config in the class of 0 is the identity.
   usage: ident W OUT_E OUT_U     (OUT_E: uint8 W*W row-major; OUT_U: int64 W*W)                       */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int W;
#define IX(y,x) ((size_t)(y)*W+(x))

static void stabilize(int32_t *c, int64_t *v) {
    int changed = 1;
    while (changed) {
        changed = 0;
        for (int y = 0; y < W; y++) for (int x = 0; x < W; x++) {
            int32_t h = c[IX(y,x)];
            if (h >= 4) {
                int32_t k = h / 4;
                c[IX(y,x)] -= 4*k; v[IX(y,x)] += k; changed = 1;
                if (x > 0) c[IX(y,x-1)] += k;
                if (x < W-1) c[IX(y,x+1)] += k;
                if (y > 0) c[IX(y-1,x)] += k;
                if (y < W-1) c[IX(y+1,x)] += k;
            }
        }
    }
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage\n"); return 2; }
    W = atoi(argv[1]);
    size_t N = (size_t)W*W;
    int32_t *c = malloc(N*4); int64_t *v1 = calloc(N,8), *v2 = calloc(N,8);
    for (size_t i = 0; i < N; i++) c[i] = 6;
    stabilize(c, v1);
    for (size_t i = 0; i < N; i++) c[i] = 6 - c[i];
    stabilize(c, v2);
    /* checks */
    int bad = 0;
    int64_t *U = malloc(N*8);
    for (size_t i = 0; i < N; i++) { U[i] = v2[i] - v1[i]; if (c[i] < 0 || c[i] > 3) bad = 1; }
    for (int y = 0; y < W; y++) for (int x = 0; x < W; x++) {
        int64_t s = -4*U[IX(y,x)];
        if (x > 0) s += U[IX(y,x-1)];
        if (x < W-1) s += U[IX(y,x+1)];
        if (y > 0) s += U[IX(y-1,x)];
        if (y < W-1) s += U[IX(y+1,x)];
        if (s != c[IX(y,x)]) bad = 2;
    }
    /* burning: repeatedly burn x with e(x) >= number of unburnt neighbours (in grid) */
    char *burnt = calloc(N,1);
    int progress = 1; size_t nb = 0;
    while (progress) {
        progress = 0;
        for (int y = 0; y < W; y++) for (int x = 0; x < W; x++) {
            if (burnt[IX(y,x)]) continue;
            int d = 0;
            if (x > 0 && !burnt[IX(y,x-1)]) d++;
            if (x < W-1 && !burnt[IX(y,x+1)]) d++;
            if (y > 0 && !burnt[IX(y-1,x)]) d++;
            if (y < W-1 && !burnt[IX(y+1,x)]) d++;
            if (c[IX(y,x)] >= d) { burnt[IX(y,x)] = 1; nb++; progress = 1; }
        }
    }
    if (nb != N) bad = 3;
    uint8_t *e8 = malloc(N);
    for (size_t i = 0; i < N; i++) e8[i] = (uint8_t)c[i];
    FILE *f = fopen(argv[2], "wb"); fwrite(e8, 1, N, f); fclose(f);
    f = fopen(argv[3], "wb"); fwrite(U, 8, N, f); fclose(f);
    printf("W=%d stable=%d lapU==e=%d recurrent=%d  (status %d)\n", W, bad!=1, bad!=2, nb==N, bad);
    return bad;
}
