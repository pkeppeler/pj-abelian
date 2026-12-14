/*
 * verify.c - independent verifier for sandpile identity certificates (referee RV1, line L34).
 *
 * Written from lines/L34/VERIFIER_SPEC.md only. No solver source was read.
 *
 *   verify [-v] [-q QUEUE_ENTRIES] W H V.int64 E
 *
 * Grid G = {0..W-1} x {0..H-1}, sink outside. Quarter: Wq = ceil(W/2), Hq = ceil(H/2).
 *   V.int64  little-endian int64, Hq rows of Wq values, entry (y, x) = V at cell (x, y).
 *   E        the claimed identity on the same quarter. Format by file name, as in the project's loader:
 *              *.xz        xz-compressed (decoded by running `xz -dc`)
 *              *.2bit[.xz] 2 bits per cell, cell k in bits 2(k mod 4).. of byte k div 4, zero padded
 *              otherwise   one uint8 per cell
 * Both extend to G by V(x, y) = V(W-1-x, y) = V(x, H-1-y).
 *
 * Checks, in this order (the first failure is reported):
 *   size     V has exactly 8 Wq Hq bytes; E decodes to exactly Wq Hq cells (2-bit: ceil(Wq Hq / 4) bytes,
 *            padding bits zero); xz exits with status 0.
 *   check 1  0 <= e <= 3 on every cell.
 *   check 2  e(p) = (Lap V)(p) on every cell, Lap f(p) = sum of f over neighbours inside G - 4 f(p).
 *            Exact: |V| <= 2^60 - 1 is enforced, so the five-term sum cannot leave int64.
 *   check 3  e is recurrent: Dhar's burning in the "unburnt neighbour count" form burns every cell.
 *
 * Output: one line on stdout, "PASS ..." or "FAIL ...", with the sha256 of both input files.
 * Exit status: 0 PASS, 1 FAIL, 2 usage or I/O or internal error (also printed as FAIL).
 *
 * Memory: 1 byte per quarter cell, plus two frontier arrays of QUEUE_ENTRIES 8-byte indices each
 *         (default Wq Hq / 32 + 4096 entries, i.e. 0.5 byte per cell reserved; only the part in use is
 *         touched), plus 4 rows of int64 and two 1 MiB read buffers. V is streamed with a three-row window.
 *
 * Compile-time test variants (the production binary is built with neither):
 *   -DLAP_DUMP   after the size checks, write (Lap V) on the quarter as int64 to stdout and exit.
 *   -DBURN_ONLY  `verify W H E`: run check 1 and the burn only, print the burnt quarter-cell count.
 *
 * Build: gcc -O2 -o verify verify.c
 */
#define _GNU_SOURCE
#define _FILE_OFFSET_BITS 64
#include <errno.h>
#include <fcntl.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/resource.h>
#include <sys/stat.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

#if !defined(__BYTE_ORDER__) || __BYTE_ORDER__ != __ORDER_LITTLE_ENDIAN__
#error "little-endian host required (V.int64 is read in place)"
#endif

/* ---------------------------------------------------------------- sha256 (FIPS 180-4) */

typedef struct {
    uint32_t h[8];
    uint64_t len;
    uint8_t buf[64];
    size_t n;
} sha_t;

static const uint32_t SHA_K[64] = {
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2};

#define ROR(x, r) (((x) >> (r)) | ((x) << (32 - (r))))

static void sha_block(sha_t *s, const uint8_t *p)
{
    uint32_t w[64], a, b, c, d, e, f, g, h;
    for (int i = 0; i < 16; i++)
        w[i] = (uint32_t)p[4 * i] << 24 | (uint32_t)p[4 * i + 1] << 16 | (uint32_t)p[4 * i + 2] << 8 | p[4 * i + 3];
    for (int i = 16; i < 64; i++) {
        uint32_t s0 = ROR(w[i - 15], 7) ^ ROR(w[i - 15], 18) ^ (w[i - 15] >> 3);
        uint32_t s1 = ROR(w[i - 2], 17) ^ ROR(w[i - 2], 19) ^ (w[i - 2] >> 10);
        w[i] = w[i - 16] + s0 + w[i - 7] + s1;
    }
    a = s->h[0]; b = s->h[1]; c = s->h[2]; d = s->h[3];
    e = s->h[4]; f = s->h[5]; g = s->h[6]; h = s->h[7];
    for (int i = 0; i < 64; i++) {
        uint32_t t1 = h + (ROR(e, 6) ^ ROR(e, 11) ^ ROR(e, 25)) + ((e & f) ^ (~e & g)) + SHA_K[i] + w[i];
        uint32_t t2 = (ROR(a, 2) ^ ROR(a, 13) ^ ROR(a, 22)) + ((a & b) ^ (a & c) ^ (b & c));
        h = g; g = f; f = e; e = d + t1;
        d = c; c = b; b = a; a = t1 + t2;
    }
    s->h[0] += a; s->h[1] += b; s->h[2] += c; s->h[3] += d;
    s->h[4] += e; s->h[5] += f; s->h[6] += g; s->h[7] += h;
}

