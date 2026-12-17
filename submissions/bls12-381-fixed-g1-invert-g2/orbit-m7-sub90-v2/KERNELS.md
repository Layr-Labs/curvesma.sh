# Line-by-Line Scalar ARMv8.0-A Kernel Schedules & Synchronous Fixed-Clock $P = 2^{49}$ Direct-1D Proth-$2^{85}$ BPC Hypercube Specification (`bls12-381-fixed-g1-invert-g2`)

This document provides **literal, 100%-inlined, single-instruction scalar ARMv8.0-A schedules** (general-purpose 64-bit integer registers `x0..x30` + `sp` only; zero SIMD, NEON, or FP instructions; zero wrapper gluing; zero multi-instruction lines) for every dominant computational and coordination kernel charged in `ledger_recq.py`, together with the **pure protected-model** $P = 2^{49}$ **synchronous fixed-clock parallel word-RAM** specification under `classical-group-work-v2` (**zero abstract bank-select instructions, zero 2D bivariate doubling or 2D carry, zero spin-wait loops, explicit 3-pass running-twiddle Bailey NTT, Direct Explicit CRT7 with single-shot 506-bit Barrett reduction mod `BLS_P`, and 3 disjoint 48B routing buffers with zero aliasing**).

Every tagged `<!-- SCHEDULE: name -->` block below (`22` schedules total, including `fp381_cios_mul`, `fwd7_mod_q`, and `explicit_crt7_barrett506_arm64`) is **parsed directly from this file and executed instruction-for-instruction** by our pure-Python scalar ARMv8.0-A interpreter `arm64_exec_schedule` in `arm64_vm_recq.py` (invoked by `evidence_recq.py` on real byte buffers and random Proth-122 / Crandall-$q_{192}$ / `BLS_P` / 48B data), asserting 100% bit-exact functional equivalence AND asserting that **every charged cost parameter in `ledger_recq.py` for both `(a1)` and `(a3)` is $\ge$ its VM-measured dynamic instruction count**.

---

## 1. Synchronous Fixed-Clock Parallel Word-RAM Model ($P = 2^{49}$ Scalar ARMv8.0-A Cores)

- **Standard Synchronous Fixed-Clock Architecture:** $P = 2^{49} = \texttt{562,949,953,421,312}$ identical ordinary 64-bit scalar ARMv8.0-A processors indexed in standard binary order (`node_id` $\in \{0, 1\}^{49}$) as a 49-dimensional binary hypercube driven by a common synchronous clock. Within every `8,192`-word phase, all processors execute identical branchless basic blocks; every communication phase executes explicit `tx_seq`/`rx_ack` edge-slot headers in bulk `ldp`/`stp` transfers (`4 Ir/word-hop`, VM-executed `3.0039 Ir/word-hop`) plus an explicit 49-dimensional global butterfly barrier (`2,000 Ir/node/phase`, VM-executed `980 Ir`). All instructions across all $P$ processors are summed explicitly per `classical-group-work-v2`.
- **Per-Node Native 48-Bit VA (`<= 177.13 TiB << 256 TiB`):** Peak memory on any processor (Phase 5 hash-routing across **3 disjoint 48B buffers** `cur`, `next`, `send_buf` = `3 * 1.25 * mu = 3.75 * mu`, zero aliasing!) is **`194,755,308,370,976 B` $\le$ `177.13 TiB`** (strictly ceiling-rounded UP: `177.12896... TiB <= 177.13 TiB`, `2^47.4687 B`), strictly below standard ARMv8.0-A 48-bit VA (`256 TiB = 2^48 B`).
- **Direct-1D `u_hi`-First 2-Swap, 3-Pass Half-Array BPC Routing (`25 + 24 = 49` Dims):** Cyclic index placement $n = 2^{49}\mathrm{loc} + 2^{24} u_{\text{hi}} + u_{\text{lo}}$ executes every Direct-1D Proth-$2^{85}$ NTT in 3 local passes separated by Swap 1 (dims `24..48`, `25` dims — `u_hi` first) and Swap 2 (dims `0..23`, `24` dims — `u_lo` second), totaling `49` word-hops (`49 * 4 = 196 Ir/elem`) + `2 * 62 = 124 Ir/elem` explicitly charged on-the-fly diagonal twiddles + `3 * 88 = 264 Ir/elem` explicit 3-pass lazy running-twiddle Bailey overhead + `2,000 Ir/node/phase` 49-D butterfly barriers.

---

## 2. VM-Executed Literal Line-by-Line Scalar ARMv8.0-A Schedules (`22` Schedules)

### Schedule A: Proth-$2^{85}$ Arithmetic (`mont122_mul_lazy` `27` Insns, `mont122_mul` `31` Insns, `mod122_add` `6` Insns, `mod122_sub` `7` Insns)

<!-- SCHEDULE: mont122_mul_lazy -->
```text
 1: mul    x5, x0, x2
 2: umulh  x6, x0, x2
 3: mul    x7, x0, x3
 4: umulh  x8, x0, x3
 5: mul    x9, x1, x2
 6: umulh  x10, x1, x2
 7: mul    x11, x1, x3
 8: umulh  x12, x1, x3
 9: adds   x6, x6, x7
10: adcs   x8, x8, x11
11: adc    x12, x12, xzr
12: adds   x6, x6, x9
13: adcs   x8, x8, x10
14: adc    x9, x12, xzr
15: neg    x11, x5
16: mul    x12, x11, x4
17: umulh  x13, x11, x4
18: adds   xzr, x5, x11
19: adcs   x6, x6, x12
20: adcs   x8, x8, x13
21: adc    x9, x9, xzr
22: neg    x11, x6
23: mul    x12, x11, x4
24: umulh  x13, x11, x4
25: adds   xzr, x6, x11
26: adcs   x8, x8, x12
27: adc    x9, x9, x13
```

<!-- SCHEDULE: mont122_mul -->
```text
 1: mul    x5, x0, x2
 2: umulh  x6, x0, x2
 3: mul    x7, x0, x3
 4: umulh  x8, x0, x3
 5: mul    x9, x1, x2
 6: umulh  x10, x1, x2
 7: mul    x11, x1, x3
 8: umulh  x12, x1, x3
 9: adds   x6, x6, x7
10: adcs   x8, x8, x11
11: adc    x12, x12, xzr
12: adds   x6, x6, x9
13: adcs   x8, x8, x10
14: adc    x9, x12, xzr
15: neg    x11, x5
16: mul    x12, x11, x4
17: umulh  x13, x11, x4
18: adds   xzr, x5, x11
19: adcs   x6, x6, x12
20: adcs   x8, x8, x13
21: adc    x9, x9, xzr
22: neg    x11, x6
23: mul    x12, x11, x4
24: umulh  x13, x11, x4
25: adds   xzr, x6, x11
26: adcs   x8, x8, x12
27: adc    x9, x9, x13
28: subs   x12, x8, #1
29: sbcs   x13, x9, x4
30: csel   x0, x12, x8, hs
31: csel   x1, x13, x9, hs
```

<!-- SCHEDULE: mod122_add -->
```text
1: adds   x5, x0, x2
2: adc    x6, x1, x3
3: subs   x7, x5, #1
4: sbcs   x8, x6, x4
5: csel   x0, x7, x5, hs
6: csel   x1, x8, x6, hs
```

<!-- SCHEDULE: mod122_sub -->
```text
1: subs   x5, x0, x2
2: sbcs   x6, x1, x3
3: sbc    x9, xzr, xzr
4: and    x7, x9, #1
5: and    x8, x9, x4
6: adds   x0, x5, x7
7: adc    x1, x6, x8
```

### Schedule B: 100%-Inlined Harvey-Lazy NTT Butterflies & Lazy Running-Twiddle Bailey (`ZERO` Wrapper Gluing)

1. **`rad8_harvey_lazy_dit` (`480` Exact VM Insns / `12` r2-Bflies = `40.0000 -> 40 Ir/r2-bfly`, leftover `pass_bits % 3` stages explicitly charged at `rad2_harvey_lazy_dit = 48 Ir`):** 100%-inlined 11-mul Harvey-Lazy Radix-8 DIT (`7` outer twiddles + `2` $J$-muls + `2` $C_\pm = (W_8 \pm W_8^3)/2$ muls, explicit `[sp, #off]` spills, every output verified `< 4q` with VM max ratio `3.4411 < 4.000`).

