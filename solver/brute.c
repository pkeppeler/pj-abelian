// Brute-force identity e = (6 - (6)stab)stab on a W x H grid, checked by stab(e + e) == e
// and by the burning test. ~W^4 work: fine up to W ~ 600.
// usage: brute W H out.raw [odometer.int32]   (odometer of the second stabilization, optional)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "stab.h"

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s W H out.raw [odom.int32]\n", argv[0]); return 1; }
    int W = atoi(argv[1]), H = atoi(argv[2]);
    long long n = (long long)W * H;
    int32_t *s = malloc(4 * n), *e = malloc(4 * n), *f = malloc(4 * n), *st = malloc(4 * (n + 8));
    int32_t *od = calloc(n, 4);
    for (long long i = 0; i < n; i++) s[i] = 6;
    stabilize(s, W, H, st, NULL);
    for (long long i = 0; i < n; i++) e[i] = 6 - s[i];
    stabilize(e, W, H, st, od);
    for (long long i = 0; i < n; i++) f[i] = 2 * e[i];
    stabilize(f, W, H, st, NULL);
    int idem = memcmp(f, e, 4 * n) == 0;
    int burn = burning_test(e, W, H, st);
    uint8_t *out = malloc(n);
    for (long long i = 0; i < n; i++) out[i] = (uint8_t)e[i];
    FILE *fp = fopen(argv[3], "wb"); fwrite(out, 1, n, fp); fclose(fp);
    if (argc > 4) { fp = fopen(argv[4], "wb"); fwrite(od, 4, n, fp); fclose(fp); }
    printf("%dx%d brute: idempotent %s, burning %s\n", W, H, idem ? "PASS" : "FAIL", burn ? "PASS" : "FAIL");
    return (idem && burn) ? 0 : 2;
}
