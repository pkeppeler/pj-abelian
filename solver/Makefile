CC ?= gcc
CFLAGS ?= -O3 -march=native -Wall
all: fastid brute verify
fastid: fastid.c stab.h ; $(CC) $(CFLAGS) -o $@ fastid.c
brute: brute.c stab.h ; $(CC) $(CFLAGS) -o $@ brute.c
verify: verify.c stab.h ; $(CC) $(CFLAGS) -o $@ verify.c
clean: ; rm -f fastid brute verify