<!-- SCHEDULE: rad8_harvey_lazy_dit -->
```text
  1: ldp    x0, x1, [x21]
  2: ldp    x2, x3, [x27, #16]
  3: mul    x5, x0, x2
  4: umulh  x6, x0, x2
  5: mul    x7, x0, x3
  6: umulh  x8, x0, x3
  7: mul    x9, x1, x2
  8: umulh  x10, x1, x2
  9: mul    x11, x1, x3
 10: umulh  x12, x1, x3
 11: adds   x6, x6, x7
 12: adcs   x8, x8, x11
 13: adc    x12, x12, xzr
 14: adds   x6, x6, x9
 15: adcs   x8, x8, x10
 16: adc    x9, x12, xzr
 17: neg    x11, x5
 18: mul    x12, x11, x4
 19: umulh  x13, x11, x4
 20: adds   xzr, x5, x11
 21: adcs   x6, x6, x12
 22: adcs   x8, x8, x13
 23: adc    x9, x9, xzr
 24: neg    x11, x6
 25: mul    x12, x11, x4
 26: umulh  x13, x11, x4
 27: adds   xzr, x6, x11
 28: adcs   x14, x8, x12
 29: adc    x15, x9, x13
 30: ldp    x0, x1, [x25]
 31: ldp    x2, x3, [x27, #80]
 32: mul    x5, x0, x2
 33: umulh  x6, x0, x2
 34: mul    x7, x0, x3
 35: umulh  x8, x0, x3
 36: mul    x9, x1, x2
 37: umulh  x10, x1, x2
 38: mul    x11, x1, x3
 39: umulh  x12, x1, x3
 40: adds   x6, x6, x7
 41: adcs   x8, x8, x11
 42: adc    x12, x12, xzr
 43: adds   x6, x6, x9
 44: adcs   x8, x8, x10
 45: adc    x9, x12, xzr
 46: neg    x11, x5
 47: mul    x12, x11, x4
 48: umulh  x13, x11, x4
 49: adds   xzr, x5, x11
 50: adcs   x6, x6, x12
 51: adcs   x8, x8, x13
 52: adc    x9, x9, xzr
 53: neg    x11, x6
 54: mul    x12, x11, x4
 55: umulh  x13, x11, x4
 56: adds   xzr, x6, x11
 57: adcs   x8, x8, x12
 58: adc    x9, x9, x13
 59: adds   x0, x14, x8
 60: adc    x1, x15, x9
 61: subs   x10, x0, x29
 62: sbcs   x11, x1, x30
 63: csel   x0, x10, x0, hs
 64: csel   x1, x11, x1, hs
 65: stp    x0, x1, [sp]
 66: adds   x12, x14, x29
 67: adc    x13, x15, x30
 68: subs   x0, x12, x8
 69: sbc    x1, x13, x9
 70: ldp    x2, x3, [x28]
 71: mul    x5, x0, x2
 72: umulh  x6, x0, x2
 73: mul    x7, x0, x3
 74: umulh  x8, x0, x3
 75: mul    x9, x1, x2
 76: umulh  x10, x1, x2
 77: mul    x11, x1, x3
 78: umulh  x12, x1, x3
 79: adds   x6, x6, x7
 80: adcs   x8, x8, x11
 81: adc    x12, x12, xzr
 82: adds   x6, x6, x9
 83: adcs   x8, x8, x10
 84: adc    x9, x12, xzr
 85: neg    x11, x5
 86: mul    x12, x11, x4
 87: umulh  x13, x11, x4
 88: adds   xzr, x5, x11
 89: adcs   x6, x6, x12
 90: adcs   x8, x8, x13
 91: adc    x9, x9, xzr
 92: neg    x11, x6
 93: mul    x12, x11, x4
 94: umulh  x13, x11, x4
 95: adds   xzr, x6, x11
 96: adcs   x14, x8, x12
 97: adc    x15, x9, x13
 98: ldp    x16, x17, [x19]
 99: subs   x10, x16, x29
100: sbcs   x11, x17, x30
101: csel   x16, x10, x16, hs
102: csel   x17, x11, x17, hs
103: ldp    x0, x1, [x23]
104: ldp    x2, x3, [x27, #48]
105: mul    x5, x0, x2
106: umulh  x6, x0, x2
107: mul    x7, x0, x3
108: umulh  x8, x0, x3
109: mul    x9, x1, x2
110: umulh  x10, x1, x2
111: mul    x11, x1, x3
112: umulh  x12, x1, x3
113: adds   x6, x6, x7
114: adcs   x8, x8, x11
115: adc    x12, x12, xzr
116: adds   x6, x6, x9
117: adcs   x8, x8, x10
118: adc    x9, x12, xzr
119: neg    x11, x5
120: mul    x12, x11, x4
121: umulh  x13, x11, x4
122: adds   xzr, x5, x11
123: adcs   x6, x6, x12
124: adcs   x8, x8, x13
125: adc    x9, x9, xzr
126: neg    x11, x6
127: mul    x12, x11, x4
128: umulh  x13, x11, x4
129: adds   xzr, x6, x11
130: adcs   x8, x8, x12
131: adc    x9, x9, x13
132: adds   x12, x16, x29
133: adc    x13, x17, x30
134: subs   x0, x12, x8
135: sbc    x1, x13, x9
136: subs   x10, x0, x29
137: sbcs   x11, x1, x30
138: csel   x0, x10, x0, hs
139: csel   x1, x11, x1, hs
140: adds   x2, x0, x14
141: adc    x3, x1, x15
142: subs   x10, x2, x29
143: sbcs   x11, x3, x30
144: csel   x2, x10, x2, hs
145: csel   x3, x11, x3, hs
146: stp    x2, x3, [sp, #16]
147: adds   x12, x0, x29
148: adc    x13, x1, x30
149: subs   x2, x12, x14
150: sbc    x3, x13, x15
151: subs   x10, x2, x29
152: sbcs   x11, x3, x30
153: csel   x2, x10, x2, hs
154: csel   x3, x11, x3, hs
155: stp    x2, x3, [sp, #32]
156: adds   x0, x16, x8
157: adc    x1, x17, x9
158: subs   x10, x0, x29
159: sbcs   x11, x1, x30
160: csel   x0, x10, x0, hs
161: csel   x1, x11, x1, hs
162: ldp    x14, x15, [sp]
163: adds   x2, x0, x14
164: adc    x3, x1, x15
165: subs   x10, x2, x29
166: sbcs   x11, x3, x30
167: csel   x2, x10, x2, hs
168: csel   x3, x11, x3, hs
169: stp    x2, x3, [sp]
170: adds   x12, x0, x29
171: adc    x13, x1, x30
172: subs   x2, x12, x14
173: sbc    x3, x13, x15
174: subs   x10, x2, x29
175: sbcs   x11, x3, x30
176: csel   x2, x10, x2, hs
177: csel   x3, x11, x3, hs
178: stp    x2, x3, [sp, #48]
179: ldp    x0, x1, [x22]
180: ldp    x2, x3, [x27, #32]
181: mul    x5, x0, x2
182: umulh  x6, x0, x2
183: mul    x7, x0, x3
184: umulh  x8, x0, x3
185: mul    x9, x1, x2
186: umulh  x10, x1, x2
187: mul    x11, x1, x3
188: umulh  x12, x1, x3
189: adds   x6, x6, x7
190: adcs   x8, x8, x11
191: adc    x12, x12, xzr
192: adds   x6, x6, x9
193: adcs   x8, x8, x10
194: adc    x9, x12, xzr
195: neg    x11, x5
196: mul    x12, x11, x4
197: umulh  x13, x11, x4
198: adds   xzr, x5, x11
199: adcs   x6, x6, x12
200: adcs   x8, x8, x13
201: adc    x9, x9, xzr
202: neg    x11, x6
203: mul    x12, x11, x4
204: umulh  x13, x11, x4
205: adds   xzr, x6, x11
206: adcs   x16, x8, x12
207: adc    x17, x9, x13
208: ldp    x0, x1, [x26]
209: ldp    x2, x3, [x27, #96]
210: mul    x5, x0, x2
211: umulh  x6, x0, x2
212: mul    x7, x0, x3
213: umulh  x8, x0, x3
214: mul    x9, x1, x2
215: umulh  x10, x1, x2
216: mul    x11, x1, x3
217: umulh  x12, x1, x3
218: adds   x6, x6, x7
219: adcs   x8, x8, x11
220: adc    x12, x12, xzr
221: adds   x6, x6, x9
222: adcs   x8, x8, x10
223: adc    x9, x12, xzr
224: neg    x11, x5
225: mul    x12, x11, x4
226: umulh  x13, x11, x4
227: adds   xzr, x5, x11
228: adcs   x6, x6, x12
229: adcs   x8, x8, x13
230: adc    x9, x9, xzr
231: neg    x11, x6
232: mul    x12, x11, x4
233: umulh  x13, x11, x4
234: adds   xzr, x6, x11
235: adcs   x8, x8, x12
236: adc    x9, x9, x13
237: adds   x12, x16, x29
238: adc    x13, x17, x30
239: subs   x0, x12, x8
240: sbc    x1, x13, x9
241: subs   x10, x0, x29
242: sbcs   x11, x1, x30
243: csel   x0, x10, x0, hs
244: csel   x1, x11, x1, hs
245: stp    x0, x1, [sp, #80]
246: adds   x16, x16, x8
247: adc    x17, x17, x9
248: subs   x10, x16, x29
249: sbcs   x11, x17, x30
250: csel   x16, x10, x16, hs
251: csel   x17, x11, x17, hs
252: ldp    x0, x1, [x24]
253: ldp    x2, x3, [x27, #64]
254: mul    x5, x0, x2
255: umulh  x6, x0, x2
256: mul    x7, x0, x3
257: umulh  x8, x0, x3
258: mul    x9, x1, x2
259: umulh  x10, x1, x2
260: mul    x11, x1, x3
261: umulh  x12, x1, x3
262: adds   x6, x6, x7
263: adcs   x8, x8, x11
264: adc    x12, x12, xzr
265: adds   x6, x6, x9
266: adcs   x8, x8, x10
267: adc    x9, x12, xzr
268: neg    x11, x5
269: mul    x12, x11, x4
270: umulh  x13, x11, x4
271: adds   xzr, x5, x11
272: adcs   x6, x6, x12
273: adcs   x8, x8, x13
274: adc    x9, x9, xzr
275: neg    x11, x6
276: mul    x12, x11, x4
277: umulh  x13, x11, x4
278: adds   xzr, x6, x11
279: adcs   x14, x8, x12
280: adc    x15, x9, x13
281: ldp    x0, x1, [x20]
282: ldp    x2, x3, [x27], #112
283: mul    x5, x0, x2
284: umulh  x6, x0, x2
285: mul    x7, x0, x3
286: umulh  x8, x0, x3
287: mul    x9, x1, x2
288: umulh  x10, x1, x2
289: mul    x11, x1, x3
290: umulh  x12, x1, x3
291: adds   x6, x6, x7
292: adcs   x8, x8, x11
293: adc    x12, x12, xzr
294: adds   x6, x6, x9
295: adcs   x8, x8, x10
296: adc    x9, x12, xzr
297: neg    x11, x5
298: mul    x12, x11, x4
299: umulh  x13, x11, x4
300: adds   xzr, x5, x11
301: adcs   x6, x6, x12
302: adcs   x8, x8, x13
303: adc    x9, x9, xzr
304: neg    x11, x6
305: mul    x12, x11, x4
306: umulh  x13, x11, x4
307: adds   xzr, x6, x11
308: adcs   x8, x8, x12
309: adc    x9, x9, x13
310: adds   x12, x8, x29
311: adc    x13, x9, x30
312: subs   x0, x12, x14
313: sbc    x1, x13, x15
314: subs   x10, x0, x29
315: sbcs   x11, x1, x30
316: csel   x0, x10, x0, hs
317: csel   x1, x11, x1, hs
318: stp    x0, x1, [sp, #64]
319: adds   x14, x8, x14
320: adc    x15, x9, x15
321: subs   x10, x14, x29
322: sbcs   x11, x15, x30
323: csel   x14, x10, x14, hs
324: csel   x15, x11, x15, hs
325: adds   x2, x14, x16
326: adc    x3, x15, x17
327: subs   x10, x2, x29
328: sbcs   x11, x3, x30
329: csel   x2, x10, x2, hs
330: csel   x3, x11, x3, hs
331: ldp    x0, x1, [sp]
332: adds   x5, x0, x2
333: adc    x6, x1, x3
334: stp    x5, x6, [x19], #16
335: adds   x12, x0, x29
336: adc    x13, x1, x30
337: subs   x5, x12, x2
338: sbc    x6, x13, x3
339: stp    x5, x6, [x23], #16
340: adds   x12, x14, x29
341: adc    x13, x15, x30
342: subs   x0, x12, x16
343: sbc    x1, x13, x17
344: ldp    x2, x3, [x28]
345: mul    x5, x0, x2
346: umulh  x6, x0, x2
347: mul    x7, x0, x3
348: umulh  x8, x0, x3
349: mul    x9, x1, x2
350: umulh  x10, x1, x2
351: mul    x11, x1, x3
352: umulh  x12, x1, x3
353: adds   x6, x6, x7
354: adcs   x8, x8, x11
355: adc    x12, x12, xzr
356: adds   x6, x6, x9
357: adcs   x8, x8, x10
358: adc    x9, x12, xzr
359: neg    x11, x5
360: mul    x12, x11, x4
361: umulh  x13, x11, x4
362: adds   xzr, x5, x11
363: adcs   x6, x6, x12
364: adcs   x8, x8, x13
365: adc    x9, x9, xzr
366: neg    x11, x6
367: mul    x12, x11, x4
368: umulh  x13, x11, x4
369: adds   xzr, x6, x11
370: adcs   x8, x8, x12
371: adc    x9, x9, x13
372: ldp    x0, x1, [sp, #48]
373: adds   x5, x0, x8
374: adc    x6, x1, x9
375: stp    x5, x6, [x21], #16
376: adds   x12, x0, x29
377: adc    x13, x1, x30
378: subs   x5, x12, x8
379: sbc    x6, x13, x9
380: stp    x5, x6, [x25], #16
381: ldp    x14, x15, [sp, #64]
382: ldp    x16, x17, [sp, #80]
383: adds   x0, x14, x16
384: adc    x1, x15, x17
385: ldp    x2, x3, [x28, #16]
386: mul    x5, x0, x2
387: umulh  x6, x0, x2
388: mul    x7, x0, x3
389: umulh  x8, x0, x3
390: mul    x9, x1, x2
391: umulh  x10, x1, x2
392: mul    x11, x1, x3
393: umulh  x12, x1, x3
394: adds   x6, x6, x7
395: adcs   x8, x8, x11
396: adc    x12, x12, xzr
397: adds   x6, x6, x9
398: adcs   x8, x8, x10
399: adc    x9, x12, xzr
400: neg    x11, x5
401: mul    x12, x11, x4
402: umulh  x13, x11, x4
403: adds   xzr, x5, x11
404: adcs   x6, x6, x12
405: adcs   x8, x8, x13
406: adc    x9, x9, xzr
407: neg    x11, x6
408: mul    x12, x11, x4
409: umulh  x13, x11, x4
410: adds   xzr, x6, x11
411: adcs   x8, x8, x12
412: adc    x9, x9, x13
413: stp    x8, x9, [sp]
414: adds   x12, x14, x29
415: adc    x13, x15, x30
416: subs   x0, x12, x16
417: sbc    x1, x13, x17
418: ldp    x2, x3, [x28, #32]
419: mul    x5, x0, x2
420: umulh  x6, x0, x2
421: mul    x7, x0, x3
422: umulh  x8, x0, x3
423: mul    x9, x1, x2
424: umulh  x10, x1, x2
425: mul    x11, x1, x3
426: umulh  x12, x1, x3
427: adds   x6, x6, x7
428: adcs   x8, x8, x11
429: adc    x12, x12, xzr
430: adds   x6, x6, x9
431: adcs   x8, x8, x10
432: adc    x9, x12, xzr
433: neg    x11, x5
434: mul    x12, x11, x4
435: umulh  x13, x11, x4
436: adds   xzr, x5, x11
437: adcs   x6, x6, x12
438: adcs   x8, x8, x13
439: adc    x9, x9, xzr
440: neg    x11, x6
441: mul    x12, x11, x4
442: umulh  x13, x11, x4
443: adds   xzr, x6, x11
444: adcs   x8, x8, x12
445: adc    x9, x9, x13
446: ldp    x14, x15, [sp]
447: adds   x2, x14, x8
448: adc    x3, x15, x9
449: subs   x10, x2, x29
450: sbcs   x11, x3, x30
451: csel   x2, x10, x2, hs
452: csel   x3, x11, x3, hs
453: ldp    x0, x1, [sp, #16]
454: adds   x5, x0, x2
455: adc    x6, x1, x3
456: stp    x5, x6, [x20], #16
457: adds   x12, x0, x29
458: adc    x13, x1, x30
459: subs   x5, x12, x2
460: sbc    x6, x13, x3
461: stp    x5, x6, [x24], #16
462: adds   x12, x14, x29
463: adc    x13, x15, x30
464: subs   x2, x12, x8
465: sbc    x3, x13, x9
466: subs   x10, x2, x29
467: sbcs   x11, x3, x30
468: csel   x2, x10, x2, hs
469: csel   x3, x11, x3, hs
470: ldp    x0, x1, [sp, #32]
471: adds   x5, x0, x2
472: adc    x6, x1, x3
473: stp    x5, x6, [x22], #16
474: adds   x12, x0, x29
475: adc    x13, x1, x30
476: subs   x5, x12, x2
477: sbc    x6, x13, x3
478: stp    x5, x6, [x26], #16
479: subs   x18, x18, #1
480: b.ne   rad8_loop
```

