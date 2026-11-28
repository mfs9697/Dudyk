# FINAL AUDIT — DUDYK–SF (2026-11-28)

Base ec6374cbb0bf334e805d5d75f3e6a3296a915e7d. Scope: source-level scientific/editorial audit for discussion with Dudyk; not a journal-submission qualification. Frozen original IJF manuscript at 5f90fb3d274322f6dafbd4c8753f6b828a97d609 re-opened (boundary conditions, WH equation, length, moments, asymptotic coefficients). No changes to original IJF, prior numerical artifacts, or six PNGs.

## Executed checks
- Local original archives SHA-256 match S04/S05; axis.py hash matches SA. 10/10 local S01 SHA-256 entries pass; all ten local git blob SHA-1 IDs match the remote tree at base. Thus the actual repository evidence is pinned to the checked bytes.
- Reopened fields.npz and independently recomputed interior masks, maxima, maximum increases, new threshold crossings and comparison errors for both materials. All 38 nominal new crossings in material 1 are on the active bisector; none interior; material 2 no crossings. Reopened violation_fields.npz: all 16 CSV rows match stored fine_metrics exactly; independent single-crossing integration reproduces the eight area/radius/axis/interface columns per row with rtol 1e-12 and atol 1e-16. No new physical field solve.
- Independent unscaled trigonometric basis at five p points, seven angles per sector: max scaled difference 7.819132366994904e-13. Adaptive quadrature on [0,45] at three negative real p agrees with archived composite Gauss within 1e-10.
- Analytic derivative of D1 at p_s: root residual 2.220446049250313e-16, radial residue -0.6856261069747854, normalized gradient residue -0.7947316203872854. Absolute radial difference vs h=1e-6 result 2.17e-12.
- Reflection identity Kminus*tan(pi*p)=p/Kplus. Stable Phi formulation matches standard form at four nondegenerate points (max relative difference 5.569314465904972e-15); at p=-.5, Phi/sigma_c=-7.0413517225882565. No alteration of original inversions.
- Finite numerical winding diagnostic: rectangles [p_s+1e-5,-1-lambda-1e-5] x [-T,T] for T=5,20,45; 1000 horizontal and 16001 vertical nodes; scaled by exp(-2*pi*abs(Im p)); both D and D1 winding ~0 (abs < 7e-16), largest sampled phase increment 1.580 rad. This is not a certified root count, excludes strips and large |Im p|.
- Partial moments re-executed on two contours. Fine relative full-moment deviations [-1.2526181711880469e-6,-4.366452356796557e-6]; max relative difference of eight radii and both moments to asymptotic estimate 0.00032698701244582296. Confirms SA. 
- Active-axis opening U_n computed by inverse integration of -Phi/p plus the exact constant -m0. Fine contour: seven positive interior samples; max absolute U_n at rho=1,1.01,1.1,2,4,8 is 1.2386222842941663e-6. Rigid translations can restore the constant while preserving interface normal continuity (a_x=a_y*cot(alpha), material 2 fixed). No full displacement field reconstructed.

## Editorial / literature
- All eight sections and main/prelude/figure source reviewed; labels, references, citations, included files and braces checked. Bibliography's three published records verified against publisher/university metadata, no false author substitution:
  https://doi.org/10.1016/S0022-5096(99)00052-6 (Mohammed, Liechti, 48(4), 735–764);
  https://doi.org/10.1016/S0022-5096(02)00076-5 (Akisanya, Meng, 51(1), 27–46);
  https://doi.org/10.1016/j.jmps.2022.105159 (Thouless, Goutianos, 171, 105159).
  Original IJF is explicitly a revised manuscript, not asserted published.
- S01 now distinguishes the actual focus of Akisanya/Meng and Thouless/Goutianos; S02 clarifies r/l applicability and defines k_i; S03 adds stable expression; S06 refers to actual appendix check; appendix adds numerical audit and opening constant. No universal claim or invented novelty. 
- No complete literature gap review; existing publications include corner yielding and cohesive lengths, so novelty must be established for the specific closed-contact V-crack configuration and its residual field, not the generic idea of small-scale yielding.
- Exact full PDF not built in this session: container direct checkout fails DNS, GitHub connector only gives individual text, local Windows build is the established final layout gate. No claim of successful full XeLaTeX compilation. 
- Open: independent FEM, other geometry/contrast, rigorous pole exclusion and sign proof, actual nonlinear correction to critical loading. Archive payloads still separate from Git. No submission or sending performed.

## Reproduction script
`verification/check_final_spectra.py` was executed locally against the pinned original pilot archive: all assertions passed. Local script SHA-256 71d446e65a666fdb56923968e7ca894bc833a0431bf8bf1fa8a79cade3ebd275. This script covers the trigonometric basis, adaptive factor quadrature, derivative, removable point, sampled winding, and active-axis opening checks.
