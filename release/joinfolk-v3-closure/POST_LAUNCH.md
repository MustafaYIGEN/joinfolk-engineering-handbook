# POST_LAUNCH — post-launch register (JoinFolk v3 closure)

Items ruled out of the launch scope by the Owner; one line each.

- OPS-REALTIME-1 — Realtime authorization check on suspension: a postgres_changes subscription opened before suspension may stay alive up to 1 h (D-OQ-P5-BATCH-1, OQ-P5-R1-5; recorded 2026-10-21, P6-RULINGS).
- OPS-ITEM10-1 — what happens when a staff (Ops) account itself is deleted (Ops actor columns are not pseudonymized by item10) (D-OQ-P5-BATCH-1, OQ-P5-R1-7 + OQ-P5-6; recorded 2026-10-21, P6-RULINGS).
- OPS-NOTICE-1 — distinct notice type for holders of an Ops-unpublished Event (today the existing event_cancelled notice and copy) (D-OQ-P5-BATCH-1, OQ-P5-7; recorded 2026-10-21, P6-RULINGS).
- PERF-FEED-1 — get_participant_photos_feed_v3 performance on a 2 000-media Event (D-OQ-P5-BATCH-1, OQ-P5-10; recorded 2026-10-21, P6-RULINGS).
- OPS-NOTICE-137 — organizers' notice for the 10 events whose poster places #137's clean-up cleared (8 drafts: the background image to pick again; 2 archived, flagged: overlay images, snapshot unchanged), from `C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p7-r3-20261022/ORGANIZER_NOTICE_137.md` (production list = the step's `JF137_CLEARED_EVENT` NOTICE) (D-137-CLEANUP-3, OQ-P7-R2-1, R95-7, OQ-P7-R3-3; recorded 2026-10-22, P7-ACCEPT).
- DB-BACKUP-137-DROP — drop `public.jf_poster_config_backup_v1` by a post-launch migration 90 days after Packet C (OQ-P7-R2-3; recorded 2026-10-22, P7-ACCEPT).
- TOOL-REPIN-RETIRE — retire `tools/jf027-train-chain/repin_apply.mjs` after Packet C (a one-time tool; R98-1, OQ-R98-1 answered: retire; recorded 2026-10-22, P7-ACCEPT).
- DB-COMMENT-CHECKIN-P6B — the inherited mojibake comment in `checkin_ticket_v2_unsafe` is fixed by a `COMMENT ON FUNCTION` in P6-B (203), not post-launch; listed here for tracking (OQ-P7-R1-3; recorded 2026-10-22, P7-ACCEPT).
- AUTH-HOOK-1 — a hosted Auth "before user created" hook answering the server age rule (AGE_BELOW_MINIMUM / BIRTHDATE_REQUIRED) as a 4xx with its code; at launch a refused sign-up reaches the client as GoTrue's generic 500 "Database error saving new user" and the apps check first (D-AGE-16-SERVER, OQ-P67-16 answered by the Owner; recorded 2026-10-22, P67-MERGE).