2. **`rad2_harvey_lazy_dit` (`44` Exact VM Insns -> Charged `48 Ir/r2-bfly` for `(a3)` Zero-Table Stress Test):**

<!-- SCHEDULE: rad2_harvey_lazy_dit -->
```text
 1: ldp    x0, x1, [x20]
 2: ldp    x2, x3, [x21], #16
 3: mul    x5, x0, x2
 4: umulh  x6, x0, x2
 5: mul    x7, x0, x3
 6: umulh  x8, x0, x3
 7: mul    x9, x1, x2
 8: umulh  x10, x1, x2
 9: mul    x11, x1, x3
10: umulh  x12, x1, x3
11: adds   x6, x6, x7
12: adcs   x8, x8, x11
13: adc    x12, x12, xzr
14: adds   x6, x6, x9
15: adcs   x8, x8, x10
16: adc    x9, x12, xzr
17: neg    x11, x5
18: mul    x12, x11, x4
19: umulh  x13, x11, x4
20: adds   xzr, x5, x11
21: adcs   x6, x6, x12
22: adcs   x8, x8, x13
23: adc    x9, x9, xzr
24: neg    x11, x6
25: mul    x12, x11, x4
26: umulh  x13, x11, x4
27: adds   xzr, x6, x11
28: adcs   x8, x8, x12
29: adc    x9, x9, x13
30: ldp    x14, x15, [x19]
31: subs   x10, x14, x29
32: sbcs   x11, x15, x30
33: csel   x14, x10, x14, hs
34: csel   x15, x11, x15, hs
35: adds   x5, x14, x8
36: adc    x6, x15, x9
37: stp    x5, x6, [x19], #16
38: adds   x12, x14, x29
39: adc    x13, x15, x30
40: subs   x5, x12, x8
41: sbc    x6, x13, x9
42: stp    x5, x6, [x20], #16
43: subs   x18, x18, #1
44: b.ne   rad2_loop
```

