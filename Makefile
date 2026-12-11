# Root build — LZMESH cleanroom.
#
# Compiles the cleanroom port sources under port/src against
# port/include/lzmesh.h. Thin wrapper (cctests T3): the C test gate
# lives in port/tests/unit (make -C port unit, 60 files incl. the
# former root test_api_contract.c + root roundtrip cases ported into
# port's test_roundtrip.c); this Makefile builds lib + CLI and runs
# that suite plus the root CLI smoke.
#
# Targets:
#   all    lib + CLI
#   test   build all, run port unit suite + CLI smoke (nonzero on FAIL)
#   check  alias of test
#   clean  remove $(BUILDDIR)
#
# Knobs: BUILDDIR (default build), TESTDIR (default tests),
# PORTDIR (default port). Root build outputs stay under $(BUILDDIR);
# the port unit suite builds under port/ per port/Makefile.

CC ?= cc
CFLAGS ?= -O2 -std=c11 -Wall -Wextra
AR ?= ar

PORTDIR ?= port
INCDIR := $(PORTDIR)/include
SRCDIR := $(PORTDIR)/src
TESTDIR ?= tests
BUILDDIR ?= build

LIBSRC := $(SRCDIR)/lzmesh_dec.c $(SRCDIR)/lzmesh_enc.c
LIBOBJ := $(patsubst $(SRCDIR)/%.c,$(BUILDDIR)/%.o,$(LIBSRC))
LIB := $(BUILDDIR)/liblzmesh.a
CLIOBJ := $(BUILDDIR)/port_cli.o
CLI := $(BUILDDIR)/port_cli

SMOKE := $(TESTDIR)/smoke_cli.sh

all: $(LIB) $(CLI)

$(BUILDDIR)/lzmesh_dec.o: $(SRCDIR)/lzmesh_dec.c $(INCDIR)/lzmesh.h
	@mkdir -p $(BUILDDIR)
	$(CC) $(CFLAGS) -I$(INCDIR) -c -o $@ $<

$(BUILDDIR)/lzmesh_enc.o: $(SRCDIR)/lzmesh_enc.c $(INCDIR)/lzmesh.h
	@mkdir -p $(BUILDDIR)
	$(CC) $(CFLAGS) -I$(INCDIR) -c -o $@ $<

$(CLIOBJ): $(SRCDIR)/port_cli.c $(INCDIR)/lzmesh.h
	@mkdir -p $(BUILDDIR)
	$(CC) $(CFLAGS) -I$(INCDIR) -c -o $@ $<

$(LIB): $(LIBOBJ)
	$(AR) rcs $@ $(LIBOBJ)

$(CLI): $(LIB) $(CLIOBJ)
	$(CC) $(CFLAGS) -o $@ $(LIBOBJ) $(CLIOBJ)

test: all
	$(MAKE) -C $(PORTDIR) unit
	@if [ -f "$(SMOKE)" ]; then sh "$(SMOKE)" "$(CLI)" "$(BUILDDIR)/cli-smoke"; \
	else echo "FAIL: no $(SMOKE)"; exit 1; fi
	@echo "ROOT-TEST-GREEN"

check: test

clean:
	rm -rf $(BUILDDIR)

.PHONY: all test check clean