static void sha_init(sha_t *s)
{
    static const uint32_t iv[8] = {0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
                                   0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19};
    memcpy(s->h, iv, sizeof iv);
    s->len = 0;
    s->n = 0;
}

static void sha_update(sha_t *s, const void *data, size_t n)
{
    const uint8_t *p = data;
    s->len += n;
    if (s->n) {
        size_t k = 64 - s->n;
        if (k > n) k = n;
        memcpy(s->buf + s->n, p, k);
        s->n += k; p += k; n -= k;
        if (s->n < 64) return;
        sha_block(s, s->buf);
        s->n = 0;
    }
    while (n >= 64) { sha_block(s, p); p += 64; n -= 64; }
    memcpy(s->buf, p, n);
    s->n = n;
}

static void sha_hex(sha_t *s, char out[65])
{
    uint64_t bits = s->len * 8;
    uint8_t pad[72];
    size_t k = (s->n < 56 ? 56 : 120) - s->n;
    memset(pad, 0, sizeof pad);
    pad[0] = 0x80;
    for (int i = 0; i < 8; i++) pad[k + i] = (uint8_t)(bits >> (56 - 8 * i));
    sha_update(s, pad, k + 8);
    for (int i = 0; i < 8; i++) sprintf(out + 8 * i, "%08x", s->h[i]);
}

/* ---------------------------------------------------------------- globals and reporting */

static uint64_t W, H, Wq, Hq, N;      /* N = Wq * Hq quarter cells */
static int verbose;
static char hexV[65] = "-", hexE[65] = "-", hexRaw[65] = "-";

static int fdV = -1;
static sha_t shaV;
static uint64_t gotV;                 /* bytes of V consumed so far */
static int eofV;

static double now(void)
{
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return t.tv_sec + 1e-9 * t.tv_nsec;
}

/* read up to n bytes, retrying on short reads; returns bytes read (< n only at EOF), -1 on error */
static int64_t read_full(int fd, void *dst, uint64_t n)
{
    uint64_t got = 0;
    while (got < n) {
        size_t want = n - got > (1u << 30) ? (1u << 30) : (size_t)(n - got);
        ssize_t r = read(fd, (char *)dst + got, want);
        if (r < 0) {
            if (errno == EINTR) continue;
            return -1;
        }
        if (r == 0) break;
        got += (uint64_t)r;
    }
    return (int64_t)got;
}

static void finish(int status, const char *fmt, ...) __attribute__((noreturn, format(printf, 2, 3)));
#include <stdarg.h>
static void finish(int status, const char *fmt, ...)
{
    /* hash the unread rest of V so that the line always carries the hash of the whole file */
    if (fdV >= 0 && !eofV) {
        static uint8_t buf[1 << 20];
        for (;;) {
            int64_t r = read_full(fdV, buf, sizeof buf);
            if (r <= 0) break;
            sha_update(&shaV, buf, (size_t)r);
            gotV += (uint64_t)r;
        }
        eofV = 1;
    }
    if (fdV >= 0) sha_hex(&shaV, hexV);
    va_list ap;
    va_start(ap, fmt);
    fputs(status == 0 ? "PASS" : "FAIL", stdout);
    printf(" W=%" PRIu64 " H=%" PRIu64 " ", W, H);
    vprintf(fmt, ap);
    va_end(ap);
    printf(" sha256(V)=%s sha256(E)=%s sha256(e_quarter_uint8)=%s\n", hexV, hexE, hexRaw);
    if (verbose) {
        struct rusage ru;
        getrusage(RUSAGE_SELF, &ru);
        fprintf(stderr, "peak RSS %.1f MiB = %.3f bytes per quarter cell\n", ru.ru_maxrss / 1024.0,
                N ? ru.ru_maxrss * 1024.0 / (double)N : 0.0);
    }
    fflush(stdout);
    exit(status);
}

