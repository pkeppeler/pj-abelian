// Least integer v >= 0 on the truncated half-strip {1..W} x {1..D} with Lap v <= 1,
// v = g(x) = x(W+1-x) on the top sink row, 0 on the side and bottom sinks.
// Computed as the odometer of stabilizing w = 2 + g(x)[y=1] (least action principle).
// usage: halfstrip W D out.int32   (row-major, D rows of W)
#include <stdio.h>
#include <stdlib.h>
#include "../../solver/stab.h"
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s W D out.int32\n", argv[0]); return 1; }
    int W = atoi(argv[1]), D = atoi(argv[2]);
    long long n = (long long)W * D;
    int32_t *h = malloc(4 * n), *st = malloc(4 * (n + 8)), *od = calloc(n, 4);
    for (long long i = 0; i < n; i++) h[i] = 2;
    for (int x = 1; x <= W; x++) h[x - 1] += x * (W + 1 - x);
    stabilize(h, W, D, st, od);
    FILE *fp = fopen(argv[3], "wb"); fwrite(od, 4, n, fp); fclose(fp);
    return 0;
}
