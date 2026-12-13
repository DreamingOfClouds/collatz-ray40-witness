# conn/EXACT.md (agent CM2): exact overlap of E1 (line nine) with mali's 4,023 transported helpers

Script: conn/exact.py (ours, stdlib, exact integers and Fractions, `python3 -I`, 0.4 s). Output: conn/exact_out.txt.
Line nine B = 83382330748690 + 190210142896128 m = B0 + 2^33 3^8 + 2^30 3^11 m, which is mali's ray e = 2 restricted to
n = 2 + 9m (asserted). This is exactly his one open class (e = 2, n = 2 mod 9) in n-5527af8e25.

## Source of mali's list
There is no data file of the 4,023 in the repo (labels.txt exists only as a SHA-256). So I re-implemented the rule from the
text of work/neighbour-rays/labels.py and work/shield-rays/replay.py + common.py (read only, never run or imported).
Data downloaded to new directories: conn/mali_data/sr1/pool.b64 (the ray-40 pool of n-701f926494) and conn/mali_data/lean1/
(the 45 Row314*.lean catalogue files from his lean-inputs). His .py files sit in mali_data/nr1, sr1 as text.

Steps (each documented in exact.py):
1. Pool row (i, j, d, tag): on ray 40 the helper is a + s n with s = 2^i 3^j and a = d + floor(s B0 / B1). Asserted to lie on
   its catalogue ray: I = InteriorBooks receipt gate, R = DirectSupport gate, P = JointCheapData gate, F = 82+288·127 mod 288^2.
2. Transport: f is the same affine function of the buyer, f = a + (s/B1)(B - B0). On B'(n) = B0 + 2^30 3^8·2 + 2^30 3^9 n.
3. First-level premises in checker order: integral; > 0, 1 mod 9, slope 0 mod 9; f < 2^30 B, slope <= 2^30 slope(B);
   2098 mod 2304; avoids the four Raised classes; on its catalogue ray (RPF: not below the base); slope 0 mod 2^20·9.
4. Second level (footmatch, P and F): the caller (P: through the book's Paired ray; F: 82+288·226+288·512u) must lie on the
   named companion-foot gate (FootData).
5. Line nine: X = A' + 2S', Y = 9S'.

Checks, all passed: ray-40 control 5135 pass (3279 I, 1749 P, 84 F, 23 R). At e = 2 the table matches n-5527af8e25 exactly:
first-level fails I 696, R 9, P 386, F 3; footmatch fails F 18; replayed **2583 I + 14 R + 1363 P + 63 F = 4,023**. The
e = 1 table is identical, as the note says. All 5135 line-nine (X, Y) equal our trans_l9.tsv rows. The 4,023 are a subset of
our 4,277 "fit" rows. The other 254 fail premises our filter left out: 236 are off their tagged catalogue ray (premise 5: 109 I, 123 P, 3 F,
1 R) and 18 F fail the footmatch. E1 has 4,408 rows, and E1 ∩ all 5135 = 167 (re-derived).

## Results
Arms on line nine: T_0 = 123808502879 + 3^24 m and T_1 = 371425508633 + 3^25 m. Each helper f = X + Y m is written as
(Y/3^k_h)(T_h - δ_h), with δ_h = a_h - X·3^k_h/Y exact. Both sides use the same function of (X, Y).
Template key = (h, d_h, Y), with d_h = δ_h rounded to the nearest integer. A helper matches if **any** of its two arm keys
matches. The json gentpl `tpl` is not used. gentpl snaps X to the catalogue residue, so its d need not be the intrinsic offset:
only 3,229 of 4,408 E1 gentpl (h, d) equal d_h.
Centring = there is an h and a d in {0, 1, -1, -5, -17} with |δ_h - d| < 1. This reproduces RESULT.md: E1 3538/4408 = 80.3%,
all transported 52.6%, mali's 4,023 52.9%.

| key | E1 helpers with a partner in mali's 4,023 | centred / uncentred |
|---|---|---|
| **exact (X, Y)** (the helper itself on this line) | **166** (mali tags 156 I, 10 P) | 140 / 26 |
| (template, Y), nearest d_h | 2,101 (partners 2,092; arm 0 alone 2,101, arm 1 alone 1,440) | 1,831 / 270 |
| (template, Y), floor d_h (sensitivity) | 2,140 (symmetric difference with nearest: 465) | - |
| centred template (h, d ∈ {0,±1,-5,-17}, Y), both centred | 2,197 | 2,197 / 0 |
| same Y and abs(ΔX)·3^k/Y < 1 (no rounding boundary) | 2,479 | 2,144 / 335 |
| same Y only | 2,958 | - |

- Step 2 is vacuous: E = v2(Y) and J = v3(Y) are functions of Y, so (template, Y, E, J) is the same key as
  (template, Y) (2,101). The finer key is exact (X, Y): **166**.
- (template, Y) is very coarse. A window is Y/3^24 wide, with median 2.3·10^7 steps of 2304. The non-exact matched pairs
  differ in X by 2^10 to 2^28 times 2304, and the count moves by 465 helpers between floor and nearest rounding.
  These matches mean "same slope and same arm-relative offset". They do not mean the same helper. Only the exact
  key says that a transported helper *is* an essential one.
- **What the 167 was.** analyze1.py already matched exact (X, Y) functions, not catalogue ids, but it matched against all
  5,135 transported rows. So the correction is list membership only (4,023 vs 5,135). Catalogue ids do differ: 10 of the
  166 carry tag P on mali's side but are kind I in our catalogue, so matching on ids would have been wrong.
- **Earlier 167: an over-count by exactly 1.** Of the 167, 166 are in mali's 4,023. The one dropped helper is
  X = 736881447800277453106, Y = 1680959553716782891008. In our catalogue it is I:b41472_31204. mali tags it
  [I, b41472_18610, 0], and it is not on that tagged ray (831932722 + 339738624 t), on line nine or on the whole e = 2 ray.
  So it is not in his replayed list because it fails his tag premise 5. It is still a valid gen helper under our own
  record. None of the 167 fails the footmatch. Corrected statement:
  **166 of the 4,408 essential helpers are among mali's 4,023 transported helpers (156 I, 10 P; 140 centred, 26 uncentred).**
- Centring inside the exact intersection is 140/166 = 84%. E1 overall is 80%, and the transported pool is 53%.

Ops: no posts, no Lean, no collatz_status. The read-only CLI note fetch hung and was auto-backgrounded by the harness. I
killed it (exit 143) and used work/neighbour-rays/note.md from GitHub instead. mali's code was read as text only.
CPU: under 1 min.
