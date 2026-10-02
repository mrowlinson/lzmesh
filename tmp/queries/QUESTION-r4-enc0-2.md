# QUESTION-r4-enc0-2 (oracle L0 block decisions on matrix cells)

CELL: text-256k + mixed-128k L0 enc, ORACLE side (black-box output parse).
NEED (behavior only, from oracle-produced bytes, no port internals):
(a) oracle block boundaries (ds per block from headers) vs port u20 schedule
(16385/32768/62448-repeat + TEST2 absorb): same split points?
(b) per-block kind from oracle headers: HUF-COMP / RAW / RUN counts + fo/ds
per block; any block where oracle COMPs and port RAWs (or reverse)?
(c) oracle per-block TIER-2 margin: sum(blklen+10)+1 vs n (how close to the
RAW-collapse edge on each matrix input?).
WHY: confirms keep-path is ~100% on matrix cells (bytes IDENT overall, but
per-block oracle decisions size keep-fast-path ideas: if oracle keeps every
block with margin, decline-path spend is pure overhead on these cells and a
keep-first restructure is safe-shape). Also detects schedule divergence
(boundary mismatch = port does block-count work oracle skips).
TRIED: port side mapped (u36m want/emit + R2 TRY fuse); oracle side needs a
black-box header scan I cannot run (shell EMFILE here).
EXHIBITS: none.
