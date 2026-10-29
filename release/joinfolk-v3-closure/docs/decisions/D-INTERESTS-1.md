# D-INTERESTS-1 — First-run interest selection (Owner ruling, 2026-10-28, pending-record → RECORDS-4)

Packet: JF-CLOSE-027. Applies to Mobile (D-14). Platform unchanged at `0619e58a`.

## Rules
1. **Placement**: registration → profile step (name; photo skippable, unchanged) → **Interests screen** → Home. Shown once per device for a newly registered account; never shown again automatically. Reachable later from Keşfet › filter sheet › "İlgi alanlarım" and Settings › "İlgi alanlarım".
2. **Unit of choice = the 13 groups** of `event_types_v1` (D-EVENT-TYPES-2a), never the 80 types. Selecting a group selects every type in it. No derived/auto-selected groups.
3. **Actions**: "Devam" (≥ 1 group selected) and "Atla". Skip = no preference = all groups. Selection count has no minimum/maximum beyond ≥ 1 for Devam.
4. **Effect**: the Keşfet list's type filter **defaults** to the stored groups. The filter mechanism itself is unchanged; the user widens/narrows from the filter sheet; "Tümü" clears the preference. Nothing else is filtered: city walls, search, event detail, shared links, invites, Etkinliklerim, host surfaces are unaffected.
5. **No content-rating mode**: there is no "conservative" flag. Groups not chosen simply do not appear in Keşfet by default. Age-restricted Events keep their existing rule (R109-1 age refusal).
6. **Storage at launch = device** (`AsyncStorage` key `jf.interests.v1` = `{ groups: string[], setAt: ISO }`, keyed by user id). No server column, no migration. Cross-device sync is P10 `INTERESTS-SYNC-1` (one `profiles` column + RPC) — not before PAYMENTS-ON.
7. **Copy (TR, ×4 translated)**: title "Nelerle ilgileniyorsun?"; sub "Keşfet'te önce bunları gösterelim. İstediğin zaman değiştirebilirsin."; chips = group labels from `event_types_v1`; buttons "Devam" (accent fill) / "Atla" (ghost). Settings/filter row: "İlgi alanlarım" with the count "(n/13)".
8. **Layout (spec §7o, tokens only)**: full-screen, header-less; title `h1` token at top safe-area + 24; sub `body` muted; chips in a wrapped grid, 12 px gaps, 44 px min height, pill radius, icon from the group's existing Phosphor icon + label; selected = accentFill background + on-accent text; unselected = surface-2 + border token; bottom bar sticky: "Atla" left (ghost), "Devam" right (accent fill), 16 px insets. Light + dark. Contrast ≥ 4.5 on both chip states.
9. **Analytics/events**: none added.
10. **Reviewer measure**: this file + the implementer's captures (light/dark, 0 / 3 / 13 selected) are the reference; there is no separate board frame (design v1.5 unchanged; v1.6 later folds the capture in).
