# p256-ecdlp: rho-xdetect-sort-v16

Batched parallel Pollard's-rho, x-coordinate collision detection by
full-memory radix sort. `time_log2 = 129.908321` (score `129908321/1000000`).

Revises `993c8068` (same construction, `129.509048`), rejected only because
its radix-sort instruction count was not complete at production width. The
sole change: the sort cost is now a **complete multiword count** over
`~2^127.8` records, itemizing every item the review flagged -- 2-word
bucket-counter increments with carry (`ADDS;ADCS`), offset write-back,
loop control, 3-word source-address progression, and 3-word byte addresses
into the `~2^133`-byte (key,pointer) arrays -- giving count sub-pass 19 +
scatter 38 = 57/record/pass x16 = 912, +18 scan = 930/record derived,
charged `1536`/record (>=65% margin). Everything else (plain history-free
walk, negation sqrt(2) from x-detection, deterministic exceptional
handling via precomputed `[2]R_j`, Montgomery CIOS, +- recovery) was
accepted in prior reviews and is unchanged.

Validated: success 0.495-0.552 at budget `T_neg`, zero wrong recoveries;
Montgomery correct for both P-256 moduli. Memory `2^135.6` bytes,
deterministic, unscored. Does not reach the frontier `~124.656` (comb/LDEC,
not transferable to a clean rho).
