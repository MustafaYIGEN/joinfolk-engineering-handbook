# POST_LAUNCH — post-launch register (JoinFolk v3 closure)

Items ruled out of the launch scope by the Owner; one line each.

- OPS-REALTIME-1 — Realtime authorization check on suspension: a postgres_changes subscription opened before suspension may stay alive up to 1 h (D-OQ-P5-BATCH-1, OQ-P5-R1-5; recorded 2026-10-21, P6-RULINGS).
- OPS-ITEM10-1 — what happens when a staff (Ops) account itself is deleted (Ops actor columns are not pseudonymized by item10) (D-OQ-P5-BATCH-1, OQ-P5-R1-7 + OQ-P5-6; recorded 2026-10-21, P6-RULINGS).
- OPS-NOTICE-1 — distinct notice type for holders of an Ops-unpublished Event (today the existing event_cancelled notice and copy) (D-OQ-P5-BATCH-1, OQ-P5-7; recorded 2026-10-21, P6-RULINGS).
- PERF-FEED-1 — get_participant_photos_feed_v3 performance on a 2 000-media Event (D-OQ-P5-BATCH-1, OQ-P5-10; recorded 2026-10-21, P6-RULINGS).
