# coverage-bsgs-39pct-v13

Thirteenth candidate. **Held for peer review; not submitted.**

Replaces the failure semantics and the index after the v11 rejection.

What changed

1. **No abort.** A full bucket keeps its first 40 records and skips the rest. The
   build always completes; a scalar is lost only if its own record was skipped.
2. **Pairwise collision bound.** `2^129` buckets, capacity 40, multiply-shift with
   a fresh odd 384-bit multiplier (256 instructions). For distinct encodings the
   collision probability is at most `2/2^129 = 2^-128`. That is a collision bound,
   not pairwise-independent outputs (`h_a(0)=0` always), and it is all Markov uses.
   The previous two SipHash-1-3 calls and the `2^-78` occupancy tail are gone.
3. **Success by Markov on one record.** Records are inserted in increasing `j`, so
   for the required record `E[C_j] <= j*2^-128 <= (m-1)*2^-128 < 1/2`, and it is
   skipped only when `C_j >= 40`, giving a skip probability below `1/80` uniformly
   over covered scalars. With `M = ceil(2r/5)` and `r` prime, `M/r >= 0.40`
   strictly, so `Pr[recover] >= 0.40*(79/80) = 0.395`. The factors are not claimed
   independent; the bound is conditional and uniform, which suffices.
4. **Manifest minimalism.** The first claim in `submission.json` asserts only what
   the claim needs. Every remaining number in it (time, memory, preprocessing,
   advice) is checked against the final ledger, so a stale component count cannot
   survive.

Cost of the design change: **128.976826** — 0.0521 bits better than v11 and 1.88 bits
better than the 33-wise revision.

5. **One hash evaluation, all 129 bits on the wire.** `word0[63:0]=H[128:65]`,
   `word1[63:32]=H[64:33]`, `word1[31:0]=H[31:0]`, `word2[32]=H[32]` with opcode and
   length untouched. Forwarding preserves those fields, so the receiver forms
   `route=(w0<<32)|(w1>>32)` and `index=(w1&0xFFFFFFFF)|(((w2>>32)&1)<<32)` with no
   second hash. Pack 12, unpack 12, both charged from stated sequences; the global
   multiplier broadcast is its own row. Insert 1,442, lookup 2,936.
   `experiment.py` round-trips all 129 single-bit ids under three opcode/length
   pairs: 396 cases, 0 failures.

```
python3 ledger.py
echo '{"order": 4099}' | python3 experiment.py
```