static int parse_u64(const char *s, uint64_t *out)
{
    if (!*s || strlen(s) > 12) return 0;
    uint64_t v = 0;
    for (; *s; s++) {
        if (*s < '0' || *s > '9') return 0;
        v = v * 10 + (uint64_t)(*s - '0');
    }
    *out = v;
    return 1;
}

static int ends_with(const char *s, size_t len, const char *suf)
{
    size_t k = strlen(suf);
    return len >= k && memcmp(s + len - k, suf, k) == 0;
}

/* ---------------------------------------------------------------- reading E, check 1 */

static uint8_t *st;   /* per quarter cell: bits 0-1 e, bits 2-4 unburnt neighbour count, bit 7 burnt */

/* Returns 0 if the size is right, else a static message. *bad = first cell with value > 3, or N. */
static const char *load_E(const char *path, uint64_t *bad, uint8_t *badval)
{
    static char msg[256];
    size_t plen = strlen(path);
    int is_xz = ends_with(path, plen, ".xz");
    int is_2bit = ends_with(path, plen - (is_xz ? 3 : 0), ".2bit");
    int fd = open(path, O_RDONLY);
    if (fd < 0) finish(2, "error=cannot_open_E(%s)", strerror(errno));

    sha_t sh;
    sha_init(&sh);
    static uint8_t buf[1 << 20];
    int src = fd;
    pid_t pid = -1;
    if (is_xz) {
        /* hash the compressed file through this descriptor, then hand the same descriptor to xz */
        for (;;) {
            int64_t r = read_full(fd, buf, sizeof buf);
            if (r < 0) finish(2, "error=read_E(%s)", strerror(errno));
            if (r == 0) break;
            sha_update(&sh, buf, (size_t)r);
        }
        sha_hex(&sh, hexE);
        if (lseek(fd, 0, SEEK_SET) != 0) finish(2, "error=E_not_seekable");
        int pfd[2];
        if (pipe(pfd)) finish(2, "error=pipe");
        fflush(stdout);
        pid = fork();
        if (pid < 0) finish(2, "error=fork");
        if (pid == 0) {
            dup2(fd, 0);
            dup2(pfd[1], 1);
            close(pfd[0]);
            close(pfd[1]);
            close(fd);
            if (fdV >= 0) close(fdV);
            execlp("xz", "xz", "-dc", (char *)0);
            _exit(127);
        }
        close(pfd[1]);
        src = pfd[0];
    }

    uint64_t need = is_2bit ? (N + 3) / 4 : N;   /* decoded bytes expected */
    uint64_t got = 0, extra = 0;
    int padbad = 0;
    *bad = N;
    for (;;) {
        int64_t r = read_full(src, buf, sizeof buf);
        if (r < 0) finish(2, "error=read_E(%s)", strerror(errno));
        if (r == 0) break;
        if (!is_xz) sha_update(&sh, buf, (size_t)r);
        for (int64_t k = 0; k < r; k++) {
            uint8_t b = buf[k];
            if (got >= need) { extra++; continue; }
            if (is_2bit) {
                uint64_t c = got * 4;
                for (int j = 0; j < 4; j++, b >>= 2) {
                    if (c + j < N) st[c + j] = b & 3;
                    else if (b & 3) padbad = 1;
                }
            } else {
                if (b > 3 && *bad == N) { *bad = got; *badval = b; }
                st[got] = b & 3;
            }
            got++;
        }
    }
    if (!is_xz) sha_hex(&sh, hexE);
    close(src);
    if (is_xz) {
        int ws = 0;
        close(fd);
        while (waitpid(pid, &ws, 0) < 0)
            if (errno != EINTR) finish(2, "error=waitpid");
        if (!WIFEXITED(ws) || WEXITSTATUS(ws) != 0) {
            snprintf(msg, sizeof msg, "check=size file=E reason=xz_failed(status=%d)",
                     WIFEXITED(ws) ? WEXITSTATUS(ws) : -1);
            return msg;
        }
    }
    if (got != need || extra) {
        snprintf(msg, sizeof msg, "check=size file=E decoded_bytes=%" PRIu64 " expected=%" PRIu64, got + extra, need);
        return msg;
    }
    if (padbad) {
        snprintf(msg, sizeof msg, "check=size file=E reason=nonzero_padding_bits");
        return msg;
    }
    return 0;
}

