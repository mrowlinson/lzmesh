# Standalone clean-room LZMESH port — build notes.
#
# Toolchain: stock cc on macOS or Linux. No configure step, no third-party
# dependencies. Library sources live in src/ (added by implementer lanes);
# public API is include/lzmesh.h (stub until lanes land).
#
# Targets:
#   all        liblzmesh.a + port_cli (needs lane sources; fails loudly without)
#   port_cli   battery CLI: port_cli enc|dec <selector-hex>, stdio byte pipe
#   selftest   battery framework sanity (no codec needed; always runnable)
#   smoke      fast battery tier vs port_cli (needs built port_cli)
#   full       full 77-seed battery tier (needs ORACLE_LIB + port_cli)
#   unit       fast C unit tests over the public API (nonzero exit on FAIL)
#   bench      in-process throughput harness over the pinned corpus
#              (needs bench/corpus/*; see bench/README.md)
#   bench-corpus  regenerate the pinned corpus (byte-identical; fails if not)
#   clean      remove build artifacts

CC ?= cc
CFLAGS ?= -O2 -std=c11 -Wall -Wextra -Iinclude
# P3-N2: LZMESH_SCALAR=1 (make var) forces scalar codec paths (NEON off).
ifdef LZMESH_SCALAR
CFLAGS += -DLZMESH_SCALAR=$(LZMESH_SCALAR)
endif
AR ?= ar

SRC := $(wildcard src/*.c)
OBJ := $(SRC:.c=.o)
LIB := liblzmesh.a

BATTERY := tests/battery/battery.py
# Prebuilt oracle stays in tmp scratch (never committed here); override with ORACLE=.
ORACLE ?= ../tmp/portrepo/oracle_probe
PORT ?= ./port_cli

all: $(LIB) port_cli

$(LIB): $(OBJ)
	@if [ -z "$(LIBOBJ)" ]; then \
		echo "no lane sources yet: src/*.c empty (implementers add them)"; \
		exit 1; \
	fi
	$(AR) rcs $@ $(LIBOBJ)

LIBOBJ := $(filter-out src/port_cli.o,$(OBJ))
port_cli: $(OBJ)
	$(CC) $(CFLAGS) -o $@ $(LIBOBJ) src/port_cli.o

src/%.o: src/%.c include/lzmesh.h
	$(CC) $(CFLAGS) -c -o $@ $<

# Always runnable: loopback adapters, zero codec involved.
selftest:
	python3 $(BATTERY) --selftest

# Needs built port_cli. Oracle build selectable via ORACLE_LIB env.
smoke: port_cli
	python3 $(BATTERY) --oracle $(ORACLE) --port $(PORT) \
		--out results/smoke --tier smoke

full: port_cli
	python3 $(BATTERY) --oracle $(ORACLE) --port $(PORT) \
		--out results/full --tier full --selectors e00,e01,e05,e09

# Stage-6 unithuff: every tests/unit/test_*.c builds to a same-dir binary
# linked against the port library; each binary exits nonzero on any FAIL
# (XFAIL/XPASS lines never fail the gate). Run from the repo root so the
# e00-vector fixtures resolve under tests/unit/vectors/.
UNIT_SRC := $(wildcard tests/unit/test_*.c)
UNIT_BIN := $(UNIT_SRC:.c=)
unit: $(LIB) $(UNIT_BIN)
	set -e; for t in $(UNIT_BIN); do ./$$t; done

tests/unit/test_%: tests/unit/test_%.c $(LIB)
	$(CC) $(CFLAGS) -o $@ $< $(LIB)

BENCH := bench/bench
BENCH_REPS ?= 7
CORPUS := $(wildcard bench/corpus/*.bin)

$(BENCH): bench/bench.c $(LIB)
	$(CC) $(CFLAGS) -o $@ $< $(LIB)

# In-process timing (O5): one TSV row per rep sample on stdout.
bench: $(LIB) $(BENCH)
	@if [ -z "$(CORPUS)" ]; then \
		echo "no corpus: run 'make bench-corpus' first"; exit 1; fi
	./$(BENCH) -n $(BENCH_REPS) $(CORPUS)

bench-corpus:
	python3 bench/mkcorpus.py bench/corpus
	python3 bench/mkcorpus.py --check bench/corpus

clean:
	rm -f $(OBJ) src/port_cli.o $(LIB) port_cli $(UNIT_BIN) $(BENCH)
	rm -rf results tmp-selftest-*

.PHONY: all selftest smoke full unit bench bench-corpus clean
