# p256-ecdlp: batched-parallel-rho-dp-v11

Clean, independent van Oorschot-Wiener parallel Pollard's-rho: `m=2^16`
walks sharing one Montgomery batch inversion per round, distinguished-point
(restart) collision detection, Montgomery CIOS arithmetic. `time_log2 =
129.747775` (score `5189911/40000`).

Fixes the three gaps that got the preceding batched attempt (`e740be81`)
rejected: (1) full-memory `2^128`-table detector -> distinguished points
(~4 instr/step detect, `~2^48` entries, `~2^55.6` bytes); (2)
Montgomery-vs-affine-x partition -> partition on the canonical
Montgomery-form x-coordinate, no per-step conversion; (3) contradicted
empirical claim + budget overshoot -> claim the required `0.39` (heuristic
`0.5441`), experiment capped at exactly budget `T`, measured rates
reported verbatim (0.512-0.560 across five curves, zero wrong).

Note: this is an independent from-scratch construction. The track frontier
(~124.656, aburan28/kaankolcu) is ~5 bits lower via a specialized
"mined-pair comb + LDEC label-table" structure with per-X precomputed
tables (huge unscored memory) that make each step ~276 cheap table-load
instructions; that advantage is structural and tied to their collaborative
package, not reachable by a clean vanilla parallel rho whose per-step floor
is ~6 field multiplications.