/* ---------------------------------------------------------------- check 2 */

#ifndef BURN_ONLY

#define VLIM ((int64_t)((1ll << 60) - 1))

/*
 * out[x] = (Lap V)(x, y) for the quarter row y, from the quarter rows y-1 (up), y (cur), y+1 (down).
 * up is NULL for y = 0 (sink above), down is NULL for y = Hq-1.
 * Mirror rules (derived in docs/referee_V1.md sec. 3):
 *   right neighbour of the last quarter column x = Wq-1:  W even -> the cell itself;
 *                                                         W odd  -> its left neighbour (sink if W = 1).
 *   lower neighbour of the last quarter row y = Hq-1:     H even -> the cell itself;
 *                                                         H odd  -> its upper neighbour (sink if H = 1).
 * No overflow: every |V| <= 2^60 - 1, so |sum of four| + |4 V| <= 2^63 - 8.
 */
static void lap_row(const int64_t *up, const int64_t *cur, const int64_t *down, int64_t *out)
{
    for (uint64_t x = 0; x < Wq; x++) {
        int64_t l = x > 0 ? cur[x - 1] : 0;
        int64_t r;
        if (x + 1 < Wq) r = cur[x + 1];
        else if (W % 2 == 0) r = cur[x];
        else r = l;
        int64_t u = up ? up[x] : 0;
        int64_t d;
        if (down) d = down[x];
        else if (H % 2 == 0) d = cur[x];
        else d = u;
        out[x] = l + r + u + d - 4 * cur[x];
    }
}

/* read the next row of V into buf; returns 1, or 0 if the file ends first. Range-checks every value. */
static int next_row(int64_t *buf, uint64_t y)
{
    int64_t r = read_full(fdV, buf, Wq * 8);
    if (r < 0) finish(2, "error=read_V(%s)", strerror(errno));
    sha_update(&shaV, buf, (size_t)r);
    gotV += (uint64_t)r;
    if ((uint64_t)r != Wq * 8) { eofV = 1; return 0; }
    for (uint64_t x = 0; x < Wq; x++)
        if (buf[x] > VLIM || buf[x] < -VLIM)
            finish(1, "check=2 reason=V_out_of_range(|V|>=2^60) cell=(%" PRIu64 ",%" PRIu64 ") V=%" PRId64, x, y, buf[x]);
    return 1;
}

static void check2(void)
{
    int64_t *row[3], *out;
    for (int i = 0; i < 3; i++)
        if (!(row[i] = malloc(Wq * 8))) finish(2, "error=out_of_memory");
    if (!(out = malloc(Wq * 8))) finish(2, "error=out_of_memory");
    int64_t *up = 0, *cur = row[0], *down = row[1], *spare = row[2];

    if (!next_row(cur, 0)) goto short_file;
    for (uint64_t y = 0; y < Hq; y++) {
        if (y + 1 < Hq) {
            if (!next_row(down, y + 1)) goto short_file;
        }
        lap_row(up, cur, y + 1 < Hq ? down : 0, out);
#ifdef LAP_DUMP
        if (fwrite(out, 8, Wq, stdout) != Wq) exit(2);
#else
        const uint8_t *e = st + y * Wq;
        for (uint64_t x = 0; x < Wq; x++)
            if (out[x] != (int64_t)e[x])
                finish(1, "check=2 cell=(%" PRIu64 ",%" PRIu64 ") e=%d lapV=%" PRId64, x, y, e[x], out[x]);
#endif
        /* rotate: up <- cur <- down <- (free buffer) */
        int64_t *freebuf = up ? up : spare;
        up = cur;
        cur = down;
        down = freebuf;
    }
    /* the file must end exactly here */
    {
        uint8_t one;
        int64_t r = read_full(fdV, &one, 1);
        if (r < 0) finish(2, "error=read_V(%s)", strerror(errno));
        if (r > 0) {
            sha_update(&shaV, &one, 1);
            gotV += 1;
            finish(1, "check=size file=V reason=longer_than_%" PRIu64 "_bytes", N * 8);
        }
        eofV = 1;
    }
    for (int i = 0; i < 3; i++) free(row[i]);
    free(out);
    return;
short_file:
    finish(1, "check=size file=V bytes=%" PRIu64 " expected=%" PRIu64, gotV, N * 8);
}

