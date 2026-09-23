# R2 FLUSH 3 — task3 harness done, runs starting

- Worker diff (round2/af_worker.c vs R1): G_fullid direct-id flag in do_enc; LEVELS→full
  0xE00/0xE01/0xE05/0xE09 (fixtures valid again under full-only port); hammer sets flag;
  new cases S_ID, E_ID, E_ND_CAP_F, E_NS_LEN_F, E_CAP_F, E_EXTRA_F, E_INPLACE_F, E_OVL_F.
- Driver: WORKER→af_worker_r2, LOGDIR→round2/logs, new B9 (27-id matrix ×3 + 48 full-id edge keys = 129 keys).
- Smoke: E_ID 0xE05 port 1030 (raw) vs apple 81 (comp) — known-func shape; bare 5 → both 0;
  S_ID 0xE05 MATCH 1388428; wide 0x1DF05 → both 0; D_CAP sid104 port→1024 EQ (u6b+u6h decodes Apple streams — R1 limit #6 closing).
- Runs B1..B9 launching now.
