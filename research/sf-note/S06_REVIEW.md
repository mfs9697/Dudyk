# S06 — discussion, scale separation and moment sensitivity

Base: 106527023ab7409eeae5879e0304fe8150eb0402. Sources reopened: S05_REVIEW.md, S04_REVIEW.md, evidence/metrics.json, evidence/violation_metrics.csv, Section 5, and frozen IJF manuscript lines 850–955 at 5f90fb3d274322f6dafbd4c8753f6b828a97d609.

## Scope
No new full-field inversion, independent FEM or nonlinear solve. No changes to previous sections, figures, numerical evidence or bibliography. Discussion is based on the baseline case and a trial von Mises criterion. No universal sufficiency claim for rY/d1 or threshold for allowable critical-load error.

## New analytical estimate and arithmetic
Let g=opening-positive gradient/(c1*sigma_c), c1=2(1-nu1^2)/E1.
m_k=Phi_minus(k)/sigma_c. The original IJF relations give delta=-2*c1*sigma_c*d1*m0, W=-2*c1*sigma_c^2*d1^2*m1, J=2W/d1 along the original equilibrium family.
Using the S04 stored normalized gradient residue b_s=-0.7947316203847719 and lambda1=-0.39383080898547973, the conditional leading contribution of g to moment k on [0,eps] is b_s*eps^(1+k+lambda1)/(1+k+lambda1).
The normalized fraction is F_k=that contribution/m_k. This is not an error bound. F1 is a fraction of the weighted gradient moment, not the direct fraction of cohesive work integrated only over [0,eps].

Recomputed G1(0) from the small-p determinant expansion: w=[3*pi/4,pi/4], c=[1.82,.91], x=w^2-sin(w)^2, y=2w+sin(2w), z=1-cos(2w).
G0=(2*c2*z2*x1+c1*y1*y2)/(pi*(c1*z1*y2+c2*z2*y1)).
G0=1.0494432269282719; m0=-0.988826693411276; m1=-0.2835851366272719.
F0 coefficient=1.32588681502889; F1 coefficient=1.7448003391619615.
Exponents=0.6061691910145203 and 1.6061691910145202.
Stored elastic energy scales as O(eps^(2+2*lambda1)), exponent 1.2123383820290405, at fixed contrast; no energy prefactor or critical-load error computed.

Numerical table computed directly from the pinned CSV radii, not newly inverted displacement fields.
q, eps_max, F0_max, F0_axis, F1_max (fractions, not percentages):
10, 0.002014549998914597, 0.03078805414727745, 0.01764011045655053, 0.00008162056135419802
20, 0.000350504798255302, 0.010666118136228036, 0.006109687458955818, 0.000004919711573882807
50, 0.00003448132385225953, 0.002615334926709159, 0.0014971388239288818, 1.1867261989453663e-7
100, 0.000005947984473467905, 0.0009013437193708139, 0.0005158500636552435, 7.0550411004019014e-9

The estimates are conditional on leading-pole dominance; not checked against direct displacement-gradient integration, not actual plastic-zone sizes or errors. No independent verification of the stored pole in S06. Proposed next comparison holds H fixed, permits d to change, and distinguishes cohesive work from bulk dissipation.
Local Windows compilation and page layout remain unverified.
