# Ten two-change certificates and a linking form obstruction

**The Lissajous record lj_2_7_11_ph1p571_1p571_0p000 has u = 2.**
The [v8 table](https://zenodo.org/records/24628415/files/u_bounds_data.json)
reported 1 ≤ u ≤ 2. We used the 21-crossing diagram in
[pd_codes.json](https://zenodo.org/records/24628415/files/pd_codes.json)
and its switch sites 9 and 15, counted from zero. The certificate gives
the full reduction. After the two changes it uses three R2 additions,
16 triangle slides, 11 R2 deletions and five R1 deletions. A search over
alternative simplifications reduced our earlier 80-move path to 37.

| Ordered diagram | Crossings | Determinant | CC and proof | Moves | L10 | L1000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [lj_2_7_11_ph1p571_1p571_0p000](lj_2_7_11_ph1p571_1p571_0p000.json) | 21 | 319 | [2](../../certs/unknotting_number_le/57cde28c7d7fc49d.cert) | 37 | 57 | 2037 |
| [kf276_outersp_s0.45_t1.75](kf276_outersp_s0.45_t1.75.json) | 16 | 49 | [2](../../certs/unknotting_number_le/fdf796c16fbdc41f.cert) | 18 | 38 | 2018 |
| [kf279_outersp_s0.5_t1.75](kf279_outersp_s0.5_t1.75.json) | 16 | 49 | [2](../../certs/unknotting_number_le/ff5ad618d8b6eb12.cert) | 16 | 36 | 2016 |
| [kf281_outersp_s0.55_t1.75](kf281_outersp_s0.55_t1.75.json) | 16 | 49 | [2](../../certs/unknotting_number_le/01b8c2a8815ae5c7.cert) | 14 | 34 | 2014 |
| [kf304_gtw_1.75pi](kf304_gtw_1.75pi.json) | 21 | 243 | [2](../../certs/unknotting_number_le/6816c0f6e027aee2.cert) | 15 | 35 | 2015 |
| [lj_4_7_9_ph0p785_1p571_0p000](lj_4_7_9_ph0p785_1p571_0p000.json) | 25 | 423 | [2](../../certs/unknotting_number_le/39bace1e1fc6e70e.cert) | 27 | 47 | 2027 |
| [lj_4_7_9_ph2p356_1p571_0p000](lj_4_7_9_ph2p356_1p571_0p000.json) | 25 | 423 | [2](../../certs/unknotting_number_le/622c52dee5d9d686.cert) | 26 | 46 | 2026 |
| [lj_5_7_9_ph0p785_0p785_0p000](lj_5_7_9_ph0p785_0p785_0p000.json) | 33 | 1849 | [2](../../certs/unknotting_number_le/b659b2eee9eb9790.cert) | 37 | 57 | 2037 |
| [lj_5_7_9_ph2p356_1p571_0p000](lj_5_7_9_ph2p356_1p571_0p000.json) | 26 | 1849 | [2](../../certs/unknotting_number_le/df24d1e6147f71f3.cert) | 35 | 55 | 2035 |
| [lj_5_7_9_ph2p356_2p356_0p000](lj_5_7_9_ph2p356_2p356_0p000.json) | 30 | 1849 | [2](../../certs/unknotting_number_le/016dbd8c639be218.cert) | 25 | 45 | 2025 |

The other nine rows use the [October corpus](https://knot-structures.stainlesssteel4u.de/downloads/knot-corpus_2026-10-31.zip).
Their strict fields gave 1 and 2. Four groups of these diagrams
share labels of determinants 49, 243, 423 and 1849. The later v8 table
already lists u = 2 for representatives kf281, kf304, lj_4_7_9 with
phases 0p785 and 1p571, and lj_5_7_9 with phases 2p356 and 1p571.
Each row has its own proof. Ten records need not represent ten distinct
knots. No priority or minimum diagram size claim is intended.

## Lower bound

Use the [Montesinos–Lickorish criterion as stated by Stoimenow,
Proposition 5.1](https://archive.intlpress.com/site/pub/files/_fulltext/journals/mrl/2004/0011/0006/MRL-2004-0011-0006-a004.pdf#page=7).
If one switch suffices for a nontrivial knot of determinant D, the first
homology of its double branched cover is cyclic with a generator whose
self-linking is ±2/D modulo one. By bilinearity every class then has
self-linking ±2x²/D for some integer x. A reduced Goeritz matrix G
presents this group and its inverse gives the pairing up to overall sign.
A coordinate class has self-linking equal up to sign to its diagonal
cofactor divided by D, modulo one. One cofactor outside both residue
sets suffices. This argument applies to switches on arbitrary diagrams.
D greater than one also rules out the unknot.

For the first row one shading gives a 12 by 12 reduced matrix with
determinant −319 and first diagonal cofactor −411. Reduce modulo 29,
a divisor of 319. The cofactor becomes 24. Dividing by two gives 12,
which is a nonsquare since 12^14 is −1 modulo 29. Its negative is also
a nonsquare since 12² is −1 modulo 29. This rules out both signs.
The opposite shading gives determinant 319 and cofactor −62, also
excluded. Thus u ≥ 2 and the 37-step certificate attains the bound.

## Checking

Run [check_findings.py](../../tools/check_findings.py) as described in
the [index](../README.md). The checker reconstructs both checkerboard
matrices from each ordered PD, verifies the determinants and diagonal
cofactors by rational elimination, exhausts both congruences modulo D
and invokes the Rust verifier on the path. The JSON indices are zero
based after dropping the first region in sorted order for each shading.

Source diagrams and tables by Werner Alois Stanggassinger and Claude
Code (Anthropic), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
We cyclically relabeled the arc numbers, computed cofactors and supplied
explicit reductions. The JSON records pin the source files and hashes.
