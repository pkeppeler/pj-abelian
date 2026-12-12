// Check that a stored configuration (raw uint8, H x W) is stable, nonnegative and recurrent.
// Together with an integer potential (e = Laplacian(U), checked in Python by sandpile.exact_U),
// this proves the configuration is the identity.
// usage: verify W H file.raw
#include <stdio.h>
#include <stdlib.h>
#include "stab.h"

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s W H file.raw\n", argv[0]); return 1; }
    int W = atoi(argv[1]), H = atoi(argv[2]);
    long long n = (long long)W * H;
    uint8_t *a = malloc(n);
    FILE *fp = fopen(argv[3], "rb");
    if (!fp || fread(a, 1, n, fp) != (size_t)n) { fprintf(stderr, "bad file\n"); return 1; }
    fclose(fp);
    int32_t *h = malloc(4 * n), *st = malloc(4 * (n + 8));
    int range = 1;
    for (long long i = 0; i < n; i++) { h[i] = a[i]; if (a[i] > 3) range = 0; }
    int burn = range ? burning_test(h, W, H, st) : 0;
    printf("%dx%d: range %s, burning %s\n", W, H, range ? "ok" : "BAD", burn ? "PASS" : "FAIL");
    return (range && burn) ? 0 : 2;
}
