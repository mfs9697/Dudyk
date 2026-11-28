# S04 — stress redistribution and residual pole review

Base: 352fa5fe3b4d4f4b8161cd64ef7cb3bf1b08bdcc. Section 4 uses the existing numerical evidence and original PNGs, not a new field campaign.

## Inspected sources
- Dudyk_SF_pilot.zip SHA-256 5d4729e7aa825d80d88eafc1e26da71c9d1a6ec0d598dbf1a2570b2b06dbb6b7.
- fields.npz SHA-256 e426e7c63a94e860c3d2c2fa0579ac2f909874e31b874f6f36843e50fe4507fe.
- stress_pilot.py SHA-256 377a81423d3b8a523dce82677607478bfcb4a05c90c2561d4a38a4fbf9fd207b.
- axis_profile.csv SHA-256 eae9075885e588165b0f86e46fe6081495198d6dd405f7470cd5b73456a817db.
- Local S01 assets passed all ten SHA256SUMS.txt checks. Original plot-generation code inspected for masks, colour scales, normalization and numerical methods. No changes to historical evidence.

## Rechecked results
- 346 radial nodes, 181 angular nodes in each sector. Interior metrics use 0.01 <= rho <= 3 and exclude sector boundaries.
- Reopened fields.npz: all 38 new threshold crossings of material 1 in the refined field occur on the active bisector; no such crossing in material 2. This is not a global inequality proof.
- Interior maximum increase = 0.4589183573 at rho=.98, chi1=.75 deg; relative increase 85.2288646%. Rechecked against stored metrics.
- Exact traction crossing rho*=0.35707897645470177, correcting earlier approximate chat value.
- Reopened axis_profile.csv: strictly increasing radial stress on sampled zone; sign changes between .310 and .313. Tip limit 0.42277668208860164, contour difference 1.4876328280344353e-8. At rho=1e-6 radial stress -157.15103763334255. Normal traction inside zone is imposed exactly in special inversion, not an independent test.
- Correction to interpretation: sigma_c is a normalization and cohesive traction, not necessarily bulk tensile strength.

## Additional executed pole calculation
Imported the original stress_pilot.py extracted from archive. At p_s=-ai, evaluate D, D1, Gplus and unit-gradient angular solution. Since D1(p_s)=0, G1'(p_s)=D1'(p_s)/[D(p_s) tan(pi*p_s)]. Use complex-step imaginary-part derivative of D1 at real p_s; h=1e-4,1e-5,1e-6. Computed radial residues respectively:
- -0.6856260852891742
- -0.6856261067579296
- -0.6856261069726169
For h=1e-6, residue of normalized displacement-gradient transform -0.7947316203847719.
The maximum-principal eigenvalues of residue tensors at the 181 angles of each material lie in [-0.5049623876414869, 2.220446049250313e-16] and [-0.7964813233004345, -0.7586824047396649], respectively. This is a sampled sign check on the singular term, not a proof for all angles. Coefficient of axis Mises asymptote = 0.6093978136359834.
At rho=1e-6, scaled radial stress -0.6812906033401039. No claim of exhaustive complex-pole audit or independent FEM validation.

Reproduction: python verification/check_s04_pole.py /path/to/Dudyk_SF_pilot.zip /path/to/axis_profile.csv

Local XeLaTeX build still requires checking. Section 5 will distinguish elastic trial overstress from actual nonlinear zones.