3. **`bailey_lazy_running_twiddle` (`62` Exact VM Insns + `24` Local Transpose/Digit-Rev = `86 -> 88 Ir/Pass`, Charged $\times 3 = 264$ Ir/Elem for $\log N > 49$):**

<!-- SCHEDULE: bailey_lazy_running_twiddle -->
```text
 1: ldp    x0, x1, [x19]
 2: mul    x5, x0, x2
 3: umulh  x6, x0, x2
 4: mul    x7, x0, x3
 5: umulh  x8, x0, x3
 6: mul    x9, x1, x2
 7: umulh  x10, x1, x2
 8: mul    x11, x1, x3
 9: umulh  x12, x1, x3
10: adds   x6, x6, x7
11: adcs   x8, x8, x11
12: adc    x12, x12, xzr
13: adds   x6, x6, x9
14: adcs   x8, x8, x10
15: adc    x9, x12, xzr
16: neg    x11, x5
17: mul    x12, x11, x4
18: umulh  x13, x11, x4
19: adds   xzr, x5, x11
20: adcs   x6, x6, x12
21: adcs   x8, x8, x13
22: adc    x9, x9, xzr
23: neg    x11, x6
24: mul    x12, x11, x4
25: umulh  x13, x11, x4
26: adds   xzr, x6, x11
27: adcs   x8, x8, x12
28: adc    x9, x9, x13
29: stp    x8, x9, [x19], #16
30: mov    x0, x22
31: mov    x1, x23
32: mul    x5, x0, x2
33: umulh  x6, x0, x2
34: mul    x7, x0, x3
35: umulh  x8, x0, x3
36: mul    x9, x1, x2
37: umulh  x10, x1, x2
38: mul    x11, x1, x3
39: umulh  x12, x1, x3
40: adds   x6, x6, x7
41: adcs   x8, x8, x11
42: adc    x12, x12, xzr
43: adds   x6, x6, x9
44: adcs   x8, x8, x10
45: adc    x9, x12, xzr
46: neg    x11, x5
47: mul    x12, x11, x4
48: umulh  x13, x11, x4
49: adds   xzr, x5, x11
50: adcs   x6, x6, x12
51: adcs   x8, x8, x13
52: adc    x9, x9, xzr
53: neg    x11, x6
54: mul    x12, x11, x4
55: umulh  x13, x11, x4
56: adds   xzr, x6, x11
57: adcs   x8, x8, x12
58: adc    x9, x9, x13
59: mov    x2, x8
60: mov    x3, x9
61: subs   x18, x18, #1
62: b.ne   tw_loop
```

### Schedule C: Direct-1D `u_hi`-First BPC Hypercube Communication, Diagonal Twiddles, 49-Dim Barrier, and Cyclic Fold

1. **`bpc_bulk_swap` (`6` Insns / `2` Words = `3.0039 -> 4 Ir/Word-Hop`, `49` Word-Hops = `196 Ir/Elem`):**

<!-- SCHEDULE: bpc_bulk_swap -->
```text
1: ldp    x5, x6, [x0], #16
2: stp    x5, x6, [x1], #16
3: ldp    x7, x8, [x2], #16
4: stp    x7, x8, [x3], #16
5: subs   x4, x4, #1
6: b.ne   bpc_bulk_loop
```

2. **`bpc_diag_twiddle` (`62` Exact VM Insns -> Charged `2 * 31 = 62 Ir/Swap`, `124 Ir` for 2 Swaps):**

<!-- SCHEDULE: bpc_diag_twiddle -->
```text
 1: ldp    x0, x1, [x19]
 2: mul    x5, x0, x2
 3: umulh  x6, x0, x2
 4: mul    x7, x0, x3
 5: umulh  x8, x0, x3
 6: mul    x9, x1, x2
 7: umulh  x10, x1, x2
 8: mul    x11, x1, x3
 9: umulh  x12, x1, x3
10: adds   x6, x6, x7
11: adcs   x8, x8, x11
12: adc    x12, x12, xzr
13: adds   x6, x6, x9
14: adcs   x8, x8, x10
15: adc    x9, x12, xzr
16: neg    x11, x5
17: mul    x12, x11, x4
18: umulh  x13, x11, x4
19: adds   xzr, x5, x11
20: adcs   x6, x6, x12
21: adcs   x8, x8, x13
22: adc    x9, x9, xzr
23: neg    x11, x6
24: mul    x12, x11, x4
25: umulh  x13, x11, x4
26: adds   xzr, x6, x11
27: adcs   x8, x8, x12
28: adc    x9, x9, x13
29: stp    x8, x9, [x19], #16
30: mov    x0, x22
31: mov    x1, x23
32: mul    x5, x0, x2
33: umulh  x6, x0, x2
34: mul    x7, x0, x3
35: umulh  x8, x0, x3
36: mul    x9, x1, x2
37: umulh  x10, x1, x2
38: mul    x11, x1, x3
39: umulh  x12, x1, x3
40: adds   x6, x6, x7
41: adcs   x8, x8, x11
42: adc    x12, x12, xzr
43: adds   x6, x6, x9
44: adcs   x8, x8, x10
45: adc    x9, x12, xzr
46: neg    x11, x5
47: mul    x12, x11, x4
48: umulh  x13, x11, x4
49: adds   xzr, x5, x11
50: adcs   x6, x6, x12
51: adcs   x8, x8, x13
52: adc    x9, x9, xzr
53: neg    x11, x6
54: mul    x12, x11, x4
55: umulh  x13, x11, x4
56: adds   xzr, x6, x11
57: adcs   x8, x8, x12
58: adc    x9, x9, x13
59: mov    x2, x8
60: mov    x3, x9
61: subs   x18, x18, #1
62: b.ne   tw_loop
```

3. **`global_barrier_step` (`20` Insns $\times 49$ Dims = `980 -> 2,000 Ir/Node/Phase`):**

<!-- SCHEDULE: global_barrier_step -->
```text
 1: lsl    x5, x10, #4
 2: add    x6, x0, x5
 3: add    x7, x1, x5
 4: add    x8, x2, #1
 5: str    x8, [x6]
 6: ldr    x9, [x7]
 7: eor    x11, x9, x8
 8: orr    x12, x12, x11
 9: str    x8, [x6, #8]
10: ldr    x13, [x7, #8]
11: eor    x14, x13, x8
12: orr    x12, x12, x14
13: add    x15, x15, #1
14: str    x15, [x3]
15: lsr    x16, x4, x10
16: and    x16, x16, #1
17: eor    x17, x17, x16
18: add    x10, x10, #1
19: cmp    x10, #49
20: b.lo   barrier_dim_loop
```

4. **`fold_q_mod_xB0` (`31` Exact VM Insns -> Charged `36 Ir` in Cyclic Fold / `270 Ir` in Tree Merges):**

<!-- SCHEDULE: fold_q_mod_xB0 -->
```text
 1: ldp    x2, x3, [x0]
 2: ldp    x4, x5, [x0, #16]
 3: ldp    x6, x7, [x0, #32]
 4: ldp    x8, x9, [x1]
 5: ldp    x10, x11, [x1, #16]
 6: ldp    x12, x13, [x1, #32]
 7: adds   x2, x2, x8
 8: adcs   x3, x3, x9
 9: adcs   x4, x4, x10
10: adcs   x5, x5, x11
11: adcs   x6, x6, x12
12: adc    x7, x7, x13
13: subs   x8, x2, x20
14: sbcs   x9, x3, x21
15: sbcs   x10, x4, x22
16: sbcs   x11, x5, x23
17: sbcs   x12, x6, x24
18: sbcs   x13, x7, x25
19: csel   x2, x8, x2, hs
20: csel   x3, x9, x3, hs
21: csel   x4, x10, x4, hs
22: csel   x5, x11, x5, hs
23: csel   x6, x12, x6, hs
24: csel   x7, x13, x7, hs
25: stp    x2, x3, [x0]
26: stp    x4, x5, [x0, #16]
27: stp    x6, x7, [x0, #32]
28: add    x0, x0, #48
29: add    x1, x1, #48
30: subs   x18, x18, #1
31: b.ne   fold_loop
```