#endif /* !BURN_ONLY */

/* ---------------------------------------------------------------- check 3 */

#define BURNT 0x80u
#define E_OF(s) ((s) & 3u)
#define CNT_OF(s) (((s) >> 2) & 7u)

static uint64_t *fcur, *fnext;      /* breadth-first frontiers: cells burnt in this level / in the next */
static uint64_t qcap, ncur, nnext, qmax, nburnt, nrounds, nlevels;
static int overflow;

/*
 * Quarter cell j loses d unburnt full-grid neighbours. If it can now burn, burn it and put it on the next
 * frontier; if that frontier is full, leave it unburnt for the scan in burn() to find.
 */
static inline void relax(uint64_t j, unsigned d)
{
    unsigned s = st[j], c = CNT_OF(s);
    if (c < d) finish(2, "error=internal_count_underflow cell_index=%" PRIu64, j);
    c -= d;
    s = (s & ~0x1cu) | (c << 2);
    if (!(s & BURNT) && c <= E_OF(s)) {
        if (nnext < qcap) {
            s |= BURNT;
            nburnt++;
            fnext[nnext++] = j;
            if (nnext > qmax) qmax = nnext;
        } else {
            overflow = 1;
        }
    }
    st[j] = (uint8_t)s;
}

/*
 * Burning on the quarter. A quarter cell stands for its whole mirror orbit; cnt = number of unburnt
 * neighbours in the FULL grid. When the orbit of p = (x, y) burns, a quarter neighbour q loses as many
 * unburnt neighbours as it has full-grid neighbours in that orbit:
 *   2 if q lies on the mirror axis of an odd dimension and p is its inner neighbour, else 1.
 * A cell on the seam of an even dimension has its own mirror image as a neighbour; that neighbour is
 * counted as unburnt until the cell itself burns (it is never decremented).
 * Returns the number of burnt quarter cells.
 */
static uint64_t burn(void)
{
    const int wodd = W % 2 == 1, hodd = H % 2 == 1;
    for (uint64_t y = 0; y < Hq; y++)
        for (uint64_t x = 0; x < Wq; x++) {
            unsigned beta = (x == 0) + (x == W - 1) + (y == 0) + (y == H - 1);
            st[y * Wq + x] = (uint8_t)((st[y * Wq + x] & 3u) | ((4u - beta) << 2));
        }
    nburnt = 0;
    do {
        overflow = 0;
        nrounds++;
        for (uint64_t i = 0; i < N; i++) {
            unsigned s = st[i];
            if ((s & BURNT) || CNT_OF(s) > E_OF(s)) continue;
            st[i] = (uint8_t)(s | BURNT);
            nburnt++;
            fcur[0] = i;           /* both frontiers are empty here and qcap >= 1 */
            ncur = 1;
            if (qmax < 1) qmax = 1;
            while (ncur) {
                nnext = 0;
                for (uint64_t k = 0; k < ncur; k++) {
                    uint64_t p = fcur[k];
                    uint64_t x = p % Wq, y = p / Wq;
                    if (x > 0) relax(p - 1, 1);
                    if (x + 1 < Wq) relax(p + 1, (wodd && x + 2 == Wq) ? 2 : 1);
                    if (y > 0) relax(p - Wq, 1);
                    if (y + 1 < Hq) relax(p + Wq, (hodd && y + 2 == Hq) ? 2 : 1);
                }
                uint64_t *t = fcur;
                fcur = fnext;
                fnext = t;
                ncur = nnext;
                nlevels++;
            }
        }
    } while (overflow);
    return nburnt;
}

/* ---------------------------------------------------------------- main */

static void usage(void)
{
#ifdef BURN_ONLY
    fprintf(stderr, "usage: verify_burn [-q QUEUE_ENTRIES] W H E\n");
#else
    fprintf(stderr, "usage: verify [-v] [-q QUEUE_ENTRIES] W H V.int64 E\n");
#endif
    printf("FAIL error=usage\n");
    exit(2);
}

