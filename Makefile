# Root build — LZMESH cleanroom.
#
# Compiles the cleanroom port sources under port/src against
# port/include/lzmesh.h, then builds + runs the tests/ harness.
# Written from scratch for the root-Makefile gate. No sibling reads.
#
# Targets:
#   all    lib + CLI + test binaries
#   test   build all, run C tests + CLI smoke (nonzero exit on any FAIL)
#   check  alias of test
#   clean  remove $(BUILDDIR)
#
# Knobs: BUILDDIR (default build), TESTDIR (default tests),
# PORTDIR (default port). All outputs stay under $(BUILDDIR).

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

TEST_SRC := $(wildcard $(TESTDIR)/test_*.c)
TEST_BIN := $(patsubst $(TESTDIR)/%.c,$(BUILDDIR)/tests/%,$(TEST_SRC))
SMOKE := $(TESTDIR)/smoke_cli.sh

all: $(LIB) $(CLI) $(TEST_BIN)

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

$(BUILDDIR)/tests/%: $(TESTDIR)/%.c $(LIB)
	@mkdir -p $(BUILDDIR)/tests
	$(CC) $(CFLAGS) -I$(INCDIR) -o $@ $< $(LIB)

test: all
	@if [ -z "$(TEST_BIN)" ]; then echo "FAIL: no $(TESTDIR)/test_*.c"; exit 1; fi
	@set -e; for t in $(TEST_BIN); do ./$$t; done
	@if [ -f "$(SMOKE)" ]; then sh "$(SMOKE)" "$(CLI)" "$(BUILDDIR)/cli-smoke"; \
	else echo "FAIL: no $(SMOKE)"; exit 1; fi
	@echo "ROOT-TEST-GREEN"

check: test

clean:
	rm -rf $(BUILDDIR)

.PHONY: all test check clean