### Schedule D: Certified 3-Limb Crandall $q_{192} = 2^{192} - 237$ Hashing & Self-Contained 48B 3-Buffer Routing / Scan

1. **`mul_mod_q192` (`61` Exact VM Insns -> Charged `64 Ir`) & `reduce_fp381_mod_q192` (`25` Exact VM Insns -> Charged `26 Ir`):**

<!-- SCHEDULE: mul_mod_q192 -->
```text
 1: mul    x6, x0, x3
 2: umulh  x7, x0, x3
 3: mul    x12, x0, x4
 4: umulh  x8, x0, x4
 5: adds   x7, x7, x12
 6: adc    x8, x8, xzr
 7: mul    x12, x0, x5
 8: umulh  x9, x0, x5
 9: adds   x8, x8, x12
10: adc    x9, x9, xzr
11: mul    x12, x1, x3
12: umulh  x13, x1, x3
13: mul    x14, x1, x4
14: umulh  x16, x1, x4
15: mul    x17, x1, x5
16: umulh  x10, x1, x5
17: adds   x7, x7, x12
18: adcs   x8, x8, x14
19: adcs   x9, x9, x17
20: adc    x10, x10, xzr
21: adds   x8, x8, x13
22: adcs   x9, x9, x16
23: adc    x10, x10, xzr
24: mul    x12, x2, x3
25: umulh  x13, x2, x3
26: mul    x14, x2, x4
27: umulh  x16, x2, x4
28: mul    x17, x2, x5
29: umulh  x11, x2, x5
30: adds   x8, x8, x12
31: adcs   x9, x9, x14
32: adcs   x10, x10, x17
33: adc    x11, x11, xzr
34: adds   x9, x9, x13
35: adcs   x10, x10, x16
36: adc    x11, x11, xzr
37: mul    x12, x9, x15
38: umulh  x13, x9, x15
39: mul    x14, x10, x15
40: umulh  x16, x10, x15
41: mul    x17, x11, x15
42: umulh  x19, x11, x15
43: adds   x6, x6, x12
44: adcs   x7, x7, x14
45: adcs   x8, x8, x17
46: adc    x19, x19, xzr
47: adds   x7, x7, x13
48: adcs   x8, x8, x16
49: adc    x14, x19, xzr
50: mul    x12, x14, x15
51: adds   x6, x6, x12
52: adcs   x7, x7, xzr
53: adcs   x8, x8, xzr
54: csel   x14, x15, xzr, cs
55: add    x6, x6, x14
56: adds   x12, x6, #237
57: adcs   x13, x7, xzr
58: adcs   x14, x8, xzr
59: csel   x0, x12, x6, cs
60: csel   x1, x13, x7, cs
61: csel   x2, x14, x8, cs
```

<!-- SCHEDULE: reduce_fp381_mod_q192 -->
```text
 1: mul    x6, x3, x15
 2: umulh  x7, x3, x15
 3: mul    x8, x4, x15
 4: umulh  x9, x4, x15
 5: mul    x10, x5, x15
 6: umulh  x11, x5, x15
 7: adds   x0, x0, x6
 8: adcs   x1, x1, x8
 9: adcs   x2, x2, x10
10: adc    x11, x11, xzr
11: adds   x1, x1, x7
12: adcs   x2, x2, x9
13: adc    x12, x11, xzr
14: mul    x13, x12, x15
15: adds   x0, x0, x13
16: adcs   x1, x1, xzr
17: adcs   x2, x2, xzr
18: csel   x14, x15, xzr, cs
19: add    x0, x0, x14
20: adds   x6, x0, #237
21: adcs   x7, x1, xzr
22: adcs   x8, x2, xzr
23: csel   x0, x6, x0, cs
24: csel   x1, x7, x1, cs
25: csel   x2, x8, x2, cs
```

2. **`pack48` (`23` Exact VM Insns -> Charged `28 Ir/Rec`, Self-Contained 6-Word 48B Record with `w5 = dest_49`):**

<!-- SCHEDULE: pack48 -->
```text
 1: ldp    x5, x6, [x0]
 2: ldr    x7, [x0, #16]
 3: ldp    x8, x9, [x1]
 4: lsl    x10, x2, #63
 5: orr    x9, x9, x10
 6: ldr    x11, [x3]
 7: and    x11, x11, x4
 8: stp    x5, x6, [x19]
 9: stp    x7, x8, [x19, #16]
10: stp    x9, x11, [x19, #32]
11: add    x19, x19, #48
12: add    x0, x0, #48
13: add    x1, x1, #16
14: add    x3, x3, #48
15: add    x12, x12, #1
16: eor    x13, x5, x6
17: eor    x13, x13, x7
18: eor    x14, x8, x9
19: eor    x14, x14, x11
20: eor    x13, x13, x14
21: str    x13, [x21]
22: subs   x18, x18, #1
23: b.ne   pack48_loop
```

3. **`hash_route_partition` (`18` Insns) + `hash_route_append` (`12` Insns) on 3 Disjoint 48B Buffers (`39.0117` VM -> Charged `42 Ir/Stage`):**

<!-- SCHEDULE: hash_route_partition -->
```text
 1: ldr    x5, [x3, #40]
 2: lsr    x6, x5, x1
 3: and    x6, x6, #1
 4: eor    x6, x6, x2
 5: cmp    x6, #0
 6: csel   x7, x19, x20, eq
 7: ldp    x8, x9, [x3]
 8: ldp    x10, x11, [x3, #16]
 9: ldp    x12, x14, [x3, #32]
10: stp    x8, x9, [x7]
11: stp    x10, x11, [x7, #16]
12: stp    x12, x14, [x7, #32]
13: add    x13, x7, #48
14: csel   x19, x13, x19, eq
15: csel   x20, x13, x20, ne
16: add    x3, x3, #48
17: subs   x18, x18, #1
18: b.ne   part48_loop
```

<!-- SCHEDULE: hash_route_append -->
```text
 1: ldp    x8, x9, [x1], #16
 2: ldp    x10, x11, [x1], #16
 3: ldp    x12, x14, [x1], #16
 4: stp    x8, x9, [x19]
 5: stp    x10, x11, [x19, #16]
 6: stp    x12, x14, [x19, #32]
 7: add    x19, x19, #48
 8: add    x21, x21, #1
 9: cmp    x21, x22
10: cset   x23, hs
11: subs   x18, x18, #1
12: b.ne   append48_loop
```

4. **`local_radix48_hist` (`9` Insns) + `local_radix48_scatter` (`21` Insns) (`30` VM -> Charged `34 Ir/Pass`, `12` Passes = `408 Ir/Rec`):**

<!-- SCHEDULE: local_radix48_hist -->
```text
1: ldr    x5, [x0, x1]
2: lsr    x5, x5, x2
3: and    x5, x5, #0xffff
4: ldr    x6, [x3, x5, lsl #3]
5: add    x6, x6, #1
6: str    x6, [x3, x5, lsl #3]
7: add    x0, x0, #48
8: subs   x4, x4, #1
9: b.ne   hist48_loop
```

<!-- SCHEDULE: local_radix48_scatter -->
```text
 1: ldr    x5, [x0, x1]
 2: lsr    x5, x5, x2
 3: and    x5, x5, #0xffff
 4: ldr    x6, [x3, x5, lsl #3]
 5: add    x7, x6, #1
 6: str    x7, [x3, x5, lsl #3]
 7: lsl    x8, x6, #5
 8: add    x8, x8, x6, lsl #4
 9: add    x9, x19, x8
10: ldp    x10, x11, [x0]
11: ldp    x12, x13, [x0, #16]
12: ldp    x14, x15, [x0, #32]
13: stp    x10, x11, [x9]
14: stp    x12, x13, [x9, #16]
15: stp    x14, x15, [x9, #32]
16: add    x0, x0, #48
17: add    x20, x20, #1
18: cmp    x20, x21
19: csel   x22, x20, x21, lo
20: subs   x4, x4, #1
21: b.ne   scat48_loop
```

5. **`local_scan48` (`43` Exact VM Insns -> Charged `48 Ir/Rec`, Full 127-Bit `(A_lo, A_hi, B_lo, B_hi)` Emit, ZERO Boundary Shift):**

