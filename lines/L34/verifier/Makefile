# Referee RV1: independent identity verifier. `make` builds into $(B) (default ./build, not committed).
B ?= build
CFLAGS ?= -O2 -Wall -Wextra
all: $(B)/verify $(B)/verify_lapdump $(B)/verify_burn $(B)/fullgrid_ref
$(B):
	mkdir -p $(B)
$(B)/verify: verify.c | $(B)
	$(CC) $(CFLAGS) -o $@ verify.c
$(B)/verify_lapdump: verify.c | $(B)
	$(CC) $(CFLAGS) -DLAP_DUMP -o $@ verify.c
$(B)/verify_burn: verify.c | $(B)
	$(CC) $(CFLAGS) -DBURN_ONLY -o $@ verify.c
$(B)/fullgrid_ref: fullgrid_ref.c | $(B)
	$(CC) $(CFLAGS) -o $@ fullgrid_ref.c
# usage: make test B=/some/build SCRATCH=/some/scratch [BRUTE=../../../solver/brute]
test: all
	python3 test_verifier.py $(B) $(SCRATCH) $(if $(BRUTE),--brute $(BRUTE))
.PHONY: all test
