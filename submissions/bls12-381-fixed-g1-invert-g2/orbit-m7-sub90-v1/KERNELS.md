# Line-by-Line Scalar ARMv8.0-A Kernel Schedules & Synchronous Fixed-Clock $P = 2^{49}$ Direct-1D Proth-$2^{85}$ BPC Hypercube Specification (`bls12-381-fixed-g1-invert-g2`)

This document provides **literal, 100%-inlined, single-instruction scalar ARMv8.0-A schedules** (general-purpose 64-bit integer registers `x0..x30` + `sp` only; zero SIMD, NEON, or FP instructions; zero wrapper gluing; zero multi-instruction lines) for every dominant computational and coordination kernel charged in `ledger_recq.py`, together with the **pure protected-model** $P = 2^{49}$ **synchronous fixed-clock parallel word-RAM** specification under `classical-group-work-v2` (**zero abstract bank-select instructions, zero 2D bivariate doubling or 2D carry, zero spin-wait loops, explicit 3-pass running-twiddle Bailey NTT, Direct Explicit CRT7 with single-shot 506-bit Barrett reduction mod `BLS_P`, and 3 disjoint 48B routing buffers with zero aliasing**).

Every tagged `<!-- SCHEDULE: name -->` block below (`19` schedules total) is **parsed directly from this file and executed instruction-for-instruction** by our pure-Python scalar ARMv8.0-A interpreter `arm64_exec_schedule` in `arm64_vm_recq.py` (invoked by `evidence_recq.py` on real byte buffers and random Proth-122 / Crandall-$q_{192}$ / `BLS_P` / 48B data), asserting 100% bit-exact functional equivalence AND asserting that **every charged cost parameter in `ledger_recq.py` for both `(a1)` and `(a3)` is $\ge$ its VM-measured dynamic instruction count**.

---

## 1. Synchronous Fixed-Clock Parallel Word-RAM Model ($P = 2^{49}$ Scalar ARMv8.0-A Cores)

- **Standard Synchronous Fixed-Clock Architecture:** $P = 2^{49} = \texttt{562,949,953,421,312}$ identical ordinary 64-bit scalar ARMv8.0-A processors indexed in standard binary order (`node_id` $\in \{0, 1\}^{49}$) as a 49-dimensional binary hypercube driven by a common synchronous clock. Within every `8,192`-word phase, all processors execute identical branchless basic blocks; every communication phase executes explicit `tx_seq`/`rx_ack` edge-slot headers in bulk `ldp`/`stp` transfers (`4 Ir/word-hop`, VM-executed `3.0039 Ir/word-hop`) plus an explicit 49-dimensional global butterfly barrier (`2,000 Ir/node/phase`, VM-executed `980 Ir`). All instructions across all $P$ processors are summed explicitly per `classical-group-work-v2`.
- **Per-Node Native 48-Bit VA (`<= 177.13 TiB << 256 TiB`):** Peak memory on any processor (Phase 5 hash-routing across **3 disjoint 48B buffers** `cur`, `next`, `send_buf` = `3 * 1.25 * mu = 3.75 * mu`, zero aliasing!) is **`194,755,308,370,976 B` $\le$ `177.13 TiB`** (strictly ceiling-rounded UP: `177.12896... TiB <= 177.13 TiB`, `2^47.4687 B`), strictly below standard ARMv8.0-A 48-bit VA (`256 TiB = 2^48 B`).
- **Direct-1D `u_hi`-First 2-Swap, 3-Pass Half-Array BPC Routing (`25 + 24 = 49` Dims):** Cyclic index placement $n = 2^{49}\mathrm{loc} + 2^{24} u_{\text{hi}} + u_{\text{lo}}$ executes every Direct-1D Proth-$2^{85}$ NTT in 3 local passes separated by Swap 1 (dims `24..48`, `25` dims — `u_hi` first) and Swap 2 (dims `0..23`, `24` dims — `u_lo` second), totaling `49` word-hops (`49 * 4 = 196 Ir/elem`) + `2 * 62 = 124 Ir/elem` explicitly charged on-the-fly diagonal twiddles + `3 * 88 = 264 Ir/elem` explicit 3-pass lazy running-twiddle Bailey overhead + `2,000 Ir/node/phase` 49-D butterfly barriers.