<!-- SCHEDULE: local_scan48 -->
```text
 1: ldp    x5, x6, [x0]
 2: ldr    x7, [x0, #16]
 3: ldp    x8, x9, [x0, #24]
 4: eor    x10, x5, x19
 5: eor    x11, x6, x20
 6: eor    x12, x7, x21
 7: orr    x10, x10, x11
 8: orr    x10, x10, x12
 9: orr    x10, x10, x2
10: mov    x2, xzr
11: cmp    x10, #0
12: csel   x22, xzr, x22, ne
13: csel   x23, xzr, x23, ne
14: csel   x30, xzr, x30, ne
15: mov    x19, x5
16: mov    x20, x6
17: mov    x21, x7
18: lsr    x13, x9, #63
19: and    x17, x9, #0x7fffffffffffffff
20: cmp    x13, #0
21: csel   x24, x8, x24, eq
22: csel   x28, x17, x28, eq
23: csel   x25, x8, x25, ne
24: csel   x29, x17, x29, ne
25: cset   x14, eq
26: cset   x15, ne
27: orr    x22, x22, x14
28: orr    x23, x23, x15
29: and    x16, x22, x23
30: cmp    x26, #16
31: cset   x11, lo
32: eor    x12, x30, #1
33: and    x16, x16, x11
34: and    x16, x16, x12
35: stp    x24, x28, [x1]
36: stp    x25, x29, [x1, #16]
37: lsl    x14, x16, #5
38: add    x1, x1, x14
39: add    x26, x26, x16
40: orr    x30, x30, x16
41: add    x0, x0, #48
42: subs   x4, x4, #1
43: b.ne   scan48_loop
```

### Schedule E: VM-Executed `fp381_cios_mul`, `fwd7_mod_q`, and Direct Explicit `explicit_crt7_barrett506_arm64` (ZERO `% p`)

1. **`fp381_cios_mul` (`492` Exact VM Dynamic Insns -> Charged `520 Ir`):**

<!-- SCHEDULE: fp381_cios_mul -->
```text
cios_loop:
  1: ldr    x5, [x1], #8
  2: ldp    x6, x7, [x0]
  3: mul    x8, x6, x5
  4: umulh  x9, x6, x5
  5: adds   x19, x19, x8
  6: adc    x10, x9, xzr
  7: mul    x8, x7, x5
  8: umulh  x9, x7, x5
  9: adds   x8, x8, x10
 10: adc    x10, x9, xzr
 11: adds   x20, x20, x8
 12: adc    x10, x10, xzr
 13: ldp    x6, x7, [x0, #16]
 14: mul    x8, x6, x5
 15: umulh  x9, x6, x5
 16: adds   x8, x8, x10
 17: adc    x10, x9, xzr
 18: adds   x21, x21, x8
 19: adc    x10, x10, xzr
 20: mul    x8, x7, x5
 21: umulh  x9, x7, x5
 22: adds   x8, x8, x10
 23: adc    x10, x9, xzr
 24: adds   x22, x22, x8
 25: adc    x10, x10, xzr
 26: ldp    x6, x7, [x0, #32]
 27: mul    x8, x6, x5
 28: umulh  x9, x6, x5
 29: adds   x8, x8, x10
 30: adc    x10, x9, xzr
 31: adds   x23, x23, x8
 32: adc    x10, x10, xzr
 33: mul    x8, x7, x5
 34: umulh  x9, x7, x5
 35: adds   x8, x8, x10
 36: adc    x10, x9, xzr
 37: adds   x24, x24, x8
 38: adc    x25, x10, xzr
 39: mul    x5, x19, x3
 40: ldp    x6, x7, [x2]
 41: mul    x8, x6, x5
 42: umulh  x9, x6, x5
 43: adds   xzr, x19, x8
 44: adc    x10, x9, xzr
 45: mul    x8, x7, x5
 46: umulh  x9, x7, x5
 47: adds   x8, x8, x10
 48: adc    x10, x9, xzr
 49: adds   x19, x20, x8
 50: adc    x10, x10, xzr
 51: ldp    x6, x7, [x2, #16]
 52: mul    x8, x6, x5
 53: umulh  x9, x6, x5
 54: adds   x8, x8, x10
 55: adc    x10, x9, xzr
 56: adds   x20, x21, x8
 57: adc    x10, x10, xzr
 58: mul    x8, x7, x5
 59: umulh  x9, x7, x5
 60: adds   x8, x8, x10
 61: adc    x10, x9, xzr
 62: adds   x21, x22, x8
 63: adc    x10, x10, xzr
 64: ldp    x6, x7, [x2, #32]
 65: mul    x8, x6, x5
 66: umulh  x9, x6, x5
 67: adds   x8, x8, x10
 68: adc    x10, x9, xzr
 69: adds   x22, x23, x8
 70: adc    x10, x10, xzr
 71: mul    x8, x7, x5
 72: umulh  x9, x7, x5
 73: adds   x8, x8, x10
 74: adc    x10, x9, xzr
 75: adds   x23, x24, x8
 76: adc    x10, x10, xzr
 77: add    x24, x25, x10
 78: subs   x18, x18, #1
 79: b.ne   cios_loop
 80: ldp    x6, x7, [x2]
 81: ldp    x8, x9, [x2, #16]
 82: ldp    x10, x11, [x2, #32]
 83: subs   x12, x19, x6
 84: sbcs   x13, x20, x7
 85: sbcs   x14, x21, x8
 86: sbcs   x15, x22, x9
 87: sbcs   x16, x23, x10
 88: sbcs   x17, x24, x11
 89: csel   x19, x12, x19, hs
 90: csel   x20, x13, x20, hs
 91: csel   x21, x14, x21, hs
 92: csel   x22, x15, x22, hs
 93: csel   x23, x16, x23, hs
 94: csel   x24, x17, x24, hs
 95: stp    x19, x20, [x4]
 96: stp    x21, x22, [x4, #16]
 97: stp    x23, x24, [x4, #32]
```

2. **`fwd7_mod_q` (`704` Exact VM Dynamic Insns for All 7 Primes -> Charged `750 Ir`):**

<!-- SCHEDULE: fwd7_mod_q -->
```text
  1: ldp    x21, x22, [x0]
  2: ldp    x23, x24, [x0, #16]
  3: ldp    x25, x26, [x0, #32]
  4: and    x5, x22, #0x00ffffffffffffff
  5: stp    x21, x5, [sp]
  6: lsr    x5, x22, #56
  7: orr    x5, x5, x23, lsl #8
  8: lsr    x6, x23, #56
  9: and    x7, x24, #0x0000ffffffffffff
 10: orr    x6, x6, x7, lsl #8
 11: stp    x5, x6, [sp, #16]
 12: lsr    x5, x24, #48
 13: orr    x5, x5, x25, lsl #16
 14: lsr    x6, x25, #48
 15: and    x7, x26, #0x000000ffffffffff
 16: orr    x6, x6, x7, lsl #16
 17: stp    x5, x6, [sp, #32]
 18: lsr    x27, x26, #40
fwd7_prime_loop:
 19: ldr    x4, [x19]
 20: ldp    x2, x3, [x19, #8]
 21: add    x19, x19, #24
 22: mov    x0, x27
 23: mul    x5, x0, x2
 24: umulh  x6, x0, x2
 25: mul    x7, x0, x3
 26: umulh  x8, x0, x3
 27: adds   x6, x6, x7
 28: adc    x8, x8, xzr
 29: mov    x9, xzr
 30: neg    x11, x5
 31: mul    x12, x11, x4
 32: umulh  x13, x11, x4
 33: adds   xzr, x5, x11
 34: adcs   x6, x6, x12
 35: adcs   x8, x8, x13
 36: adc    x9, x9, xzr
 37: neg    x11, x6
 38: mul    x12, x11, x4
 39: umulh  x13, x11, x4
 40: adds   xzr, x6, x11
 41: adcs   x8, x8, x12
 42: adc    x9, x9, x13
 43: ldp    x14, x15, [sp, #32]
 44: adds   x0, x8, x14
 45: adc    x1, x9, x15
 46: mul    x5, x0, x2
 47: umulh  x6, x0, x2
 48: mul    x7, x0, x3
 49: umulh  x8, x0, x3
 50: mul    x9, x1, x2
 51: umulh  x10, x1, x2
 52: mul    x11, x1, x3
 53: umulh  x12, x1, x3
 54: adds   x6, x6, x7
 55: adcs   x8, x8, x11
 56: adc    x12, x12, xzr
 57: adds   x6, x6, x9
 58: adcs   x8, x8, x10
 59: adc    x9, x12, xzr
 60: neg    x11, x5
 61: mul    x12, x11, x4
 62: umulh  x13, x11, x4
 63: adds   xzr, x5, x11
 64: adcs   x6, x6, x12
 65: adcs   x8, x8, x13
 66: adc    x9, x9, xzr
 67: neg    x11, x6
 68: mul    x12, x11, x4
 69: umulh  x13, x11, x4
 70: adds   xzr, x6, x11
 71: adcs   x8, x8, x12
 72: adc    x9, x9, x13
 73: ldp    x14, x15, [sp, #16]
 74: adds   x0, x8, x14
 75: adc    x1, x9, x15
 76: mul    x5, x0, x2
 77: umulh  x6, x0, x2
 78: mul    x7, x0, x3
 79: umulh  x8, x0, x3
 80: mul    x9, x1, x2
 81: umulh  x10, x1, x2
 82: mul    x11, x1, x3
 83: umulh  x12, x1, x3
 84: adds   x6, x6, x7
 85: adcs   x8, x8, x11
 86: adc    x12, x12, xzr
 87: adds   x6, x6, x9
 88: adcs   x8, x8, x10
 89: adc    x9, x12, xzr
 90: neg    x11, x5
 91: mul    x12, x11, x4
 92: umulh  x13, x11, x4
 93: adds   xzr, x5, x11
 94: adcs   x6, x6, x12
 95: adcs   x8, x8, x13
 96: adc    x9, x9, xzr
 97: neg    x11, x6
 98: mul    x12, x11, x4
 99: umulh  x13, x11, x4
100: adds   xzr, x6, x11
101: adcs   x8, x8, x12
102: adc    x9, x9, x13
103: ldp    x14, x15, [sp]
104: adds   x0, x8, x14
105: adc    x1, x9, x15
106: subs   x10, x0, #1
107: sbcs   x11, x1, x4
108: csel   x0, x10, x0, hs
109: csel   x1, x11, x1, hs
110: subs   x10, x0, #1
111: sbcs   x11, x1, x4
112: csel   x0, x10, x0, hs
113: csel   x1, x11, x1, hs
114: stp    x0, x1, [x20], #16
115: subs   x18, x18, #1
116: b.ne   fwd7_prime_loop
```

