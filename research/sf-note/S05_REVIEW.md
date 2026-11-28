# S05 — elastic trial overstress, domain geometry, and asymptotics

Base: 79b3a4fde55ba49470732a06950aa6cbb9196626. No new full-field inversions, plasticity solves or historical data edits.

## Actual inspected archive (local)
- Dudyk_SF_violation.zip SHA-256 4ae2671f488e4369ae96fb43fbe44ee1a1bc177336dc7635d2f9a41a4cb82812
- violation_fields.npz SHA-256 b9db63a0124a47c499571d2d28ea63bb9b9af6738282c7350c51c6e12ba5655d
- violation.py SHA-256 62a84916d0cb06d67e85361f564e48c62d835178f719057acfa58e9e9e02bc8f
- stress_pilot.py SHA-256 377a81423d3b8a523dce82677607478bfcb4a05c90c2561d4a38a4fbf9fd207b
- violation_metrics.csv SHA-256 c0f6e09e294bb374fef6100eb281d58ad2513158184375eb9d17188c45f07850
- yield_contours.png SHA-256 82e29de4e655e7a42865163650948f5dcd9df9cd85a918d17f595991a3c30eef
- yield_extent.png SHA-256 920928492d08e09d5e84cba29fb5ca86700d99a30fc1bc670cd0901a7c1bfa32

## Executed local checks
Extracted the original archive and ran the original stats function against the stored fine Mises arrays: 16/16 rows reproduce fine_metrics and CSV exactly (maximum absolute difference zero).
Fine grid: 821 radial nodes, 241 angles per sector, rho=[1e-7,8]. At rho_min every sampled trial stress exceeds q=100; at rho_max all are below 0.236. No sampled radial threshold re-entry for any of the eight q levels. Areas integrate the interpolated radial intervals, doubled for reflection. The unobserved central disk fraction is included; no global proof beyond the grid.
Coarse/fine relative differences (denominator fine): max area 0.00066508341035; max radius 0.00037166726674.

## New postprocessing on existing fields
Independent single-crossing interpolation in log(rho), then integration of positive and negative parts of squared-radius differences:
q=1, material 1: new area 0.3092304795203251, removed area 0.3549088815674557; maximum radius grows 25.499584% from 0.7058619728 to 0.8858538413; peak angle chi1=46.125 deg; radius/axis radius=3.78250593.
q=1, material 2: new area 0, removed area 0.09442663149297525.
q=2,3,5,10,20,50,100: no new radial interval at any sampled angle in either material. No critical q located; do not infer nesting for untested thresholds.
The area of new overstress is a postprocessed *elastic trial* quantity, not a plastic zone or proof of crack nucleation.

## Asymptotic calculation
Imported archived stress_pilot.py; computed the residue at p_s=-ai as in S04, using the imaginary-part derivative of D1 at step 1e-6. Evaluated residue tensors at the 241 archived angular nodes; Mises homogeneity gives M_j. 
lambda=-0.6131972265738931, lambda1=-0.39383080898547973.
1/lambda=-1.6307966779094611, 2/lambda=-3.2615933558189223;
1/lambda1=-2.539161429691168, 2/lambda1=-5.078322859382336.
Material 1: max M=0.8757612585297323; C_R=0.7140162005749666, C_A=0.5919471647357448.
Material 2: max M=0.7993044643325192; C_R=0.5662010478263699, C_A=0.2017299039860509.
At q=20,50,100:
material 1 full/asymptotic radius [0.98744084,0.99502724,0.99766473], area [0.97211142,0.98888657,0.99477260];
material 2 radius [0.96771002,0.98706930,0.99368216], area [0.93470900,0.97358766,0.98705931].
These are sampled estimates, conditional on the leading residual pole. Not an independent FEM verification or universal validity proof.
Windows XeLaTeX compilation and page layout still require checking. The accompanying script is provided to repeat the checks from the original archive; local checks were executed directly on extracted data, not via the committed wrapper.