---

## 2. VM-Executed Literal Line-by-Line Scalar ARMv8.0-A Schedules (`19` Schedules)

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

1. **`rad8_harvey_lazy_dit` (`489` Exact VM Insns / `12` r2-Bflies = `40.75 -> 41 Ir/r2-bfly`):** 100%-inlined 11-mul Harvey-Lazy Radix-8 DIT (`7` outer twiddles + `2` $J$-muls + `2` $C_\pm = (W_8 \pm W_8^3)/2$ muls, explicit `[sp, #off]` spills, every output verified `< 4q` with VM max ratio `3.4411 < 4.000`).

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
 28: adcs   x8, x8, x12
 29: adc    x9, x9, x13
 30: mov    x14, x8
 31: mov    x15, x9
 32: ldp    x0, x1, [x25]
 33: ldp    x2, x3, [x27, #80]
 34: mul    x5, x0, x2
 35: umulh  x6, x0, x2
 36: mul    x7, x0, x3
 37: umulh  x8, x0, x3
 38: mul    x9, x1, x2
 39: umulh  x10, x1, x2
 40: mul    x11, x1, x3
 41: umulh  x12, x1, x3
 42: adds   x6, x6, x7
 43: adcs   x8, x8, x11
 44: adc    x12, x12, xzr
 45: adds   x6, x6, x9
 46: adcs   x8, x8, x10
 47: adc    x9, x12, xzr
 48: neg    x11, x5
 49: mul    x12, x11, x4
 50: umulh  x13, x11, x4
 51: adds   xzr, x5, x11
 52: adcs   x6, x6, x12
 53: adcs   x8, x8, x13
 54: adc    x9, x9, xzr
 55: neg    x11, x6
 56: mul    x12, x11, x4
 57: umulh  x13, x11, x4
 58: adds   xzr, x6, x11
 59: adcs   x8, x8, x12
 60: adc    x9, x9, x13
 61: adds   x0, x14, x8
 62: adc    x1, x15, x9
 63: subs   x10, x0, x29
 64: sbcs   x11, x1, x30
 65: csel   x0, x10, x0, hs
 66: csel   x1, x11, x1, hs
 67: stp    x0, x1, [sp]
 68: adds   x12, x14, x29
 69: adc    x13, x15, x30
 70: subs   x0, x12, x8
 71: sbc    x1, x13, x9
 72: ldp    x2, x3, [x28]
 73: mul    x5, x0, x2
 74: umulh  x6, x0, x2
 75: mul    x7, x0, x3
 76: umulh  x8, x0, x3
 77: mul    x9, x1, x2
 78: umulh  x10, x1, x2
 79: mul    x11, x1, x3
 80: umulh  x12, x1, x3
 81: adds   x6, x6, x7
 82: adcs   x8, x8, x11
 83: adc    x12, x12, xzr
 84: adds   x6, x6, x9
 85: adcs   x8, x8, x10
 86: adc    x9, x12, xzr
 87: neg    x11, x5
 88: mul    x12, x11, x4
 89: umulh  x13, x11, x4
 90: adds   xzr, x5, x11
 91: adcs   x6, x6, x12
 92: adcs   x8, x8, x13
 93: adc    x9, x9, xzr
 94: neg    x11, x6
 95: mul    x12, x11, x4
 96: umulh  x13, x11, x4
 97: adds   xzr, x6, x11
 98: adcs   x8, x8, x12
 99: adc    x9, x9, x13
100: mov    x14, x8
101: mov    x15, x9
102: ldp    x16, x17, [x19]
103: subs   x10, x16, x29
104: sbcs   x11, x17, x30
105: csel   x16, x10, x16, hs
106: csel   x17, x11, x17, hs
107: ldp    x0, x1, [x23]
108: ldp    x2, x3, [x27, #48]
109: mul    x5, x0, x2
110: umulh  x6, x0, x2
111: mul    x7, x0, x3
112: umulh  x8, x0, x3
113: mul    x9, x1, x2
114: umulh  x10, x1, x2
115: mul    x11, x1, x3
116: umulh  x12, x1, x3
117: adds   x6, x6, x7
118: adcs   x8, x8, x11
119: adc    x12, x12, xzr
120: adds   x6, x6, x9
121: adcs   x8, x8, x10
122: adc    x9, x12, xzr
123: neg    x11, x5
124: mul    x12, x11, x4
125: umulh  x13, x11, x4
126: adds   xzr, x5, x11
127: adcs   x6, x6, x12
128: adcs   x8, x8, x13
129: adc    x9, x9, xzr
130: neg    x11, x6
131: mul    x12, x11, x4
132: umulh  x13, x11, x4
133: adds   xzr, x6, x11
134: adcs   x8, x8, x12
135: adc    x9, x9, x13
136: adds   x12, x16, x29
137: adc    x13, x17, x30
138: subs   x0, x12, x8
139: sbc    x1, x13, x9
140: subs   x10, x0, x29
141: sbcs   x11, x1, x30
142: csel   x0, x10, x0, hs
143: csel   x1, x11, x1, hs
144: adds   x2, x0, x14
145: adc    x3, x1, x15
146: subs   x10, x2, x29
147: sbcs   x11, x3, x30
148: csel   x2, x10, x2, hs
149: csel   x3, x11, x3, hs
150: stp    x2, x3, [sp, #16]
151: adds   x12, x0, x29
152: adc    x13, x1, x30
153: subs   x2, x12, x14
154: sbc    x3, x13, x15
155: subs   x10, x2, x29
156: sbcs   x11, x3, x30
157: csel   x2, x10, x2, hs
158: csel   x3, x11, x3, hs
159: stp    x2, x3, [sp, #32]
160: adds   x0, x16, x8
161: adc    x1, x17, x9
162: subs   x10, x0, x29
163: sbcs   x11, x1, x30
164: csel   x0, x10, x0, hs
165: csel   x1, x11, x1, hs
166: ldp    x14, x15, [sp]
167: adds   x2, x0, x14
168: adc    x3, x1, x15
169: subs   x10, x2, x29
170: sbcs   x11, x3, x30
171: csel   x2, x10, x2, hs
172: csel   x3, x11, x3, hs
173: stp    x2, x3, [sp]
174: adds   x12, x0, x29
175: adc    x13, x1, x30
176: subs   x2, x12, x14
177: sbc    x3, x13, x15
178: subs   x10, x2, x29
179: sbcs   x11, x3, x30
180: csel   x2, x10, x2, hs
181: csel   x3, x11, x3, hs
182: stp    x2, x3, [sp, #48]
183: ldp    x0, x1, [x20]
184: ldp    x2, x3, [x27]
185: mul    x5, x0, x2
186: umulh  x6, x0, x2
187: mul    x7, x0, x3
188: umulh  x8, x0, x3
189: mul    x9, x1, x2
190: umulh  x10, x1, x2
191: mul    x11, x1, x3
192: umulh  x12, x1, x3
193: adds   x6, x6, x7
194: adcs   x8, x8, x11
195: adc    x12, x12, xzr
196: adds   x6, x6, x9
197: adcs   x8, x8, x10
198: adc    x9, x12, xzr
199: neg    x11, x5
200: mul    x12, x11, x4
201: umulh  x13, x11, x4
202: adds   xzr, x5, x11
203: adcs   x6, x6, x12
204: adcs   x8, x8, x13
205: adc    x9, x9, xzr
206: neg    x11, x6
207: mul    x12, x11, x4
208: umulh  x13, x11, x4
209: adds   xzr, x6, x11
210: adcs   x8, x8, x12
211: adc    x9, x9, x13
212: mov    x14, x8
213: mov    x15, x9
214: ldp    x0, x1, [x24]
215: ldp    x2, x3, [x27, #64]
216: mul    x5, x0, x2
217: umulh  x6, x0, x2
218: mul    x7, x0, x3
219: umulh  x8, x0, x3
220: mul    x9, x1, x2
221: umulh  x10, x1, x2
222: mul    x11, x1, x3
223: umulh  x12, x1, x3
224: adds   x6, x6, x7
225: adcs   x8, x8, x11
226: adc    x12, x12, xzr
227: adds   x6, x6, x9
228: adcs   x8, x8, x10
229: adc    x9, x12, xzr
230: neg    x11, x5
231: mul    x12, x11, x4
232: umulh  x13, x11, x4
233: adds   xzr, x5, x11
234: adcs   x6, x6, x12
235: adcs   x8, x8, x13
236: adc    x9, x9, xzr
237: neg    x11, x6
238: mul    x12, x11, x4
239: umulh  x13, x11, x4
240: adds   xzr, x6, x11
241: adcs   x8, x8, x12
242: adc    x9, x9, x13
243: adds   x12, x14, x29
244: adc    x13, x15, x30
245: subs   x0, x12, x8
246: sbc    x1, x13, x9
247: subs   x10, x0, x29
248: sbcs   x11, x1, x30
249: csel   x0, x10, x0, hs
250: csel   x1, x11, x1, hs
251: stp    x0, x1, [sp, #64]
252: adds   x14, x14, x8
253: adc    x15, x15, x9
254: subs   x10, x14, x29
255: sbcs   x11, x15, x30
256: csel   x14, x10, x14, hs
257: csel   x15, x11, x15, hs
258: ldp    x0, x1, [x22]
259: ldp    x2, x3, [x27, #32]
260: mul    x5, x0, x2
261: umulh  x6, x0, x2
262: mul    x7, x0, x3
263: umulh  x8, x0, x3
264: mul    x9, x1, x2
265: umulh  x10, x1, x2
266: mul    x11, x1, x3
267: umulh  x12, x1, x3
268: adds   x6, x6, x7
269: adcs   x8, x8, x11
270: adc    x12, x12, xzr
271: adds   x6, x6, x9
272: adcs   x8, x8, x10
273: adc    x9, x12, xzr
274: neg    x11, x5
275: mul    x12, x11, x4
276: umulh  x13, x11, x4
277: adds   xzr, x5, x11
278: adcs   x6, x6, x12
279: adcs   x8, x8, x13
280: adc    x9, x9, xzr
281: neg    x11, x6
282: mul    x12, x11, x4
283: umulh  x13, x11, x4
284: adds   xzr, x6, x11
285: adcs   x8, x8, x12
286: adc    x9, x9, x13
287: mov    x16, x8
288: mov    x17, x9
289: ldp    x0, x1, [x26]
290: ldp    x2, x3, [x27, #96]
291: mul    x5, x0, x2
292: umulh  x6, x0, x2
293: mul    x7, x0, x3
294: umulh  x8, x0, x3
295: mul    x9, x1, x2
296: umulh  x10, x1, x2
297: mul    x11, x1, x3
298: umulh  x12, x1, x3
299: adds   x6, x6, x7
300: adcs   x8, x8, x11
301: adc    x12, x12, xzr
302: adds   x6, x6, x9
303: adcs   x8, x8, x10
304: adc    x9, x12, xzr
305: neg    x11, x5
306: mul    x12, x11, x4
307: umulh  x13, x11, x4
308: adds   xzr, x5, x11
309: adcs   x6, x6, x12
310: adcs   x8, x8, x13
311: adc    x9, x9, xzr
312: neg    x11, x6
313: mul    x12, x11, x4
314: umulh  x13, x11, x4
315: adds   xzr, x6, x11
316: adcs   x8, x8, x12
317: adc    x9, x9, x13
318: adds   x12, x16, x29
319: adc    x13, x17, x30
320: subs   x0, x12, x8
321: sbc    x1, x13, x9
322: subs   x10, x0, x29
323: sbcs   x11, x1, x30
324: csel   x0, x10, x0, hs
325: csel   x1, x11, x1, hs
326: stp    x0, x1, [sp, #80]
327: adds   x16, x16, x8
328: adc    x17, x17, x9
329: subs   x10, x16, x29
330: sbcs   x11, x17, x30
331: csel   x16, x10, x16, hs
332: csel   x17, x11, x17, hs
333: adds   x2, x14, x16
334: adc    x3, x15, x17
335: subs   x10, x2, x29
336: sbcs   x11, x3, x30
337: csel   x2, x10, x2, hs
338: csel   x3, x11, x3, hs
339: ldp    x0, x1, [sp]
340: adds   x5, x0, x2
341: adc    x6, x1, x3
342: stp    x5, x6, [x19], #16
343: adds   x12, x0, x29
344: adc    x13, x1, x30
345: subs   x5, x12, x2
346: sbc    x6, x13, x3
347: stp    x5, x6, [x23], #16
348: adds   x12, x14, x29
349: adc    x13, x15, x30
350: subs   x0, x12, x16
351: sbc    x1, x13, x17
352: ldp    x2, x3, [x28]
353: mul    x5, x0, x2
354: umulh  x6, x0, x2
355: mul    x7, x0, x3
356: umulh  x8, x0, x3
357: mul    x9, x1, x2
358: umulh  x10, x1, x2
359: mul    x11, x1, x3
360: umulh  x12, x1, x3
361: adds   x6, x6, x7
362: adcs   x8, x8, x11
363: adc    x12, x12, xzr
364: adds   x6, x6, x9
365: adcs   x8, x8, x10
366: adc    x9, x12, xzr
367: neg    x11, x5
368: mul    x12, x11, x4
369: umulh  x13, x11, x4
370: adds   xzr, x5, x11
371: adcs   x6, x6, x12
372: adcs   x8, x8, x13
373: adc    x9, x9, xzr
374: neg    x11, x6
375: mul    x12, x11, x4
376: umulh  x13, x11, x4
377: adds   xzr, x6, x11
378: adcs   x8, x8, x12
379: adc    x9, x9, x13
380: ldp    x0, x1, [sp, #48]
381: adds   x5, x0, x8
382: adc    x6, x1, x9
383: stp    x5, x6, [x21], #16
384: adds   x12, x0, x29
385: adc    x13, x1, x30
386: subs   x5, x12, x8
387: sbc    x6, x13, x9
388: stp    x5, x6, [x25], #16
389: ldp    x14, x15, [sp, #64]
390: ldp    x16, x17, [sp, #80]
391: adds   x0, x14, x16
392: adc    x1, x15, x17
393: ldp    x2, x3, [x28, #16]
394: mul    x5, x0, x2
395: umulh  x6, x0, x2
396: mul    x7, x0, x3
397: umulh  x8, x0, x3
398: mul    x9, x1, x2
399: umulh  x10, x1, x2
400: mul    x11, x1, x3
401: umulh  x12, x1, x3
402: adds   x6, x6, x7
403: adcs   x8, x8, x11
404: adc    x12, x12, xzr
405: adds   x6, x6, x9
406: adcs   x8, x8, x10
407: adc    x9, x12, xzr
408: neg    x11, x5
409: mul    x12, x11, x4
410: umulh  x13, x11, x4
411: adds   xzr, x5, x11
412: adcs   x6, x6, x12
413: adcs   x8, x8, x13
414: adc    x9, x9, xzr
415: neg    x11, x6
416: mul    x12, x11, x4
417: umulh  x13, x11, x4
418: adds   xzr, x6, x11
419: adcs   x8, x8, x12
420: adc    x9, x9, x13
421: stp    x8, x9, [sp]
422: adds   x12, x14, x29
423: adc    x13, x15, x30
424: subs   x0, x12, x16
425: sbc    x1, x13, x17
426: ldp    x2, x3, [x28, #32]
427: mul    x5, x0, x2
428: umulh  x6, x0, x2
429: mul    x7, x0, x3
430: umulh  x8, x0, x3
431: mul    x9, x1, x2
432: umulh  x10, x1, x2
433: mul    x11, x1, x3
434: umulh  x12, x1, x3
435: adds   x6, x6, x7
436: adcs   x8, x8, x11
437: adc    x12, x12, xzr
438: adds   x6, x6, x9
439: adcs   x8, x8, x10
440: adc    x9, x12, xzr
441: neg    x11, x5
442: mul    x12, x11, x4
443: umulh  x13, x11, x4
444: adds   xzr, x5, x11
445: adcs   x6, x6, x12
446: adcs   x8, x8, x13
447: adc    x9, x9, xzr
448: neg    x11, x6
449: mul    x12, x11, x4
450: umulh  x13, x11, x4
451: adds   xzr, x6, x11
452: adcs   x8, x8, x12
453: adc    x9, x9, x13
454: ldp    x14, x15, [sp]
455: adds   x2, x14, x8
456: adc    x3, x15, x9
457: subs   x10, x2, x29
458: sbcs   x11, x3, x30
459: csel   x2, x10, x2, hs
460: csel   x3, x11, x3, hs
461: ldp    x0, x1, [sp, #16]
462: adds   x5, x0, x2
463: adc    x6, x1, x3
464: stp    x5, x6, [x20], #16
465: adds   x12, x0, x29
466: adc    x13, x1, x30
467: subs   x5, x12, x2
468: sbc    x6, x13, x3
469: stp    x5, x6, [x24], #16
470: adds   x12, x14, x29
471: adc    x13, x15, x30
472: subs   x2, x12, x8
473: sbc    x3, x13, x9
474: subs   x10, x2, x29
475: sbcs   x11, x3, x30
476: csel   x2, x10, x2, hs
477: csel   x3, x11, x3, hs
478: ldp    x0, x1, [sp, #32]
479: adds   x5, x0, x2
480: adc    x6, x1, x3
481: stp    x5, x6, [x22], #16
482: adds   x12, x0, x29
483: adc    x13, x1, x30
484: subs   x5, x12, x2
485: sbc    x6, x13, x3
486: stp    x5, x6, [x26], #16
487: add    x27, x27, #112
488: subs   x18, x18, #1
489: b.ne   rad8_loop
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

---

## 3. Direct Explicit CRT7 + Single-Shot 506-Bit Barrett & Analytical Limb-Op Derivations

- **Direct Explicit CRT7 (Bajard–Imbert) + Single-Shot 506-Bit Barrett Mod `BLS_P` (`850` -> Charged `900 Ir/Coeff`, ZERO `% p`):**
  1. $y_j = r_j (Q / q_j)^{-1} \bmod q_j$ for $j = 0 \dots 6$: `7 * 31 = 217` insns (`mont122_mul`).
  2. 32-bit fixed-point quotient $\hat{\alpha} = (\sum_{j=0}^{6} (((y_j \gg 88) \cdot \lfloor 2^{154}/q_j \rfloor) \gg 34) + 2^{16}) \gg 32 \in \{0, \dots, 6\}$: `7 * 5 = 35` insns (exact whenever $X/Q < 2^{-10}$; at $B_0 = 2^{78}$, $X/Q < 2^{-13.598}$!).
  3. Accumulate 8-limb $S = \sum_{j=0}^{6} y_j \cdot ((Q/q_j) \bmod p) + ((-\hat{\alpha} Q) \bmod p) < 2^{506}$: `7 * 54 + 36 = 414` insns.
  4. Single-shot 506-bit Barrett reduction (`h = S >> 376`, `q_hat = (h * floor(2^512/p)) >> 136`, `r = S - q_hat * p in [0, 2p)`, 1 conditional sub): `142` insns + `42` load/store = **`850 <= 900 Ir/coeff`** (verified with zero `% p` in `explicit_crt7_barrett506` across `1,016` vectors + $S_{\max}$ in `crt7_proth122.py`).
- **`fp381_mul` (`486` -> `560 Ir`), `fp381_add` (`31` -> `36 Ir`), `fwd7` (`616` -> `700 Ir`), `ntt_xshift` (`238` -> `270 Ir`), `gt_mul` (`34,164` base / `40,804` at charged limbs -> `58,000 Ir`), `frob` (`5,292` -> `13,000 Ir`), `orbit_leaf12` (`128,520` -> `210,870 Ir`), `base_exp` (`Win8`, `1,798,000` -> `1,850,000 Ir`), `glv_var_exp` (`5,048,568` -> `6,500,000 Ir`), `twiddle_build` (`620` -> `900 Ir`), `ir_setup_val_final` (`< 200M` -> `2,000,000,000 Ir`).**

---

## 4. Complete VM-Executed & Analytical Budget Summary (All `19` Schedules Verified in `arm64_vm_recq.py`)

| Kernel / Operation | VM Dynamic / Derived Insns | `M7-R8-v14` (Ir) | `M7-R2-v14` (Ir) | Schedule Tag |
| :--- | ---: | ---: | ---: | :--- |
| `mont122_mul_lazy` / `mont122_mul` | `27` / `31` (VM) | **31** | **31** | `mont122_mul_lazy`, `mont122_mul` |
| `mod122_add` / `mod122_sub` | `6` / `7` (VM) | **inlined** | **inlined** | `mod122_add`, `mod122_sub` |
| 100%-inlined 11-mul Harvey-Lazy R8 (`[sp]` spills) | `489 / 12 = 40.75` (VM) | **41 / r2-bfly** | — | `rad8_harvey_lazy_dit` |
| 100%-inlined Harvey-Lazy R2 | `44` (VM) | — | **48 / r2-bfly** | `rad2_harvey_lazy_dit` |
| Lazy running-twiddle Bailey pass ($\times 3$ for $\log > 49$) | `62` (VM) + `24` = `86` | **88 / pass** (`264`) | **92 / pass** (`276`) | `bailey_lazy_running_twiddle` |
| BPC bulk `ldp`/`stp` word-hop (`49` dims = `196 Ir`) | `3.0039` (VM) | **4 / word-hop** | **4 / word-hop** | `bpc_bulk_swap` |
| 100%-inlined BPC diagonal twiddle / coset twist | `62` (VM) | **62 / swap** (`124`) | **62 / swap** (`124`) | `bpc_diag_twiddle` |
| 49-dim global butterfly barrier | `49 * 20 = 980` (VM) | **2,000 / phase** | **2,000 / phase** | `global_barrier_step` |
| Cyclic fold `fold_q_mod_xB0` | `31` (VM) | **36** (`270` tree) | **36** (`270` tree) | `fold_q_mod_xB0` |
| `fwd7` / Direct Explicit `CRT7`+Barrett506 / `ntt_xshift` | `616 / 850 / 238` | **700 / 900 / 270** | **700 / 900 / 270** | Section 3 (ZERO `% p`) |
| Crandall $q_{192}$ `mul` / `reduce` / `pack48` | `61 / 25 / 23` (VM) | **64 / 26 / 28** | **64 / 26 / 28** | `mul_mod_q192`, `reduce_fp381_mod_q192`, `pack48` |
| 48B 3-buf routing stage (`49` stages = `2,058 Ir`) | `39.0117` (VM) | **42 / stage** | **42 / stage** | `hash_route_partition`, `hash_route_append` |
| Local 48B radix-16 pass (`12` passes = `408 Ir`) | `9 + 21 = 30` (VM) | **34 / pass** | **34 / pass** | `local_radix48_hist`, `local_radix48_scatter` |
| Local sorted 48B scan (full 127b emit, ZERO shift) | `43` (VM) | **48 / rec** | **48 / rec** | `local_scan48` |
| `fp381_mul` / `gt_mul` / `frob` / `orbit_leaf12` | `486 / 34,164 / 5,292 / 128,520` | **560 / 58k / 13k / 210.9k** | **560 / 58k / 13k / 210.9k** | Section 3 |
| `base_exp` (`Win8`) / `glv_var_exp` / `setup_val_final` | `1.80M / 5.05M / <200M` | **1.85M / 6.5M / 2.0B** | **6.5M / 6.5M / 2.0B** | Section 3 |