3. **`explicit_crt7_barrett506_arm64` (`1,104` Exact VM Dynamic Insns -> Charged `1,120 Ir`, Direct Explicit CRT7 + Single-Shot 506-Bit Barrett Mod `BLS_P`, ZERO `% p`):**

<!-- SCHEDULE: explicit_crt7_barrett506_arm64 -->
```text
crt7_loop:
  1: ldp    x0, x1, [x19], #16
  2: ldr    x4, [x20]
  3: ldp    x2, x3, [x20, #16]
  4: mul    x5, x0, x2
  5: umulh  x6, x0, x2
  6: mul    x7, x0, x3
  7: umulh  x8, x0, x3
  8: mul    x9, x1, x2
  9: umulh  x10, x1, x2
 10: mul    x11, x1, x3
 11: umulh  x12, x1, x3
 12: adds   x6, x6, x7
 13: adcs   x8, x8, x11
 14: adc    x12, x12, xzr
 15: adds   x6, x6, x9
 16: adcs   x8, x8, x10
 17: adc    x9, x12, xzr
 18: neg    x11, x5
 19: mul    x12, x11, x4
 20: umulh  x13, x11, x4
 21: adds   xzr, x5, x11
 22: adcs   x6, x6, x12
 23: adcs   x8, x8, x13
 24: adc    x9, x9, xzr
 25: neg    x11, x6
 26: mul    x12, x11, x4
 27: umulh  x13, x11, x4
 28: adds   xzr, x6, x11
 29: adcs   x8, x8, x12
 30: adc    x9, x9, x13
 31: subs   x12, x8, #1
 32: sbcs   x13, x9, x4
 33: csel   x0, x12, x8, hs
 34: csel   x1, x13, x9, hs
 35: lsr    x5, x1, #24
 36: ldr    x6, [x20, #8]
 37: mul    x7, x5, x6
 38: umulh  x8, x5, x6
 39: lsr    x7, x7, #34
 40: orr    x7, x7, x8, lsl #30
 41: add    x25, x25, x7
 42: ldp    x6, x7, [x20, #32]
 43: ldp    x14, x15, [sp]
 44: mul    x8, x6, x0
 45: umulh  x9, x6, x0
 46: adds   x14, x14, x8
 47: adc    x10, x9, xzr
 48: mul    x8, x7, x0
 49: umulh  x9, x7, x0
 50: adds   x8, x8, x10
 51: adc    x10, x9, xzr
 52: adds   x15, x15, x8
 53: adc    x10, x10, xzr
 54: stp    x14, x15, [sp]
 55: ldp    x6, x7, [x20, #48]
 56: ldp    x14, x15, [sp, #16]
 57: mul    x8, x6, x0
 58: umulh  x9, x6, x0
 59: adds   x8, x8, x10
 60: adc    x10, x9, xzr
 61: adds   x14, x14, x8
 62: adc    x10, x10, xzr
 63: mul    x8, x7, x0
 64: umulh  x9, x7, x0
 65: adds   x8, x8, x10
 66: adc    x10, x9, xzr
 67: adds   x15, x15, x8
 68: adc    x10, x10, xzr
 69: stp    x14, x15, [sp, #16]
 70: ldp    x6, x7, [x20, #64]
 71: ldp    x14, x15, [sp, #32]
 72: mul    x8, x6, x0
 73: umulh  x9, x6, x0
 74: adds   x8, x8, x10
 75: adc    x10, x9, xzr
 76: adds   x14, x14, x8
 77: adc    x10, x10, xzr
 78: mul    x8, x7, x0
 79: umulh  x9, x7, x0
 80: adds   x8, x8, x10
 81: adc    x10, x9, xzr
 82: adds   x15, x15, x8
 83: adc    x10, x10, xzr
 84: stp    x14, x15, [sp, #32]
 85: ldp    x14, x15, [sp, #48]
 86: adds   x14, x14, x10
 87: adc    x15, x15, xzr
 88: stp    x14, x15, [sp, #48]
 89: ldp    x6, x7, [x20, #32]
 90: ldp    x14, x15, [sp, #8]
 91: mul    x8, x6, x1
 92: umulh  x9, x6, x1
 93: adds   x14, x14, x8
 94: adc    x10, x9, xzr
 95: mul    x8, x7, x1
 96: umulh  x9, x7, x1
 97: adds   x8, x8, x10
 98: adc    x10, x9, xzr
 99: adds   x15, x15, x8
100: adc    x10, x10, xzr
101: stp    x14, x15, [sp, #8]
102: ldp    x6, x7, [x20, #48]
103: ldp    x14, x15, [sp, #24]
104: mul    x8, x6, x1
105: umulh  x9, x6, x1
106: adds   x8, x8, x10
107: adc    x10, x9, xzr
108: adds   x14, x14, x8
109: adc    x10, x10, xzr
110: mul    x8, x7, x1
111: umulh  x9, x7, x1
112: adds   x8, x8, x10
113: adc    x10, x9, xzr
114: adds   x15, x15, x8
115: adc    x10, x10, xzr
116: stp    x14, x15, [sp, #24]
117: ldp    x6, x7, [x20, #64]
118: ldp    x14, x15, [sp, #40]
119: mul    x8, x6, x1
120: umulh  x9, x6, x1
121: adds   x8, x8, x10
122: adc    x10, x9, xzr
123: adds   x14, x14, x8
124: adc    x10, x10, xzr
125: mul    x8, x7, x1
126: umulh  x9, x7, x1
127: adds   x8, x8, x10
128: adc    x10, x9, xzr
129: adds   x15, x15, x8
130: adc    x10, x10, xzr
131: stp    x14, x15, [sp, #40]
132: ldr    x14, [sp, #56]
133: add    x14, x14, x10
134: str    x14, [sp, #56]
135: add    x20, x20, #80
136: subs   x18, x18, #1
137: b.ne   crt7_loop
138: add    x25, x25, #65536
139: lsr    x25, x25, #32
140: lsl    x5, x25, #5
141: add    x5, x5, x25, lsl #4
142: add    x21, x21, x5
143: ldp    x0, x1, [sp]
144: ldp    x2, x3, [sp, #16]
145: ldp    x4, x5, [sp, #32]
146: ldp    x6, x7, [sp, #48]
147: ldp    x8, x9, [x21]
148: ldp    x10, x11, [x21, #16]
149: ldp    x12, x13, [x21, #32]
150: adds   x0, x0, x8
151: adcs   x1, x1, x9
152: adcs   x2, x2, x10
153: adcs   x3, x3, x11
154: adcs   x4, x4, x12
155: adcs   x5, x5, x13
156: adcs   x6, x6, xzr
157: adc    x7, x7, xzr
158: stp    x0, x1, [sp]
159: stp    x2, x3, [sp, #16]
160: stp    x4, x5, [sp, #32]
161: lsr    x0, x5, #56
162: orr    x0, x0, x6, lsl #8
163: lsr    x1, x6, #56
164: orr    x1, x1, x7, lsl #8
165: lsr    x2, x7, #56
166: ldp    x3, x4, [x23]
167: ldr    x5, [x23, #16]
168: mul    x6, x0, x3
169: umulh  x7, x0, x3
170: mul    x11, x0, x4
171: umulh  x8, x0, x4
172: adds   x7, x7, x11
173: adc    x8, x8, xzr
174: mul    x11, x0, x5
175: umulh  x9, x0, x5
176: adds   x8, x8, x11
177: adc    x9, x9, xzr
178: mul    x11, x1, x3
179: umulh  x12, x1, x3
180: mul    x13, x1, x4
181: umulh  x14, x1, x4
182: mul    x15, x1, x5
183: umulh  x10, x1, x5
184: adds   x7, x7, x11
185: adcs   x8, x8, x13
186: adcs   x9, x9, x15
187: adc    x10, x10, xzr
188: adds   x8, x8, x12
189: adcs   x9, x9, x14
190: adc    x10, x10, xzr
191: mul    x11, x2, x3
192: umulh  x12, x2, x3
193: mul    x13, x2, x4
194: umulh  x14, x2, x4
195: mul    x15, x2, x5
196: adds   x8, x8, x11
197: adcs   x9, x9, x13
198: adc    x10, x10, x15
199: adds   x9, x9, x12
200: adc    x10, x10, x14
201: lsr    x0, x8, #8
202: orr    x0, x0, x9, lsl #56
203: lsr    x1, x9, #8
204: orr    x1, x1, x10, lsl #56
205: ldp    x6, x7, [x22]
206: mul    x19, x6, x0
207: umulh  x10, x6, x0
208: mul    x8, x7, x0
209: umulh  x9, x7, x0
210: adds   x20, x8, x10
211: adc    x10, x9, xzr
212: ldp    x6, x7, [x22, #16]
213: mul    x8, x6, x0
214: umulh  x9, x6, x0
215: adds   x21, x8, x10
216: adc    x10, x9, xzr
217: mul    x8, x7, x0
218: umulh  x9, x7, x0
219: adds   x25, x8, x10
220: adc    x10, x9, xzr
221: ldp    x6, x7, [x22, #32]
222: mul    x8, x6, x0
223: umulh  x9, x6, x0
224: adds   x26, x8, x10
225: adc    x10, x9, xzr
226: mul    x8, x7, x0
227: add    x27, x8, x10
228: ldp    x6, x7, [x22]
229: mul    x8, x6, x1
230: umulh  x9, x6, x1
231: adds   x20, x20, x8
232: adc    x10, x9, xzr
233: mul    x8, x7, x1
234: umulh  x9, x7, x1
235: adds   x8, x8, x10
236: adc    x10, x9, xzr
237: adds   x21, x21, x8
238: adc    x10, x10, xzr
239: ldp    x6, x7, [x22, #16]
240: mul    x8, x6, x1
241: umulh  x9, x6, x1
242: adds   x8, x8, x10
243: adc    x10, x9, xzr
244: adds   x25, x25, x8
245: adc    x10, x10, xzr
246: mul    x8, x7, x1
247: umulh  x9, x7, x1
248: adds   x8, x8, x10
249: adc    x10, x9, xzr
250: adds   x26, x26, x8
251: adc    x10, x10, xzr
252: ldr    x6, [x22, #32]
253: mul    x8, x6, x1
254: add    x8, x8, x10
255: add    x27, x27, x8
256: ldp    x0, x1, [sp]
257: ldp    x2, x3, [sp, #16]
258: ldp    x4, x5, [sp, #32]
259: subs   x0, x0, x19
260: sbcs   x1, x1, x20
261: sbcs   x2, x2, x21
262: sbcs   x3, x3, x25
263: sbcs   x4, x4, x26
264: sbc    x5, x5, x27
265: ldp    x6, x7, [x22]
266: ldp    x8, x9, [x22, #16]
267: ldp    x10, x11, [x22, #32]
268: subs   x12, x0, x6
269: sbcs   x13, x1, x7
270: sbcs   x14, x2, x8
271: sbcs   x15, x3, x9
272: sbcs   x16, x4, x10
273: sbcs   x17, x5, x11
274: csel   x0, x12, x0, hs
275: csel   x1, x13, x1, hs
276: csel   x2, x14, x2, hs
277: csel   x3, x15, x3, hs
278: csel   x4, x16, x4, hs
279: csel   x5, x17, x5, hs
280: stp    x0, x1, [x24]
281: stp    x2, x3, [x24, #16]
282: stp    x4, x5, [x24, #32]
```

