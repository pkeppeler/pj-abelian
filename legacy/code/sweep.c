// Computes the identity element of the abelian sandpile group on a W x H grid
// with sink at the boundary, using e = (2*cmax - (2*cmax)°)°, where cmax = all 3s.
// Verifies idempotence: stab(e + e) == e. Writes the result as raw uint8 bytes.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static long long stabilize(int *h, int W, int H, int *stack) {
    int sp = 0;
    long long t = 0;
    for (int i = 0; i < W * H; i++)
        if (h[i] >= 4) stack[sp++] = i;
    while (sp) {
        int i = stack[--sp];
        int v = h[i];
        if (v < 4) continue;
        int q = v >> 2;
        h[i] = v & 3;
        t += q;
        int x = i % W, y = i / W;
#define BUMP(j) { int o = h[j]; h[j] = o + q; if (o < 4 && o + q >= 4) stack[sp++] = (j); }
        if (x > 0) BUMP(i - 1);
        if (x < W - 1) BUMP(i + 1);
        if (y > 0) BUMP(i - W);
        if (y < H - 1) BUMP(i + W);
    }
    return t;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s W H out.raw\n", argv[0]); return 1; }
    int W = atoi(argv[1]), H = atoi(argv[2]);
    int n = W * H;
    int *s = malloc(sizeof(int) * n), *e = malloc(sizeof(int) * n);
    int *f = malloc(sizeof(int) * n), *stack = malloc(sizeof(int) * (n + 8));

    for (int i = 0; i < n; i++) s[i] = 6;
    long long t1 = stabilize(s, W, H, stack);
    for (int i = 0; i < n; i++) e[i] = 6 - s[i];
    long long t2 = stabilize(e, W, H, stack);

    if (argc > 4) { uint8_t *o = malloc(n); for (int i = 0; i < n; i++) o[i] = (uint8_t)e[i]; FILE *q = fopen(argv[3], "wb"); fwrite(o, 1, n, q); fclose(q); printf("%dx%d done\n", W, H); return 0; }
    for (int i = 0; i < n; i++) f[i] = 2 * e[i];
    long long t3 = stabilize(f, W, H, stack);
    int ok = memcmp(f, e, sizeof(int) * n) == 0;

    long long cnt[4] = {0};
    for (int i = 0; i < n; i++) cnt[e[i]]++;

    uint8_t *out = malloc(n);
    for (int i = 0; i < n; i++) out[i] = (uint8_t)e[i];
    FILE *fp = fopen(argv[3], "wb");
    fwrite(out, 1, n, fp);
    fclose(fp);

    printf("%dx%d topplings: %lld + %lld, idempotence check e+e=e: %s (%lld topplings), "
           "counts 0:%lld 1:%lld 2:%lld 3:%lld\n",
           W, H, t1, t2, ok ? "PASS" : "FAIL", t3, cnt[0], cnt[1], cnt[2], cnt[3]);
    return ok ? 0 : 2;
}
