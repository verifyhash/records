# VerifyHash records

Everything [VerifyHash](https://verifyhash.com/research/) has published (addition chains and Boolean circuits), with who holds the best result we know of for each one.

- **56 held by VerifyHash**: 30 addition chains where ours is the entry listed at [additionchains.com](https://additionchains.com/LargeChains.html) and we know of nothing shorter, and 26 circuit targets where no published circuit we found is better on gates and depth together.
- **25 first published**: circuits with no comparable published circuit we could find. Shown, not counted as held.
- **28 held by others**: Neill Clift (26), Brian Smith (2). That is 15 rows where a shorter chain was listed after ours, 1 where a shorter chain is public elsewhere (an open pull request), and 12 rows at additionchains.com we have no chain for.
- 46 addition chains and 51 circuit targets in total. Records last updated 2026-12-12.

The same data drives https://verifyhash.com/research/ (also served as [records.json](https://verifyhash.com/research/records.json)). The result of the daily check is at https://verifyhash.com/research/status.json.

## We can be wrong

These standings are only as good as our search and our counting.

- A shorter chain or a smaller circuit may already exist in a paper, a library or a list we did not find.
- Circuit comparisons marked *as published* quote the number from the source; we did not count those circuits ourselves.
- Our own counts can contain mistakes, even though every result was re-checked with a separate evaluator before it was listed here.
- "Held" means "best we know of on the date shown", not a proof that nothing better exists.

Each row reads before → after, then how much smaller ours is in percent and as a ratio. These are operation counts (steps or gates), not measured run times.

Every result comes with a standalone verifier in its own repository, so you do not have to trust this list: run it. If you know a better result, or find an error here, please [open an issue](https://github.com/verifyhash/records/issues) or write to research@verifyhash.com. We will check it, correct the record and name you as the holder.

## Check a chain yourself

Each chain record has a `proof` entry: the repository, the pinned commit, the steps file (`k i j` per line, meaning a[k] = a[i] + a[j], starting from a[0] = 1), the modulus `m` and a `formula` for the exponent: `m-2`, `m-3`, `(m+1)/4`, `(m-3)/4`, `(m+2)/9`, `(m-7)/9`, `(2m+1)/9`, `(m-4)/9`, `t` = (T - 1)/2 where m - 1 = 2^s * T with T odd, or `invK` = K^-1 mod (m - 1). Replay the steps, count i = j as a squaring and anything else as a multiplication, and compare the last value with the formula. The [results page](https://verifyhash.com/research/) does exactly this in your browser, and also accepts a pasted chain (for example the one listed at additionchains.com) to compare it with ours.

## How it is kept up to date

- `check.py` fetches additionchains.com/LargeChains.html **once a day** (a conditional GET; nothing else is fetched and visitors cannot trigger fetches), compares every row that carries a VerifyHash chain with `records.json` and writes `out/status.json`. `parse_ac.py` reads the rows.
- The check **never edits `records.json`**. A change is shown as "being verified" until we have re-run the verifier on the new chain; only then is `records.json` updated here and on the site.
- Circuit standings have no public list to watch. They are as checked on the date in each record and are re-checked by hand when we publish something new or learn of a better circuit.
- `make_readme.py` rebuilds this README from `records.json`.

Try the check on a saved copy of the page: `VH_AC_FILE=page.html python3 check.py`.

## Counting rules

- Held by VerifyHash: chains whose listed entry at additionchains.com is ours; circuits with at least one point (gates and depth together) that no published circuit we found beats.
- First published: no comparable published circuit found; shown, not counted as held.
- The daily check covers additionchains.com. A change is shown as 'being verified' until we re-run the verifier; only then is this file updated.
- We can be wrong: a better result may exist that we did not find, and our own counts can contain mistakes. Held means best we know of on the date shown. Corrections: https://github.com/verifyhash/records/issues or research@verifyhash.com.
- Others only: rows listed at additionchains.com that we track but have no chain for. Shown for completeness, not counted as ours.
- Public elsewhere: a shorter chain we found published outside additionchains.com (e.g. an open pull request). Our chain may still be the listed one there; the row names the holder of the shorter chain and is not counted as ours.


## NIST P-384

Scalar inversion modulo the group order. [GitHub](https://github.com/verifyhash/p384-scalar-inv-418) · [doi:10.5281/zenodo.25073707](https://doi.org/10.5281/zenodo.25073707) · [release page](https://verifyhash.com/research/p384-scalar-inv-418/)

| Field | Computes | Our chain | Compared with | Holder |
|---|---|---|---|---|
| P-384 scalar | inversion n − 2 | 418 = 379S + 39M | 419 = 377S + 42M (Brian Smith, listed before ours) | **VerifyHash**: 419 → 418 steps: 0.24% fewer, 1.002× (vs [Brian Smith](https://additionchains.com/LargeChains.html)) · [Proof: VerifyHash](https://github.com/verifyhash/p384-scalar-inv-418/blob/2ab3aff025fe8fd18a5c8643567330e8915c9fdf/chain_steps.txt) |

## NIST P-256

Scalar inversion modulo the group order. [GitHub](https://github.com/verifyhash/p256-scalar-inv-281) · [doi:10.5281/zenodo.25049167](https://doi.org/10.5281/zenodo.25049167) · [release page](https://verifyhash.com/research/p256-scalar-inv-281/)

| Field | Computes | Our chain | Compared with | Holder |
|---|---|---|---|---|
| P-256 scalar | inversion n − 2 | 281 = 253S + 28M | 281 = 252S + 29M (Brian Smith) | **VerifyHash**: cost 230.6 → 230.4: 0.09% lower, 1.001×, same length (vs [Brian Smith](https://additionchains.com/LargeChains.html)) · [Proof: VerifyHash](https://github.com/verifyhash/p256-scalar-inv-281/blob/e6d5e801ce081f81a3581bdf15345a633b57cb26/chain_steps.txt) |

## secp256k1

Scalar inversion modulo the group order. [GitHub](https://github.com/verifyhash/secp256k1-scalar-inv-282) · [doi:10.5281/zenodo.25049165](https://doi.org/10.5281/zenodo.25049165) · [release page](https://verifyhash.com/research/secp256k1-scalar-inv-282/)

| Field | Computes | Our chain | Compared with | Holder |
|---|---|---|---|---|
| secp256k1 scalar | inversion n − 2 | 282 = 252S + 30M | 282 = 251S + 31M (Brian Smith) | **VerifyHash**: cost 231.8 → 231.6: 0.09% lower, 1.001×, same length (vs [Brian Smith](https://additionchains.com/LargeChains.html)) · [Proof: VerifyHash](https://github.com/verifyhash/secp256k1-scalar-inv-282/blob/729f9ca5f9402f9366b4beb118cf28e03de1fde9/chain_steps.txt) |

## Curve25519

Scalar inversion modulo the group order L. [GitHub](https://github.com/verifyhash/curve25519-scalar-inv-275) · [doi:10.5281/zenodo.25033597](https://doi.org/10.5281/zenodo.25033597) · [release page](https://verifyhash.com/research/curve25519-scalar-inv-275/)

| Field | Computes | Our chain | Compared with | Holder |
|---|---|---|---|---|
| Curve25519 scalar | inversion L − 2 | 275 = 249S + 26M | 275 = 243S + 32M (Brian Smith) | **Brian Smith**: 275 → 274 steps: 0.36% fewer, 1.004× (vs VerifyHash; [open pull request](https://github.com/dalek-cryptography/curve25519-dalek/pull/930), not listed at additionchains.com) · [Proof: Brian Smith](https://github.com/dalek-cryptography/curve25519-dalek/blob/3d56dc68d389aee67241077213c66c9439dcb30b/curve25519-dalek/src/scalar.rs#L1186) |

## Ed448

Scalar inversion modulo the group order L. [GitHub](https://github.com/verifyhash/ed448-scalar-inv-485) · [doi:10.5281/zenodo.25074433](https://doi.org/10.5281/zenodo.25074433) · [release page](https://verifyhash.com/research/ed448-scalar-inv-485/)

| Field | Computes | Our chain | Compared with | Holder |
|---|---|---|---|---|
| Ed448 scalar | inversion L − 2 | 485 = 439S + 46M | addchain 504 = 442S + 62M | **VerifyHash**: 504 → 485 steps: 3.8% fewer, 1.04× (vs [addchain](https://github.com/mmcloughlin/addchain)) · [Proof: VerifyHash](https://github.com/verifyhash/ed448-scalar-inv-485/blob/957faafd8fc0107ca0de16ce5aa065969295bd20/chain_steps.txt) |

## BLS12-381

Base field Fp and scalar field Fr. [GitHub](https://github.com/verifyhash/bls12-381-addition-chains) · [doi:10.5281/zenodo.25039706](https://doi.org/10.5281/zenodo.25039706) · [release page](https://verifyhash.com/research/bls12-381-addition-chains/)

| Field | Computes | Our chain | Compared with | Holder |
|---|---|---|---|---|
| Fp | inversion p − 2 | 440 = 378S + 62M | zkcrypto 455 · blst 460 | **VerifyHash**: 455 → 440 steps: 3.3% fewer, 1.03× (vs [zkcrypto](https://github.com/zkcrypto/bls12_381)) · [Proof: VerifyHash](https://github.com/verifyhash/bls12-381-addition-chains/blob/e2f82261cdad49974500b80d85f025721d58c73b/bls12_381_fp_inv_steps.txt) |
| Fp | inverse square root (p − 3)/4 | 437 = 375S + 62M | gnark 449 · zkcrypto 453 · blst 457 | **VerifyHash**: 449 → 437 steps: 2.7% fewer, 1.03× (vs [gnark](https://github.com/Consensys/gnark-crypto)) · [Proof: VerifyHash](https://github.com/verifyhash/bls12-381-addition-chains/blob/e2f82261cdad49974500b80d85f025721d58c73b/bls12_381_fp_invsqrt_steps.txt) |
| Fp | square root (p + 1)/4 | 437 = 375S + 62M | gnark 449 · zkcrypto 452 | **VerifyHash**: 449 → 437 steps: 2.7% fewer, 1.03× (vs [gnark](https://github.com/Consensys/gnark-crypto)) · [Proof: VerifyHash](https://github.com/verifyhash/bls12-381-addition-chains/blob/e2f82261cdad49974500b80d85f025721d58c73b/bls12_381_fp_sqrt_steps.txt) |
| Fr | inversion r − 2 | 292 = 253S + 39M | zkcrypto 300 | **Neill Clift (Crouton)**: 281 = 251S + 30M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/bls12-381-fr-inv-281.txt) |
| Fr | square-root helper (t − 1)/2 | 255 = 220S + 35M | zkcrypto 263 · gnark 264 | **VerifyHash**: 263 → 255 steps: 3.0% fewer, 1.03× (vs [zkcrypto](https://github.com/zkcrypto/bls12_381)) · [Proof: VerifyHash](https://github.com/verifyhash/bls12-381-addition-chains/blob/e2f82261cdad49974500b80d85f025721d58c73b/bls12_381_fr_sqrt_steps.txt) |

## BLS12-377

Base field Fp and scalar field Fr. [GitHub](https://github.com/verifyhash/bls12-377-addition-chains) · [doi:10.5281/zenodo.25050178](https://doi.org/10.5281/zenodo.25050178) · [release page](https://verifyhash.com/research/bls12-377-addition-chains/)

| Field | Computes | Our chain | Compared with | Holder |
|---|---|---|---|---|
| Fp | square-root helper (t − 1)/2 | 377 = 328S + 49M | gnark 386 | **Neill Clift (Crouton)**: 359 = 329S + 30M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/bls12-377-fp-sqrt-359.txt) |
| Fp | cube root (p + 2)/9 | 428 = 372S + 56M | gnark 443 | **Neill Clift (Crouton)**: 412 = 370S + 42M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/bls12-377-fp-cbrt1-412.txt) |
| Fp | cube-root helper (p − 7)/9 | 428 = 370S + 58M | gnark 443 | **Neill Clift (Crouton)**: 412 = 370S + 42M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/bls12-377-fp-cbrt2-412.txt) |
| Fp | inversion p − 2 | 432 = 375S + 57M | binary 554 | **Neill Clift (Crouton)**: 417 = 375S + 42M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/bls12-377-fp-inv-417.txt) |
| Fr | square-root helper (t − 1)/2 | 234 = 203S + 31M | gnark 242 | **Neill Clift (Crouton)**: 224 = 204S + 20M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/bls12-377-fr-sqrt-224.txt) |
| Fr | cube root (r + 2)/9 | 285 = 248S + 37M | gnark 291 | **Neill Clift (Crouton)**: 278 = 246S + 32M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/bls12-377-fr-cbrt-278.txt) |
| Fr | inversion r − 2 | 290 = 251S + 39M | binary 384 | **Neill Clift (Crouton)**: 284 = 251S + 33M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/bls12-377-fr-inv-284.txt) |

## BN254 / Grumpkin

BN254 Fp = Grumpkin Fr; BN254 Fr = Grumpkin Fp. [GitHub](https://github.com/verifyhash/bn254-addition-chains) · [doi:10.5281/zenodo.25039920](https://doi.org/10.5281/zenodo.25039920) · [release page](https://verifyhash.com/research/bn254-addition-chains/)

| Field | Computes | Our chain | Compared with | Holder |
|---|---|---|---|---|
| BN254 Fp | square root (p + 1)/4 | 291 = 250S + 41M | gnark 300 | **VerifyHash**: 300 → 291 steps: 3.0% fewer, 1.03× (vs [gnark](https://github.com/Consensys/gnark-crypto)) · [Proof: VerifyHash](https://github.com/verifyhash/bn254-addition-chains/blob/5c44dd6b90e676f9e63b42f9b7cab2b10da650e7/bn254_fp_sqrt_steps.txt) |
| BN254 Fp | inverse square root (p − 3)/4 | 291 = 250S + 41M | gnark 301 | **VerifyHash**: 301 → 291 steps: 3.3% fewer, 1.03× (vs [gnark](https://github.com/Consensys/gnark-crypto)) · [Proof: VerifyHash](https://github.com/verifyhash/bn254-addition-chains/blob/5c44dd6b90e676f9e63b42f9b7cab2b10da650e7/bn254_fp_invsqrt_steps.txt) |
| BN254 Fp | inversion p − 2 | 294 = 252S + 42M | addchain 303 | **VerifyHash**: 303 → 294 steps: 3.0% fewer, 1.03× (vs [addchain](https://github.com/mmcloughlin/addchain)) · [Proof: VerifyHash](https://github.com/verifyhash/bn254-addition-chains/blob/5c44dd6b90e676f9e63b42f9b7cab2b10da650e7/bn254_fp_inv_steps.txt) |
| BN254 Fr | square-root helper (t − 1)/2 | 260 = 221S + 39M | gnark 270 | **VerifyHash**: 270 → 260 steps: 3.7% fewer, 1.04× (vs [gnark](https://github.com/Consensys/gnark-crypto)) · [Proof: VerifyHash](https://github.com/verifyhash/bn254-addition-chains/blob/5c44dd6b90e676f9e63b42f9b7cab2b10da650e7/bn254_fr_sqrt_steps.txt) |
| BN254 Fr | inversion r − 2 | 293 = 250S + 43M | addchain 305 | **VerifyHash**: 305 → 293 steps: 3.9% fewer, 1.04× (vs [addchain](https://github.com/mmcloughlin/addchain)) · [Proof: VerifyHash](https://github.com/verifyhash/bn254-addition-chains/blob/5c44dd6b90e676f9e63b42f9b7cab2b10da650e7/bn254_fr_inv_steps.txt) |

## BW6-761

Base field Fp (761 bits). [GitHub](https://github.com/verifyhash/bw6-761-addition-chains) · [doi:10.5281/zenodo.25050180](https://doi.org/10.5281/zenodo.25050180) · [release page](https://verifyhash.com/research/bw6-761-addition-chains/)

| Field | Computes | Our chain | Compared with | Holder |
|---|---|---|---|---|
| Fp | square root (p + 1)/4 | 864 = 752S + 112M | gnark 883 | **VerifyHash**: 883 → 864 steps: 2.2% fewer, 1.02× (vs [gnark](https://github.com/Consensys/gnark-crypto)) · [Proof: VerifyHash](https://github.com/verifyhash/bw6-761-addition-chains/blob/f6d632ce548dc8d5bb70f7c09b17bf5191f3af03/bw6_761_fp_sqrt_steps.txt) |
| Fp | inverse square root (p − 3)/4 | 865 = 756S + 109M | gnark 883 | **VerifyHash**: 883 → 865 steps: 2.0% fewer, 1.02× (vs [gnark](https://github.com/Consensys/gnark-crypto)) · [Proof: VerifyHash](https://github.com/verifyhash/bw6-761-addition-chains/blob/f6d632ce548dc8d5bb70f7c09b17bf5191f3af03/bw6_761_fp_invsqrt_steps.txt) |
| Fp | cube root (2p + 1)/9 | 860 = 754S + 106M | gnark 885 | **VerifyHash**: 885 → 860 steps: 2.8% fewer, 1.03× (vs [gnark](https://github.com/Consensys/gnark-crypto)) · [Proof: VerifyHash](https://github.com/verifyhash/bw6-761-addition-chains/blob/f6d632ce548dc8d5bb70f7c09b17bf5191f3af03/bw6_761_fp_cbrt1_steps.txt) |
| Fp | cube-root helper (p − 4)/9 | 858 = 753S + 105M | gnark 884 | **VerifyHash**: 884 → 858 steps: 2.9% fewer, 1.03× (vs [gnark](https://github.com/Consensys/gnark-crypto)) · [Proof: VerifyHash](https://github.com/verifyhash/bw6-761-addition-chains/blob/f6d632ce548dc8d5bb70f7c09b17bf5191f3af03/bw6_761_fp_cbrt2_steps.txt) |
| Fp | inversion p − 2 | 865 = 758S + 107M | binary 1104 | **VerifyHash**: 1,104 → 865 steps: 21.6% fewer, 1.28× (vs plain binary) · [Proof: VerifyHash](https://github.com/verifyhash/bw6-761-addition-chains/blob/f6d632ce548dc8d5bb70f7c09b17bf5191f3af03/bw6_761_fp_inv_steps.txt) |

## Pasta (Pallas / Vesta)

Pallas Fp = Vesta Fq; Vesta Fp = Pallas Fq. [GitHub](https://github.com/verifyhash/pasta-addition-chains) · [doi:10.5281/zenodo.25037410](https://doi.org/10.5281/zenodo.25037410) · [release page](https://verifyhash.com/research/pasta-addition-chains/)

| Field | Computes | Our chain | Compared with | Holder |
|---|---|---|---|---|
| Pallas Fp | square-root helper (T − 1)/2 | 239 = 218S + 21M | pasta_curves 246 · addchain 244 | **VerifyHash**: 244 → 239 steps: 2.0% fewer, 1.02× (vs [addchain](https://github.com/mmcloughlin/addchain)) · [Proof: VerifyHash](https://github.com/verifyhash/pasta-addition-chains/blob/c2d4871aee6988d73071ad019482884ea837b1a9/pallas_sqrt_steps.txt) |
| Vesta Fp | square-root helper (T − 1)/2 | 238 = 218S + 20M | pasta_curves 247 · addchain 243 | **VerifyHash**: 243 → 238 steps: 2.1% fewer, 1.02× (vs [addchain](https://github.com/mmcloughlin/addchain)) · [Proof: VerifyHash](https://github.com/verifyhash/pasta-addition-chains/blob/c2d4871aee6988d73071ad019482884ea837b1a9/vesta_sqrt_steps.txt) |
| Pallas Fp | inversion p − 2 | 276 = 253S + 23M | addchain 283 | **VerifyHash**: 283 → 276 steps: 2.5% fewer, 1.03× (vs [addchain](https://github.com/mmcloughlin/addchain)) · [Proof: VerifyHash](https://github.com/verifyhash/pasta-addition-chains/blob/c2d4871aee6988d73071ad019482884ea837b1a9/pallas_inv_steps.txt) |
| Vesta Fp | inversion q − 2 | 275 = 253S + 22M | addchain 282 | **VerifyHash**: 282 → 275 steps: 2.5% fewer, 1.03× (vs [addchain](https://github.com/mmcloughlin/addchain)) · [Proof: VerifyHash](https://github.com/verifyhash/pasta-addition-chains/blob/c2d4871aee6988d73071ad019482884ea837b1a9/vesta_inv_steps.txt) |

## Jubjub, Bandersnatch, BabyJubjub

Scalar fields Fr. [GitHub](https://github.com/verifyhash/jubjub-bandersnatch-addition-chains) · [doi:10.5281/zenodo.25050189](https://doi.org/10.5281/zenodo.25050189) · [release page](https://verifyhash.com/research/jubjub-bandersnatch-addition-chains/)

| Field | Computes | Our chain | Compared with | Holder |
|---|---|---|---|---|
| Jubjub Fr | inversion r − 2 | 291 = 250S + 41M | zkcrypto 302 | **VerifyHash**: 302 → 291 steps: 3.6% fewer, 1.04× (vs [zkcrypto](https://github.com/zkcrypto/jubjub)) · [Proof: VerifyHash](https://github.com/verifyhash/jubjub-bandersnatch-addition-chains/blob/97915bf506e2db9acc7c396d18ff1b98096451d4/jubjub_fr_inv_steps.txt) |
| Jubjub Fr | square root (r + 1)/4 | 289 = 247S + 42M | zkcrypto 371 (pow_vartime) | **VerifyHash**: 371 → 289 steps: 22.1% fewer, 1.28× (vs [zkcrypto](https://github.com/zkcrypto/jubjub)) · [Proof: VerifyHash](https://github.com/verifyhash/jubjub-bandersnatch-addition-chains/blob/97915bf506e2db9acc7c396d18ff1b98096451d4/jubjub_fr_sqrt_steps.txt) |
| Bandersnatch Fr | inversion r − 2 | 293 = 251S + 42M | addchain 302 | **VerifyHash**: 302 → 293 steps: 3.0% fewer, 1.03× (vs [addchain](https://github.com/mmcloughlin/addchain)) · [Proof: VerifyHash](https://github.com/verifyhash/jubjub-bandersnatch-addition-chains/blob/97915bf506e2db9acc7c396d18ff1b98096451d4/bandersnatch_fr_inv_steps.txt) |
| Bandersnatch Fr | square-root helper (t − 1)/2 | 285 = 245S + 40M | addchain 296 | **VerifyHash**: 296 → 285 steps: 3.7% fewer, 1.04× (vs [addchain](https://github.com/mmcloughlin/addchain)) · [Proof: VerifyHash](https://github.com/verifyhash/jubjub-bandersnatch-addition-chains/blob/97915bf506e2db9acc7c396d18ff1b98096451d4/bandersnatch_fr_sqrt_steps.txt) |
| BabyJubjub Fr | inversion r − 2 | 291 = 246S + 45M | addchain 301 | **VerifyHash**: 301 → 291 steps: 3.3% fewer, 1.03× (vs [addchain](https://github.com/mmcloughlin/addchain)) · [Proof: VerifyHash](https://github.com/verifyhash/jubjub-bandersnatch-addition-chains/blob/97915bf506e2db9acc7c396d18ff1b98096451d4/babyjubjub_fr_inv_steps.txt) |
| BabyJubjub Fr | square-root helper (t − 1)/2 | 284 = 242S + 42M | addchain 295 | **VerifyHash**: 295 → 284 steps: 3.7% fewer, 1.04× (vs [addchain](https://github.com/mmcloughlin/addchain)) · [Proof: VerifyHash](https://github.com/verifyhash/jubjub-bandersnatch-addition-chains/blob/97915bf506e2db9acc7c396d18ff1b98096451d4/babyjubjub_fr_sqrt_steps.txt) |

## ZK hash S-boxes and more

Inverse S-boxes x^(1/α) for Poseidon-style hashes, plus Stark252 and secq256k1. [GitHub](https://github.com/verifyhash/zk-sbox-addition-chains) · [doi:10.5281/zenodo.25074435](https://doi.org/10.5281/zenodo.25074435) · [release page](https://verifyhash.com/research/zk-sbox-addition-chains/)

| Field | Computes | Our chain | Compared with | Holder |
|---|---|---|---|---|
| BN254 Fr | x^(1/5) | 295 = 251S + 44M | addchain 307 | **VerifyHash**: 307 → 295 steps: 3.9% fewer, 1.04× (vs [addchain](https://github.com/mmcloughlin/addchain)) · [Proof: VerifyHash](https://github.com/verifyhash/zk-sbox-addition-chains/blob/49a60fa47d7f0867986371c9631ddb115ab00895/bn254_fr_inv5_steps.txt) |
| BN254 Fr | x^(1/7) | 292 = 250S + 42M | addchain 301 | **VerifyHash**: 301 → 292 steps: 3.0% fewer, 1.03× (vs [addchain](https://github.com/mmcloughlin/addchain)) · [Proof: VerifyHash](https://github.com/verifyhash/zk-sbox-addition-chains/blob/49a60fa47d7f0867986371c9631ddb115ab00895/bn254_fr_inv7_steps.txt) |
| BLS12-381 Fr | x^(1/5) | 291 = 251S + 40M | addchain 305 | **Neill Clift (Crouton + Codex)**: 277 = 245S + 32M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/bls12-381-fr-inv5-277.txt) |
| BLS12-381 Fr | x^(1/7) | 294 = 249S + 45M | addchain 305 | **Neill Clift (Crouton + Codex)**: 282 = 247S + 35M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/bls12-381-fr-inv7-282.txt) |
| Pallas Fp | x^(1/5) | 279 = 253S + 26M | addchain 290 | **Neill Clift (Crouton + Codex)**: 276 = 250S + 26M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/pallas-fp-inv5-276.txt) |
| Vesta Fp | x^(1/5) | 280 = 254S + 26M | addchain 290 | **Neill Clift (Crouton + Codex)**: 276 = 251S + 25M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/vesta-fp-inv5-276.txt) |
| Stark252 Fp | x^(1/3) | 264 = 250S + 14M | addchain 266 | **Neill Clift (Crouton + Codex)**: 261 = 250S + 11M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/stark252-fp-inv3-261.txt) |
| Stark252 Fp | inversion p − 2 | 262 = 250S + 12M | addchain 269 | **Neill Clift (Crouton + Codex)**: 261 = 250S + 11M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/stark252-fp-inv-261.txt) |
| secq256k1 Fp | square-root helper (t − 1)/2 | 280 = 248S + 32M | addchain 285 | **Neill Clift (our prefix + Codex)**: 275 = 245S + 30M · [Proof: Neill Clift](https://additionchains.com/LargeChains/ParameterChains/secq256k1-fp-sqrt-275.txt) |

## Held by others, no chain from us

Rows at additionchains.com where we have not published a chain. Shown so the list of who holds what is complete.

| Field | Computes | Our chain | Compared with | Holder |
|---|---|---|---|---|
| NIST P-521 scalar | inversion n − 2 | — | — | **Brian Smith**: 563 = 516S + 47M · [Proof: Brian Smith](https://additionchains.com/p521-scalar-inverse-563.txt) |
| secp256k1 field | p − 3 = 2^256 − 2^32 − 980 | — | — | **Neill Clift**: 268 = 255S + 13M · [Proof: Neill Clift](https://additionchains.com/LargeChains/secp256k1_field_inverse_268.txt) |
| NIST P-192 field | inversion p − 2 | — | — | **Neill Clift**: 202 = 191S + 11M · [Proof: Neill Clift](https://additionchains.com/LargeChains/P-192_field_inverse_202.txt) |
| M-221 field | inversion p − 2 (230 is optimal) | — | — | **Neill Clift**: 230 = 220S + 10M · [Proof: Neill Clift](https://additionchains.com/LargeChains/M-221_field_inverse_230.txt) |
| E-222 field | inversion p − 2 | — | — | **Neill Clift**: 232 = 220S + 12M · [Proof: Neill Clift](https://additionchains.com/LargeChains/E-222_field_inverse_232.txt) |
| Curve1174 field | inversion p − 2 | — | — | **Neill Clift**: 261 = 250S + 11M · [Proof: Neill Clift](https://additionchains.com/LargeChains/Curve1174_field_inverse_261.txt) |
| E-382 field | inversion p − 2 | — | — | **Neill Clift**: 393 = 381S + 12M · [Proof: Neill Clift](https://additionchains.com/LargeChains/E-382_field_inverse_393.txt) |
| M-383 / Curve383187 field | inversion p − 2 | — | — | **Neill Clift**: 395 = 382S + 13M · [Proof: Neill Clift](https://additionchains.com/LargeChains/M-383_Curve383187_field_inverse_395.txt) |
| Curve41417 field | inversion p − 2 | — | — | **Neill Clift**: 424 = 413S + 11M · [Proof: Neill Clift](https://additionchains.com/LargeChains/Curve41417_field_inverse_424.txt) |
| M-511 field | inversion p − 2 | — | — | **Neill Clift**: 524 = 510S + 14M · [Proof: Neill Clift](https://additionchains.com/LargeChains/M-511_field_inverse_524.txt) |
| NIST P-521 field | inversion p − 2 | — | — | **Neill Clift**: 532 = 520S + 12M · [Proof: Neill Clift](https://additionchains.com/LargeChains/P-521_field_inverse_532.txt) |
| NIST P-384 field | square root (p + 1)/4 | — | — | **Neill Clift**: 394 = 381S + 13M · [Proof: Neill Clift](https://additionchains.com/LargeChains/P-384_sqrt_394.txt) |

## Hash-function and ChaCha20 circuits

Boolean circuits over {AND, XOR, XNOR}, no NOT gates, no dead gates. Gates · AND gates · gate depth · AND-depth.

| Target | Our circuits | Compared with | Holder |
|---|---|---|---|
| [SHA-256 compression, fixed IV (512 in)](https://github.com/verifyhash/sha256-boolean-circuits/tree/7cc1cfb46e3e440e87b6b02d5ea4251854def97a) | 109,078 g · 21,827 AND · d 5,159 · AD 1,604<br>109,900 g · 22,355 AND · d 5,036 · AD 1,560 (better on all five NIST metrics)<br>177,893 g · AD 448 | NIST sha256-input512: 115,882 g · 22,385 AND · d 5,403 · AD 1,604 *(counted by us)* | **VerifyHash**: 115,882 → 109,078 gates: 5.9% fewer, 1.06× (vs [NIST sha256-input512](https://github.com/usnistgov/Circuits)) · [Proof: VerifyHash](https://github.com/verifyhash/sha256-boolean-circuits/tree/7cc1cfb46e3e440e87b6b02d5ea4251854def97a) · [DOI](https://doi.org/10.5281/zenodo.25098484) |
| [SHA-256 compression, variable IV (768 in)](https://github.com/verifyhash/sha256-boolean-circuits/tree/7cc1cfb46e3e440e87b6b02d5ea4251854def97a) | 111,985 g · 22,266 AND · d 5,236 · AD 1,607<br>112,441 g · 22,596 AND · d 5,188 · AD 1,596<br>181,843 g · AD 455 | NIST sha256-iv256+input512: 118,287 g · 22,632 AND · d 5,458 · AD 1,607 *(counted by us)*<br>Goldfeder et al. (2015/CGGN17): 116,246 g · 22,272 AND *(as published)*<br>Bristol Fashion sha256: 135,073 g · 22,573 AND *(as published)* | **VerifyHash**: 116,246 → 111,985 gates: 3.7% fewer, 1.04× (vs [Goldfeder et al.](https://eprint.iacr.org/2017/566)) · [Proof: VerifyHash](https://github.com/verifyhash/sha256-boolean-circuits/tree/7cc1cfb46e3e440e87b6b02d5ea4251854def97a) · [DOI](https://doi.org/10.5281/zenodo.25098484) |
| [SHA-1 compression, fixed IV (512 in)](https://github.com/verifyhash/sha1-boolean-circuits/tree/894ea0f52536c7d650cce1586cf63fd5d02430f1) | 53,309 g · 10,552 AND · d 6,670 · AD 2,163<br>90,143 g · AD 504 | ZKBoo (USENIX Security 2016): ~11,355 AND (count only, no gate list) *(as published)*<br>Bristol sha-1: 106,601 g · 37,300 AND *(as published)* | **VerifyHash**: 11,355 → 10,552 AND gates: 7.1% fewer, 1.08× (vs [ZKBoo](https://eprint.iacr.org/2016/163)) · [Proof: VerifyHash](https://github.com/verifyhash/sha1-boolean-circuits/tree/894ea0f52536c7d650cce1586cf63fd5d02430f1) · [DOI](https://doi.org/10.5281/zenodo.25098629) |
| [SHA-1 compression, variable IV (672 in)](https://github.com/verifyhash/sha1-boolean-circuits/tree/894ea0f52536c7d650cce1586cf63fd5d02430f1) | 55,384 g · 10,953 AND · d 6,711 · AD 2,165<br>91,892 g · AD 509 | ZKBoo (USENIX Security 2016): ~11,355 AND (count only) *(as published)* | **VerifyHash**: 11,355 → 10,953 AND gates: 3.5% fewer, 1.04× (vs [ZKBoo](https://eprint.iacr.org/2016/163)) · [Proof: VerifyHash](https://github.com/verifyhash/sha1-boolean-circuits/tree/894ea0f52536c7d650cce1586cf63fd5d02430f1) · [DOI](https://doi.org/10.5281/zenodo.25098629) |
| [SHA-512 compression, variable IV (1,536 in)](https://github.com/verifyhash/sha512-boolean-circuits/tree/d396b726327d43071a174df910f41a732db298c3) | 289,811 g · 57,566 AND · AD 3,303<br>290,341 g · 57,971 AND · AD 3,286<br>502,086 g · AD 685 | Bristol Fashion sha512: 349,617 g · 57,947 AND · AD 3,303 *(as published)* | **VerifyHash**: 349,617 → 289,811 gates: 17.1% fewer, 1.21× (vs [Bristol Fashion](https://nigelsmart.github.io/MPC-Circuits/)) · [Proof: VerifyHash](https://github.com/verifyhash/sha512-boolean-circuits/tree/d396b726327d43071a174df910f41a732db298c3) · [DOI](https://doi.org/10.5281/zenodo.25098552) |
| [SHA-512 compression, fixed IV (1,024 in)](https://github.com/verifyhash/sha512-boolean-circuits/tree/d396b726327d43071a174df910f41a732db298c3) | 283,973 g · 56,697 AND · AD 3,301<br>494,032 g · AD 677 | — | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/sha512-boolean-circuits/tree/d396b726327d43071a174df910f41a732db298c3) · [DOI](https://doi.org/10.5281/zenodo.25098552) |
| [BLAKE3 compression (64-byte root block / full 896 in)](https://github.com/verifyhash/blake3-blake2s-boolean-circuits/tree/970bbca80a848cb16b5439c48e99245e9ed6ee7a) | 57,571 g · 10,173 AND · AD 625 (64-byte block)<br>116,384 g · AD 285<br>58,724 g · 10,298 AND (full compression) | — | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/blake3-blake2s-boolean-circuits/tree/970bbca80a848cb16b5439c48e99245e9ed6ee7a) · [DOI](https://doi.org/10.5281/zenodo.25097979) |
| [BLAKE2s-256 (64-byte message / full 833 in)](https://github.com/verifyhash/blake3-blake2s-boolean-circuits/tree/970bbca80a848cb16b5439c48e99245e9ed6ee7a) | 82,747 g · 14,589 AND · AD 883 (64-byte message)<br>167,131 g · AD 405<br>84,173 g · 14,714 AND (full compression) | — | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/blake3-blake2s-boolean-circuits/tree/970bbca80a848cb16b5439c48e99245e9ed6ee7a) · [DOI](https://doi.org/10.5281/zenodo.25097979) |
| [ChaCha20 block function (384 in / 512-bit state)](https://github.com/verifyhash/chacha20-boolean-circuits/tree/03969b467f1e3e450217f22a82a32706fe55b13f) | 61,444 g · 10,400 AND · AD 1,730 (key, counter, nonce)<br>106,669 g · AD 465<br>61,984 g · 10,416 AND (general state) | Textbook ripple-carry count: 10,416 AND (no published gate list found) *(counted by us)* | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/chacha20-boolean-circuits/tree/03969b467f1e3e450217f22a82a32706fe55b13f) · [DOI](https://doi.org/10.5281/zenodo.25099259) |

## Poly1305 circuits (mod 2^130-5)

RFC 8439 Poly1305 over {AND, XOR, XNOR}, no NOT gates, no dead gates. Clamped key r (106 active bits). Gates · AND gates · gate depth · AND-depth. [GitHub](https://github.com/verifyhash/poly1305-boolean-circuits) · [doi:10.5281/zenodo.25106946](https://doi.org/10.5281/zenodo.25106946)

| Target | Our circuits | Compared with | Holder |
|---|---|---|---|
| [Poly1305 clamped multiply (a·r) mod 2^130-5 (236 in)](https://github.com/verifyhash/poly1305-boolean-circuits/tree/f8e9b972425ca973abca763f68ff7825fe932528) | 56,179 g · 16,221 AND · AD 196<br>114,463 g · 34,730 AND · GD 79 · AD 31<br>115,045 g · 35,119 AND · GD 72 · AD 27 | — | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/poly1305-boolean-circuits/tree/f8e9b972425ca973abca763f68ff7825fe932528) · [DOI](https://doi.org/10.5281/zenodo.25106946) |
| [Poly1305 16-byte block step ((acc+m+2^128)·r) mod 2^130-5 (364 in)](https://github.com/verifyhash/poly1305-boolean-circuits/tree/f8e9b972425ca973abca763f68ff7825fe932528) | 57,394 g · 16,480 AND · AD 392<br>117,631 g · 35,555 AND · GD 94 · AD 40<br>117,953 g · 36,351 AND · GD 80 · AD 33 | — | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/poly1305-boolean-circuits/tree/f8e9b972425ca973abca763f68ff7825fe932528) · [DOI](https://doi.org/10.5281/zenodo.25106946) |
| [Poly1305 one-block MAC, RFC 8439 (362 in)](https://github.com/verifyhash/poly1305-boolean-circuits/tree/f8e9b972425ca973abca763f68ff7825fe932528) | 56,934 g · 16,324 AND · AD 322<br>115,458 g · 35,565 AND · GD 79 · AD 33 | — | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/poly1305-boolean-circuits/tree/f8e9b972425ca973abca763f68ff7825fe932528) · [DOI](https://doi.org/10.5281/zenodo.25106946) |

## AES Cipher and InvCipher circuits

FIPS 197 AES-128/192/256 encryption (Cipher) and decryption (InvCipher) as flat circuits over {AND, XOR, XNOR}, no NOT gates, no dead gates. Inputs are the block and the pre-expanded round keys (no key schedule), as in the NIST aes-cipher / aes-invcipher tables. Gates · AND gates · gate depth · AND-depth. [GitHub](https://github.com/verifyhash/aes-cipher-invcipher-boolean-circuits) · [doi:10.5281/zenodo.25107206](https://doi.org/10.5281/zenodo.25107206)

| Target | Our circuits | Compared with | Holder |
|---|---|---|---|
| [AES-128 Cipher, flat, pre-expanded round keys (1536 in)](https://github.com/verifyhash/aes-cipher-invcipher-boolean-circuits/tree/47e194ace184fa56518354e6017aefe08d06a3a9) | 24,416 g · 4,480 AND · GD 326 · AD 50<br>21,056 g · 5,120 AND · GD 367 · AD 70<br>26,816 g · 5,600 AND · GD 317 · AD 30<br>34,180 g · 5,600 AND · GD 168 · AD 30<br>30,340 g · 9,440 AND · GD 138 · AD 40 | NIST aes-cipher: min 4,640 AND (26,816 g, GD 388, AD 50); min 22,176 g (5,120 AND, GD 286, AD 50); min GD 158 (29,060 g, 7,200 AND, AD 40); min AD 30 (7,520 AND, 40,900 g, GD 188) *(as published)* | **VerifyHash**: 158 → 138 levels: 12.7% fewer, 1.14× (vs [NIST](https://github.com/usnistgov/Circuits/tree/master/data/slp/aes/aes-cipher), gate depth; also fewer AND (4,640 → 4,480) and fewer gates (22,176 → 21,056)) · [Proof: VerifyHash](https://github.com/verifyhash/aes-cipher-invcipher-boolean-circuits/tree/47e194ace184fa56518354e6017aefe08d06a3a9) · [DOI](https://doi.org/10.5281/zenodo.25107206) |
| [AES-192 Cipher, flat, pre-expanded round keys (1792 in)](https://github.com/verifyhash/aes-cipher-invcipher-boolean-circuits/tree/47e194ace184fa56518354e6017aefe08d06a3a9) | 29,344 g · 5,376 AND · GD 392 · AD 60<br>25,312 g · 6,144 AND · GD 441 · AD 84<br>32,224 g · 6,720 AND · GD 381 · AD 36<br>41,068 g · 6,720 AND · GD 202 · AD 36<br>36,460 g · 11,328 AND · GD 166 · AD 48 | NIST aes-cipher: min 5,568 AND (32,224 g, GD 466, AD 60); min 26,656 g (6,144 AND, GD 344, AD 60); min GD 190 (34,924 g, 8,640 AND, AD 48); min AD 36 (9,024 AND, 49,132 g, GD 226) *(as published)* | **VerifyHash**: 190 → 166 levels: 12.6% fewer, 1.14× (vs [NIST](https://github.com/usnistgov/Circuits/tree/master/data/slp/aes/aes-cipher), gate depth; also fewer AND (5,568 → 5,376) and fewer gates (26,656 → 25,312)) · [Proof: VerifyHash](https://github.com/verifyhash/aes-cipher-invcipher-boolean-circuits/tree/47e194ace184fa56518354e6017aefe08d06a3a9) · [DOI](https://doi.org/10.5281/zenodo.25107206) |
| [AES-256 Cipher, flat, pre-expanded round keys (2048 in)](https://github.com/verifyhash/aes-cipher-invcipher-boolean-circuits/tree/47e194ace184fa56518354e6017aefe08d06a3a9) | 34,272 g · 6,272 AND · GD 458 · AD 70<br>29,568 g · 7,168 AND · GD 515 · AD 98<br>37,632 g · 7,840 AND · GD 445 · AD 42<br>47,956 g · 7,840 AND · GD 236 · AD 42<br>42,580 g · 13,216 AND · GD 194 · AD 56 | NIST aes-cipher: min 6,496 AND (37,632 g, GD 544, AD 70); min 31,136 g (7,168 AND, GD 402, AD 70); min GD 222 (40,788 g, 10,080 AND, AD 56); min AD 42 (10,528 AND, 57,364 g, GD 264) *(as published)* | **VerifyHash**: 222 → 194 levels: 12.6% fewer, 1.14× (vs [NIST](https://github.com/usnistgov/Circuits/tree/master/data/slp/aes/aes-cipher), gate depth; also fewer AND (6,496 → 6,272) and fewer gates (31,136 → 29,568)) · [Proof: VerifyHash](https://github.com/verifyhash/aes-cipher-invcipher-boolean-circuits/tree/47e194ace184fa56518354e6017aefe08d06a3a9) · [DOI](https://doi.org/10.5281/zenodo.25107206) |
| [AES-128 InvCipher, flat, pre-expanded round keys (1536 in)](https://github.com/verifyhash/aes-cipher-invcipher-boolean-circuits/tree/47e194ace184fa56518354e6017aefe08d06a3a9) | 24,736 g · 4,480 AND · GD 425 · AD 50<br>21,376 g · 5,120 AND · GD 408 · AD 70<br>28,416 g · 5,600 AND · GD 415 · AD 30<br>36,020 g · 5,600 AND · GD 196 · AD 30<br>29,300 g · 8,800 AND · GD 156 · AD 40 | NIST aes-invcipher: min 4,640 AND (28,712 g, GD 403, AD 50); min 23,432 g (5,120 AND, GD 353, AD 50); min GD 196 (30,184 g, 5,760 AND, AD 40); min AD 40 (5,440 AND, 28,104 g, GD 206) *(as published)* | **VerifyHash**: 196 → 156 levels: 20.4% fewer, 1.26× (vs [NIST](https://github.com/usnistgov/Circuits/tree/master/data/slp/aes/aes-invcipher), gate depth; also fewer AND (4,640 → 4,480) and fewer gates (23,432 → 21,376)) · [Proof: VerifyHash](https://github.com/verifyhash/aes-cipher-invcipher-boolean-circuits/tree/47e194ace184fa56518354e6017aefe08d06a3a9) · [DOI](https://doi.org/10.5281/zenodo.25107206) |
| [AES-192 InvCipher, flat, pre-expanded round keys (1792 in)](https://github.com/verifyhash/aes-cipher-invcipher-boolean-circuits/tree/47e194ace184fa56518354e6017aefe08d06a3a9) | 29,728 g · 5,376 AND · GD 513 · AD 60<br>25,696 g · 6,144 AND · GD 492 · AD 84<br>34,144 g · 6,720 AND · GD 501 · AD 36<br>43,292 g · 6,720 AND · GD 236 · AD 36<br>35,228 g · 10,560 AND · GD 188 · AD 48 | NIST aes-invcipher: min 5,568 AND (34,520 g, GD 485, AD 60); min 28,184 g (6,144 AND, GD 425, AD 60); min GD 236 (36,312 g, 6,912 AND, AD 48); min AD 48 (6,528 AND, 33,816 g, GD 248) *(as published)* | **VerifyHash**: 236 → 188 levels: 20.3% fewer, 1.26× (vs [NIST](https://github.com/usnistgov/Circuits/tree/master/data/slp/aes/aes-invcipher), gate depth; also fewer AND (5,568 → 5,376) and fewer gates (28,184 → 25,696)) · [Proof: VerifyHash](https://github.com/verifyhash/aes-cipher-invcipher-boolean-circuits/tree/47e194ace184fa56518354e6017aefe08d06a3a9) · [DOI](https://doi.org/10.5281/zenodo.25107206) |
| [AES-256 InvCipher, flat, pre-expanded round keys (2048 in)](https://github.com/verifyhash/aes-cipher-invcipher-boolean-circuits/tree/47e194ace184fa56518354e6017aefe08d06a3a9) | 34,720 g · 6,272 AND · GD 601 · AD 70<br>30,016 g · 7,168 AND · GD 576 · AD 98<br>39,872 g · 7,840 AND · GD 587 · AD 42<br>50,564 g · 7,840 AND · GD 276 · AD 42<br>41,156 g · 12,320 AND · GD 220 · AD 56 | NIST aes-invcipher: min 6,496 AND (40,328 g, GD 567, AD 70); min 32,936 g (7,168 AND, GD 497, AD 70); min GD 276 (42,440 g, 8,064 AND, AD 56); min AD 56 (7,616 AND, 39,528 g, GD 290) *(as published)* | **VerifyHash**: 276 → 220 levels: 20.3% fewer, 1.25× (vs [NIST](https://github.com/usnistgov/Circuits/tree/master/data/slp/aes/aes-invcipher), gate depth; also fewer AND (6,496 → 6,272) and fewer gates (32,936 → 30,016)) · [Proof: VerifyHash](https://github.com/verifyhash/aes-cipher-invcipher-boolean-circuits/tree/47e194ace184fa56518354e6017aefe08d06a3a9) · [DOI](https://doi.org/10.5281/zenodo.25107206) |

## Keccak-f[1600] circuits

The full 24-round FIPS 202 Keccak-f[1600] permutation (the core of SHA-3 and SHAKE) as flat circuits over {AND, XOR, XNOR}, no NOT gates, no dead gates. 1600 in, 1600 out. Gates · AND gates · gate depth · AND-depth. [GitHub](https://github.com/verifyhash/keccak-f1600-boolean-circuits) · [doi:10.5281/zenodo.25108395](https://doi.org/10.5281/zenodo.25108395)

| Target | Our circuits | Compared with | Holder |
|---|---|---|---|
| [Keccak-f[1600] permutation, 24 rounds (1600 in)](https://github.com/verifyhash/keccak-f1600-boolean-circuits/tree/9a1769ab4690b7d14401eae7b6cbbac1ec7e3c0c) | 176,640 g · 38,400 AND · GD 169 · AD 24<br>177,280 g · 38,400 AND · GD 168 · AD 24<br>190,720 g · 38,400 AND · GD 161 · AD 24<br>200,320 g · 38,400 AND · GD 156 · AD 24<br>223,040 g · 38,400 AND · GD 144 · AD 24 | Bristol Fashion Keccak_f.txt (Smart et al.): 192,086 g (38,400 AND + 115,200 XOR + 38,486 INV) · GD 193 · AD 24 *(counted by us)* | **VerifyHash**: 192,086 → 176,640 gates: 8.0% fewer, 1.09× (vs [Bristol Fashion Keccak_f.txt](https://nigelsmart.github.io/MPC-Circuits/Keccak_f.txt), also lower gate depth (193 → 169, or 144 at 223,040 g) and no NOT gates (38,486 INV → 0) at the same 38,400 AND and AND-depth 24) · [Proof: VerifyHash](https://github.com/verifyhash/keccak-f1600-boolean-circuits/tree/9a1769ab4690b7d14401eae7b6cbbac1ec7e3c0c) · [DOI](https://doi.org/10.5281/zenodo.25108395) |

## SHA3 and SHAKE single-block circuits

FIPS 202 SHA3-256, SHA3-512, SHAKE128 and SHAKE256 for one fixed-length, single-block message (padding folded in, only the output lanes of the last round kept) as flat circuits over {AND, XOR, XNOR}, no NOT gates, no dead gates. Canonical FIPS 202 bit order. Gates · AND gates · gate depth · AND-depth. [GitHub](https://github.com/verifyhash/sha3-shake-boolean-circuits) · [doi:10.5281/zenodo.25108570](https://doi.org/10.5281/zenodo.25108570)

| Target | Our circuits | Compared with | Holder |
|---|---|---|---|
| [SHA3-256, 256-bit message → 256-bit digest (single block)](https://github.com/verifyhash/sha3-shake-boolean-circuits/tree/f7c0e6cef4de49bd934c5adae25292f57d89502c) | 169,728 g · 37,056 AND · GD 165 · AD 24<br>212,352 g · 37,056 AND · GD 142 · AD 24 | Bristol Fashion Keccak_f.txt (Smart et al.): unspecialized Keccak-f[1600] permutation, not a padded single-block hash; 192,086 g (38,400 AND + 115,200 XOR + 38,486 INV) · GD 193 · AD 24. Shown for scale only. *(counted by us)* | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/sha3-shake-boolean-circuits/tree/f7c0e6cef4de49bd934c5adae25292f57d89502c) · [DOI](https://doi.org/10.5281/zenodo.25108570) |
| [SHA3-256, 512-bit message → 256-bit digest (single block, 2-to-1 Merkle compression)](https://github.com/verifyhash/sha3-shake-boolean-circuits/tree/f7c0e6cef4de49bd934c5adae25292f57d89502c) | 170,304 g · 37,056 AND · GD 167 · AD 24<br>212,928 g · 37,056 AND · GD 143 · AD 24 | Bristol Fashion Keccak_f.txt (Smart et al.): unspecialized Keccak-f[1600] permutation, not a padded single-block hash; 192,086 g (38,400 AND + 115,200 XOR + 38,486 INV) · GD 193 · AD 24. Shown for scale only. *(counted by us)* | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/sha3-shake-boolean-circuits/tree/f7c0e6cef4de49bd934c5adae25292f57d89502c) · [DOI](https://doi.org/10.5281/zenodo.25108570) |
| [SHA3-512, 512-bit message → 512-bit digest (single block)](https://github.com/verifyhash/sha3-shake-boolean-circuits/tree/f7c0e6cef4de49bd934c5adae25292f57d89502c) | 171,328 g · 37,312 AND · GD 167 · AD 24<br>214,336 g · 37,312 AND · GD 143 · AD 24 | Bristol Fashion Keccak_f.txt (Smart et al.): unspecialized Keccak-f[1600] permutation, not a padded single-block hash; 192,086 g (38,400 AND + 115,200 XOR + 38,486 INV) · GD 193 · AD 24. Shown for scale only. *(counted by us)* | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/sha3-shake-boolean-circuits/tree/f7c0e6cef4de49bd934c5adae25292f57d89502c) · [DOI](https://doi.org/10.5281/zenodo.25108570) |
| [SHAKE128, 256-bit message → 256-bit output (single block)](https://github.com/verifyhash/sha3-shake-boolean-circuits/tree/f7c0e6cef4de49bd934c5adae25292f57d89502c) | 169,728 g · 37,056 AND · GD 165 · AD 24<br>212,352 g · 37,056 AND · GD 142 · AD 24 | Bristol Fashion Keccak_f.txt (Smart et al.): unspecialized Keccak-f[1600] permutation, not a padded single-block hash; 192,086 g (38,400 AND + 115,200 XOR + 38,486 INV) · GD 193 · AD 24. Shown for scale only. *(counted by us)* | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/sha3-shake-boolean-circuits/tree/f7c0e6cef4de49bd934c5adae25292f57d89502c) · [DOI](https://doi.org/10.5281/zenodo.25108570) |
| [SHAKE256, 256-bit message → 512-bit output (single block)](https://github.com/verifyhash/sha3-shake-boolean-circuits/tree/f7c0e6cef4de49bd934c5adae25292f57d89502c) | 170,752 g · 37,312 AND · GD 165 · AD 24<br>213,760 g · 37,312 AND · GD 142 · AD 24 | Bristol Fashion Keccak_f.txt (Smart et al.): unspecialized Keccak-f[1600] permutation, not a padded single-block hash; 192,086 g (38,400 AND + 115,200 XOR + 38,486 INV) · GD 193 · AD 24. Shown for scale only. *(counted by us)* | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/sha3-shake-boolean-circuits/tree/f7c0e6cef4de49bd934c5adae25292f57d89502c) · [DOI](https://doi.org/10.5281/zenodo.25108570) |

## ML-DSA (FIPS 204) arithmetic circuits (mod q = 8380417)

NIST FIPS 204 ML-DSA rounding and modular-arithmetic primitives for q = 8380417 = 2^23 - 2^13 + 1 as flat circuits over {AND, XOR, XNOR}, no NOT gates, no dead gates, two profiles per target (fewest AND gates, lowest AND-depth). LSB-first bit order, signed r0 in two's complement. Gates · AND gates · gate depth · AND-depth. [GitHub](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits) · [doi:10.5281/zenodo.25108758](https://doi.org/10.5281/zenodo.25108758)

| Target | Our circuits | Compared with | Holder |
|---|---|---|---|
| [ML-DSA Power2Round, d = 13 (23 in → 10-bit r1 + 14-bit r0)](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) | 77 g · 21 AND · GD 35 · AD 14<br>64 g · 26 AND · GD 13 · AD 10 | — | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) · [DOI](https://doi.org/10.5281/zenodo.25108758) |
| [ML-DSA-65/87 HighBits, γ2 = 261888 (23 in → 4-bit r1)](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) | 136 g · 35 AND · GD 96 · AD 31<br>177 g · 81 AND · GD 22 · AD 10 | Closest prior work: masked Decompose / ShiftMod gadgets of Azouaoui et al. (TCHES 2023) and Coron, Gérard, Trannoy, Zeitoun (TCHES 2023(4), ePrint 2023/896); algorithms with cost in the masking order, no AND count or AND-depth given. Context only. *(as published)* | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) · [DOI](https://doi.org/10.5281/zenodo.25108758) |
| [ML-DSA-65/87 Decompose, γ2 = 261888 (23 in → 4-bit r1 + 19-bit r0)](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) | 274 g · 62 AND · GD 153 · AD 50<br>356 g · 162 AND · GD 35 · AD 16 | Closest prior work: masked Decompose / ShiftMod gadgets of Azouaoui et al. (TCHES 2023) and Coron, Gérard, Trannoy, Zeitoun (TCHES 2023(4), ePrint 2023/896); algorithms with cost in the masking order, no AND count or AND-depth given. Context only. *(as published)* | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) · [DOI](https://doi.org/10.5281/zenodo.25108758) |
| [ML-DSA-44 HighBits, γ2 = 95232 (23 in → 6-bit r1)](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) | 370 g · 89 AND · GD 108 · AD 34<br>445 g · 165 AND · GD 33 · AD 15 | Closest prior work: masked Decompose / ShiftMod gadgets of Azouaoui et al. (TCHES 2023) and Coron, Gérard, Trannoy, Zeitoun (TCHES 2023(4), ePrint 2023/896); algorithms with cost in the masking order, no AND count or AND-depth given. Context only. *(as published)* | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) · [DOI](https://doi.org/10.5281/zenodo.25108758) |
| [ML-DSA-44 Decompose, γ2 = 95232 (23 in → 6-bit r1 + 18-bit r0)](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) | 517 g · 118 AND · GD 157 · AD 51<br>650 g · 241 AND · GD 47 · AD 22 | Closest prior work: masked Decompose / ShiftMod gadgets of Azouaoui et al. (TCHES 2023) and Coron, Gérard, Trannoy, Zeitoun (TCHES 2023(4), ePrint 2023/896); algorithms with cost in the masking order, no AND count or AND-depth given. Context only. *(as published)* | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) · [DOI](https://doi.org/10.5281/zenodo.25108758) |
| [Modular addition (a + b) mod 8380417 (46 in)](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) | 262 g · 68 AND · GD 74 · AD 25<br>471 g · 207 AND · GD 16 · AD 7 | — | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) · [DOI](https://doi.org/10.5281/zenodo.25108758) |
| [Modular subtraction (a − b) mod 8380417 (46 in)](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) | 275 g · 66 AND · GD 71 · AD 24<br>513 g · 203 AND · GD 17 · AD 7 | — | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) · [DOI](https://doi.org/10.5281/zenodo.25108758) |
| [Modular multiplication (a · b) mod 8380417 (46 in)](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) | 3,892 g · 1,225 AND · GD 353 · AD 115<br>5,962 g · 1,787 AND · GD 56 · AD 25 | — | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) · [DOI](https://doi.org/10.5281/zenodo.25108758) |
| [NTT butterfly (a ± ζ·b) mod 8380417, FIPS 204 Alg. 41 (69 in)](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) | 4,462 g · 1,358 AND · GD 426 · AD 139<br>6,925 g · 2,220 AND · GD 72 · AD 32 | — | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/ml-dsa-arithmetic-boolean-circuits/tree/e0c6b2af1cc33337d17dba43b16bd4780d3f4a01) · [DOI](https://doi.org/10.5281/zenodo.25108758) |

## S-box circuits

8-bit S-boxes over {AND, XOR, XNOR} (SKINNY: NOR/OR/XOR/XNOR). Checked on all inputs against the tables in the standards.

| Target | Our circuits | Compared with | Holder |
|---|---|---|---|
| [AES S-box + inverse S-box with select bit, AND-depth ≤ 6](https://github.com/verifyhash/aes-sbox-sel-circuits/tree/f70114d9ee004abaee87e3264beae95561ab9138) | 148 g · 41 AND · d 28 · AD 6<br>149 g · 41 AND · d 27 · AD 6 | Joe-b-20/xor-circuit-research: 150 g @ d 23, AD 6 (146 g needs AD 7) *(counted by us)*<br>NIST aes-sbox-sel: 151 g @ d 24, AD 6 *(counted by us)* | **VerifyHash**: 150 → 148 gates: 1.3% fewer, 1.01× (vs [Joe-b-20](https://github.com/Joe-b-20/xor-circuit-research), at AND-depth 6) · [Proof: VerifyHash](https://github.com/verifyhash/aes-sbox-sel-circuits/tree/f70114d9ee004abaee87e3264beae95561ab9138) · [DOI](https://doi.org/10.5281/zenodo.25093723) |
| [SM4 S-box](https://github.com/verifyhash/sm4-sbox-circuits/tree/32c96927c901df8e917d8e7ae5f6bf198f0fe0cb) | 106 g · 32 AND · d 30 · AD 7<br>108 g · 33 AND · d 21 · AD 4<br>112 g · d 17 · AD 4 | Wei, Sun, Hu, Wei, Boyar, Peralta (ePrint 2019/738): 108 g *(as published)* | **VerifyHash**: 108 → 106 gates: 1.9% fewer, 1.02× (vs [Wei et al.](https://eprint.iacr.org/2019/738)) · [Proof: VerifyHash](https://github.com/verifyhash/sm4-sbox-circuits/tree/32c96927c901df8e917d8e7ae5f6bf198f0fe0cb) · [DOI](https://doi.org/10.5281/zenodo.25095484) |
| [ARIA S2 S-box](https://github.com/verifyhash/aria-s2-sbox-circuits/tree/4092688eb993375b8c4f3a565c0f379c5dce3345) | 107 g · 32 AND · AD 7<br>107 g · 33 AND · d 22 · AD 4<br>120 g · d 15 · AD 4 | — | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/aria-s2-sbox-circuits/tree/4092688eb993375b8c4f3a565c0f379c5dce3345) · [DOI](https://doi.org/10.5281/zenodo.25097538) |
| [CLEFIA S1 S-box](https://github.com/verifyhash/clefia-s1-sbox-circuits/tree/b2266bcea7be2a425d0b782a39ef06c370fb4796) | 106 g · 32 AND · d 23 · AD 7<br>108 g · d 19 · AD 4<br>125 g · d 14 · AD 4 | — | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/clefia-s1-sbox-circuits/tree/b2266bcea7be2a425d0b782a39ef06c370fb4796) · [DOI](https://doi.org/10.5281/zenodo.25097451) |
| [Camellia S1–S4 S-boxes](https://github.com/verifyhash/camellia-sbox-circuits/tree/4dc33cd02f1e32c149acd1470292b6038de8b64c) | 106 g · 32 AND · d 25 · AD 7<br>108 g · d 20 · AD 4<br>120 g · d 15 · AD 4 | — | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/camellia-sbox-circuits/tree/4dc33cd02f1e32c149acd1470292b6038de8b64c) · [DOI](https://doi.org/10.5281/zenodo.25095209) |
| [SKINNY-8 S-box at AND-depth 3](https://github.com/verifyhash/skinny8-sbox-and-depth3/tree/f367d16f1ee29c1355b60d1daa5e432e28e2a822) | 20 g · 10 nonlinear · d 6 · AD 3 | Caforio et al. (INDOCRYPT 2021): AND-depth 3 as formulas only; 23 g when translated gate by gate *(as published)* | **VerifyHash**, first published (no comparable circuit found) · [Proof: VerifyHash](https://github.com/verifyhash/skinny8-sbox-and-depth3/tree/f367d16f1ee29c1355b60d1daa5e432e28e2a822) · [DOI](https://doi.org/10.5281/zenodo.25086750) |

## Cipher linear layers (XOR circuits)

Two-input XOR straight-line programs, checked exactly on all unit vectors.

| Target | Our circuits | Compared with | Holder |
|---|---|---|---|
| [Anubis / CLEFIA M0 (32×32)](https://github.com/verifyhash/cipher-linear-xor-circuits/tree/f26a500bc7378fe628bbea549b24830385c55ef8) | 91 XOR · d 6 | NIST / Xiang et al. (ToSC 2020): 98 XOR @ d 9 *(counted by us)*<br>Lin et al. (CT-RSA 2021): 96 XOR *(as published)* | **VerifyHash**: 96 → 91 XOR gates: 5.2% fewer, 1.05× (vs [Lin et al.](https://doi.org/10.1007/978-3-030-75539-3_25)) · [Proof: VerifyHash](https://github.com/verifyhash/cipher-linear-xor-circuits/tree/f26a500bc7378fe628bbea549b24830385c55ef8) · [DOI](https://doi.org/10.5281/zenodo.25088654) |
| [CLEFIA M1 (32×32)](https://github.com/verifyhash/cipher-linear-xor-circuits/tree/f26a500bc7378fe628bbea549b24830385c55ef8) | 101 XOR · d 7 | NIST / Xiang et al. (ToSC 2020): 103 XOR @ d 10 *(counted by us)* | **VerifyHash**: 103 → 101 XOR gates: 1.9% fewer, 1.02× (vs [NIST / Xiang et al.](https://github.com/usnistgov/Circuits)) · [Proof: VerifyHash](https://github.com/verifyhash/cipher-linear-xor-circuits/tree/f26a500bc7378fe628bbea549b24830385c55ef8) · [DOI](https://doi.org/10.5281/zenodo.25088654) |
| [ARIA diffusion layer A (128×128)](https://github.com/verifyhash/cipher-linear-xor-circuits/tree/f26a500bc7378fe628bbea549b24830385c55ef8) | 384 XOR · d 4 | NIST Aria circuit: 387 XOR @ d 7 *(counted by us)* | **VerifyHash**: 387 → 384 XOR gates: 0.78% fewer, 1.01× (vs [NIST](https://github.com/usnistgov/Circuits)) · [Proof: VerifyHash](https://github.com/verifyhash/cipher-linear-xor-circuits/tree/f26a500bc7378fe628bbea549b24830385c55ef8) · [DOI](https://doi.org/10.5281/zenodo.25088654) |

## Binary-field multipliers (circuits)

AND/XOR circuits, AND-depth 1. Fields up to GF(2^12) checked on every input pair. [GitHub](https://github.com/verifyhash/gf2m-multipliers) · [doi:10.5281/zenodo.25080639](https://doi.org/10.5281/zenodo.25080639) · [release page](https://verifyhash.com/research/gf2m-multipliers/)

| Target | Our circuits | Compared with | Holder |
|---|---|---|---|
| [GF(2^8) AES (0x11B)](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) | 109 g @ d 7<br>108 g @ d 8<br>107 g @ d 9<br>112 g @ d 6 (equal) | Jain: 110 g @ d 7, 108 g @ d 12, 107 g @ d 13, 112 g @ d 6 *(counted by us)* | **VerifyHash**: 110 → 109 gates: 0.91% fewer, 1.01× (vs [Jain](https://github.com/Swapnil-jain/gf2m-circuits), at depth 7) · [Proof: VerifyHash](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) |
| [GF(2^9) (0x211)](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) | 140 g @ d 6 | ahrazzle (in Jain's repo): 144 g @ d 6; 136 g @ d 7 is smaller overall *(counted by us)* | **VerifyHash**: 144 → 140 gates: 2.8% fewer, 1.03× (vs [ahrazzle](https://github.com/Swapnil-jain/gf2m-circuits), at depth 6) · [Proof: VerifyHash](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) |
| [GF(2^10) (0x409)](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) | 165 g @ d 8<br>169 g @ d 7 | ahrazzle: 172 g @ d 8 *(counted by us)* | **VerifyHash**: 172 → 165 gates: 4.1% fewer, 1.04× (vs [ahrazzle](https://github.com/Swapnil-jain/gf2m-circuits), at depth 8) · [Proof: VerifyHash](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) |
| [GF(2^11) (0x805)](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) | 198 g @ d 8<br>197 g @ d 9 | ahrazzle: 199 g @ d 8 *(counted by us)* | **VerifyHash**: 199 → 198 gates: 0.50% fewer, 1.01× (vs [ahrazzle](https://github.com/Swapnil-jain/gf2m-circuits), at depth 8) · [Proof: VerifyHash](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) |
| [GF(2^12) McEliece (0x1009)](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) | 207 g @ d 7 | Jain: 210 g @ d 17 *(counted by us)* | **VerifyHash**: 210 → 207 gates: 1.4% fewer, 1.01× (vs [Jain](https://github.com/Swapnil-jain/gf2m-circuits), and depth 17 → 7) · [Proof: VerifyHash](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) |
| [GF(2^128) GHASH](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) | 11,755 g @ d 19<br>11,719 g @ d 20<br>11,666 g · 3,744 AND @ d 28 | ahrazzle ghash_base: 11,972 g @ d 20 *(as published)* | **VerifyHash**: 11,972 → 11,719 gates: 2.1% fewer, 1.02× (vs [ahrazzle](https://github.com/Swapnil-jain/gf2m-circuits), at depth 20) · [Proof: VerifyHash](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) |
| [NIST Bin-poly-mult-16](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) | 349 g @ d 7 | NIST Bin-poly-mult-16: 349 g @ d 8 *(counted by us)* | **VerifyHash**: 8 → 7 levels: 12.5% fewer, 1.14× (vs [NIST](https://github.com/usnistgov/Circuits), same 349 gates) · [Proof: VerifyHash](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) |
| [NIST Bin-poly-mult-18](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) | 441 g · 162 AND @ d 8<br>454 g @ d 7 | NIST Bin-poly-mult-18: 454 g · 195 AND @ d 8 *(counted by us)* | **VerifyHash**: 454 → 441 gates: 2.9% fewer, 1.03× (vs [NIST](https://github.com/usnistgov/Circuits), at depth 8) · [Proof: VerifyHash](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) |
| [Binary polynomial multiply 128×128](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) | 11,430 g @ d 17<br>11,271 g · 2,808 AND @ d 28 | Jain: 11,464 g @ d 16 *(as published)*<br>Bernstein (2009): 11,486 g *(as published)* | **VerifyHash**: 11,464 → 11,430 gates: 0.30% fewer, 1.003× (vs [Jain](https://github.com/Swapnil-jain/gf2m-circuits), at depth 17 (theirs 16)) · [Proof: VerifyHash](https://github.com/verifyhash/gf2m-multipliers/tree/1738f2edd09c2ac775fc4ff870dc6d0b53969d37) |

## Other releases (not counted as records)

Published work that is not a record: shown for completeness.

| Target | Our circuits | Compared with | Holder |
|---|---|---|---|
| [KoalaBear^5 FRI dot-product kernel (AVX2)](https://github.com/verifyhash/koalabear5-rank9-fri/tree/6fd4e2d06042da3eba0d8356d5b8e719e4e36fd9) | rank-9 bilinear schedule | — | listed, not a record |

## License

MIT (see LICENSE). The chains and circuits themselves are in their own repositories, each with its own license and verifier.