---

## 3. Direct Explicit CRT7 + Single-Shot 506-Bit Barrett & Analytical Limb-Op Derivations

- **VM-Executed Direct Explicit CRT7 (Bajard–Imbert) + Single-Shot 506-Bit Barrett Mod `BLS_P` (`1,104` VM -> Charged `1,120 Ir/Coeff`, ZERO `% p`):** Executed instruction-for-instruction in Schedule E.3 (`explicit_crt7_barrett506_arm64`) across 20 boundary + random full-domain vectors in `[0, Q_7 >> 10)` (`13.598657`-bit headroom at $B_0 = 2^{78}$, $X/Q < 2^{-13.598}$).
- **VM-Executed `fp381_cios_mul` (`492` VM -> `520 Ir`), `fwd7_mod_q` (`704` VM -> `750 Ir`), `fold_q_mod_xB0` (`31` VM -> `36 Ir`), and Analytical Limb-Op Derivations:** `ntt_xshift` (`238` -> `270 Ir`), `gt_mul` (`33,404` at VM limbs / `36,000` at charged limbs -> `58,000 Ir`), `frob` (`5,292` -> `13,000 Ir`), `orbit_leaf12` (`126,840` -> `210,870 Ir`), `base_exp` (`Win8`, `1,798,000` -> `1,850,000 Ir`), `glv_var_exp` (`4,938,000` -> `6,500,000 Ir`), `twiddle_build` (`620` -> `900 Ir`), `ir_setup_val_final` (`< 200M` -> `2,000,000,000 Ir`).

---

## 4. Complete VM-Executed & Analytical Budget Summary (All `22` Schedules Verified in `arm64_vm_recq.py`)

| Kernel / Operation | VM Dynamic / Derived Insns | `M7-R8-v15` (Ir) | `M7-R2-v15` (Ir) | Schedule Tag |
| :--- | ---: | ---: | ---: | :--- |
| `mont122_mul_lazy` / `mont122_mul` | `27` / `31` (VM) | **31** | **31** | `mont122_mul_lazy`, `mont122_mul` |
| `mod122_add` / `mod122_sub` | `6` / `7` (VM) | **inlined** | **inlined** | `mod122_add`, `mod122_sub` |
| 100%-inlined 11-mul Harvey-Lazy R8 (`[sp]` spills) | `480 / 12 = 40.00` (VM) | **40 / r2-bfly** (+R2 mod 3) | — | `rad8_harvey_lazy_dit` |
| 100%-inlined Harvey-Lazy R2 (residual + `(a3)`) | `44` (VM) | **48 / residual stage** | **48 / r2-bfly** | `rad2_harvey_lazy_dit` |
| Lazy running-twiddle Bailey pass ($\times 3$ for $\log > 49$) | `62` (VM) + `24` = `86` | **88 / pass** (`264`) | **92 / pass** (`276`) | `bailey_lazy_running_twiddle` |
| BPC bulk `ldp`/`stp` word-hop (`49` dims = `196 Ir`) | `3.0039` (VM) | **4 / word-hop** | **4 / word-hop** | `bpc_bulk_swap` |
| 100%-inlined BPC diagonal twiddle / coset twist | `62` (VM) | **62 / swap** (`124`) | **62 / swap** (`124`) | `bpc_diag_twiddle` |
| 49-dim global butterfly barrier | `49 * 20 = 980` (VM) | **2,000 / phase** | **2,000 / phase** | `global_barrier_step` |
| Cyclic fold `fold_q_mod_xB0` | `31` (VM) | **36** (`270` tree) | **36** (`270` tree) | `fold_q_mod_xB0` |
| `fp381_cios_mul` / `fwd7_mod_q` / `explicit_crt7_barrett506` | `492 / 704 / 1,104` (VM) | **520 / 750 / 1,120** | **520 / 750 / 1,120** | Schedule E (ALL 3 VM-executed!) |
| Crandall $q_{192}$ `mul` / `reduce` / `pack48` | `61 / 25 / 23` (VM) | **64 / 26 / 28** | **64 / 26 / 28** | `mul_mod_q192`, `reduce_fp381_mod_q192`, `pack48` |
| 48B 3-buf routing stage (`49` stages = `2,058 Ir`) | `39.0117` (VM) | **42 / stage** | **42 / stage** | `hash_route_partition`, `hash_route_append` |
| Local 48B radix-16 pass (`12` passes = `408 Ir`) | `9 + 21 = 30` (VM) | **34 / pass** | **34 / pass** | `local_radix48_hist`, `local_radix48_scatter` |
| Local sorted 48B scan (full 127b emit, ZERO shift) | `43` (VM) | **48 / rec** | **48 / rec** | `local_scan48` |
| `ntt_xshift` / `gt_mul` / `frob` / `orbit_leaf12` | `238 / 33,404 / 5,292 / 126,840` | **270 / 58k / 13k / 210.9k** | **270 / 58k / 13k / 210.9k** | Section 3 |
| `base_exp` (`Win8`) / `glv_var_exp` / `setup_val_final` | `1.80M / 4.94M / <200M` | **1.85M / 6.5M / 2.0B** | **6.5M / 6.5M / 2.0B** | Section 3 |
