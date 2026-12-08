# Rechecking the numbers

Use r = 0xfffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141. In integer arithmetic, m = g = 154190447511050241256841618992519970816. The number of covered scalars g(2m+1) is 47549388207315879077745702339993423098103437080227707642225507708179503382528. All are distinct and in [0,r). The fraction lost conditionally is bounded by (m−1)/2^132, strictly below 29/1024. For exact rational checks of the thresholds, set A=g(2m+1), S=2^132, F=2^135+2^124, W=2000(m+g)+F, B=2000m+F. Each of these integer comparisons is true:

    1000*A*(S-m+1) > 399*r*S
    W^25 < 1000^25 * 2^3224
    B^20 < 1000^20 * 2^2561

The first rational is about 0.399014949798584. The total and preprocessing logarithms before rounding are 128.95647489897649 and 128.04867213738036. Integer powers above denote exponentiation.

## Finite checks for indexing and overwrites

Enumerating offsets −m through m at each center for (m,g)=(2,3), (4,7), (9,5) gives respectively 15, 63, 95 distinct scalars. The minimum is zero and the maxima are 14, 62, 94.

A separate exhaustive counting example exercises the probabilistic loss. Use 17 scalar labels, two centers 3 and 10, and three baby labels 1,2,3. For this example encode each baby label as two one-bit digits. Use two independent 2-entry tables with values in {0,1,2,3}; all 4^4=256 choices are equally likely. Process labels in increasing order and overwrite on a collision. For each table choice, label j is retained when it is the last writer in slot T0[j div 2] XOR T1[j mod 2]. Labels 1, 2, 3 survive in 144, 192, 256 choices respectively. Label 1 survives both later labels with probability (3/4)^2 (the two differences in the two position tables are independent); label 2 survives label 3 with probability 3/4. Each choice solves the two centers, and each retained label contributes two signed offsets at each center. Thus there are 2·256+4·(144+192+256)=2880 successes in 4352 (scalar,table) pairs, exactly 45/68. This measured enumeration tests the accounting for a toy dictionary; the uniform production success claim uses the per-key proof and the protected order.

The evidence consists of static identities and finite counts. There is no submitted executable, measured AArch64 kernel, or production key-recovery run. The work estimate depends on the specified reference addition and distributed instruction/transfer accounting.