int main(int argc, char **argv)
{
    uint64_t qwant = 0;
    int a = 1;
    while (a < argc && argv[a][0] == '-' && argv[a][1]) {
        if (!strcmp(argv[a], "-v")) { verbose = 1; a++; }
        else if (!strcmp(argv[a], "-q") && a + 1 < argc) {
            if (!parse_u64(argv[a + 1], &qwant) || qwant < 1) usage();
            a += 2;
        } else usage();
    }
#ifdef BURN_ONLY
    if (argc - a != 3) usage();
    const char *pathE = argv[a + 2];
#else
    if (argc - a != 4) usage();
    const char *pathV = argv[a + 2], *pathE = argv[a + 3];
#endif
    if (!parse_u64(argv[a], &W) || !parse_u64(argv[a + 1], &H) || W < 1 || H < 1) usage();
    Wq = (W + 1) / 2;
    Hq = (H + 1) / 2;
    /* Wq, Hq < 2^40 by parse_u64; require N < 2^40 so that 8 N and every index fit comfortably in 64 bits */
    if (Wq > (1ull << 40) / Hq) finish(2, "error=grid_too_large");
    N = Wq * Hq;
    if (N > SIZE_MAX / 16) finish(2, "error=grid_too_large_for_this_host");

    double t0 = now();
    if (!(st = malloc(N))) finish(2, "error=out_of_memory(%" PRIu64 "_bytes)", N);

#ifndef BURN_ONLY
    fdV = open(pathV, O_RDONLY);
    if (fdV < 0) { int e = errno; fdV = -1; finish(2, "error=cannot_open_V(%s)", strerror(e)); }
    sha_init(&shaV);
#endif

    uint64_t bad;
    uint8_t badval = 0;
    const char *sizemsg = load_E(pathE, &bad, &badval);
    if (sizemsg) finish(1, "%s", sizemsg);

#ifndef BURN_ONLY
    /* size of V before any content check, when the file system can tell */
    struct stat sb;
    if (fstat(fdV, &sb)) finish(2, "error=fstat_V");
    if (S_ISREG(sb.st_mode) && (uint64_t)sb.st_size != N * 8)
        finish(1, "check=size file=V bytes=%" PRIu64 " expected=%" PRIu64, (uint64_t)sb.st_size, N * 8);
#endif

    /* check 1 */
    if (bad < N)
        finish(1, "check=1 cell=(%" PRIu64 ",%" PRIu64 ") e=%u", bad % Wq, bad / Wq, badval);
    {
        sha_t sr;
        sha_init(&sr);
        sha_update(&sr, st, N);   /* st holds exactly the cell values 0..3 at this point */
        sha_hex(&sr, hexRaw);
    }
    double t1 = now();

#ifndef BURN_ONLY
    check2();
#ifdef LAP_DUMP
    fflush(stdout);
    return 0;
#endif
#endif
    double t2 = now();

    /* check 3 */
    qcap = qwant ? qwant : N / 32 + 4096;
    if (qcap > N) qcap = N;
    fcur = malloc(qcap * 8);
    fnext = malloc(qcap * 8);
    if (!fcur || !fnext) finish(2, "error=out_of_memory(frontier)");
    uint64_t nb = burn();
    double t3 = now();
    if (verbose)
        fprintf(stderr, "quarter %" PRIu64 " x %" PRIu64 " = %" PRIu64 " cells; load E + check 1: %.2f s; check 2: %.2f s; "
                "check 3: %.2f s; frontier capacity %" PRIu64 ", max used %" PRIu64 ", levels %" PRIu64 ", scan rounds %" PRIu64 "\n",
                Wq, Hq, N, t1 - t0, t2 - t1, t3 - t2, qcap, qmax, nlevels, nrounds);
#ifdef BURN_ONLY
    {
        uint64_t i = 0;
        while (i < N && (st[i] & BURNT)) i++;
        printf("BURN burnt=%" PRIu64 " of=%" PRIu64 " first_unburnt=%" PRId64 "\n", nb, N, i < N ? (int64_t)i : -1);
        return nb == N ? 0 : 1;
    }
#else
    if (nb != N) {
        uint64_t i = 0;
        while (i < N && (st[i] & BURNT)) i++;
        finish(1, "check=3 cell=(%" PRIu64 ",%" PRIu64 ") e=%u unburnt_quarter_cells=%" PRIu64, i % Wq, i / Wq,
               E_OF(st[i]), N - nb);
    }
    finish(0, "quarter_cells=%" PRIu64 " checks=size,1,2,3", N);
#endif
}
