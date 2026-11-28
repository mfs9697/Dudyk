# SA — numerical implementation and verification appendix

Base: 1baaf52979336ffe80b9c78afa139ad12700e4c0. No changes to sections 1–7, figures or historical numerical data.
Opened original archives in current container; both full archive SHA-256 match S04/S05. All ten SHA256SUMS.txt entries checked on local S01 assets (10/10). Repository tree contains all ten corresponding assets; local byte check is not a new remote-byte checksum check. Reopened original stress_pilot.py, violation.py and axis.py to verify algorithm descriptions.

## New executed numerical check
From g=MellinInverse(Phi/sigma_c), integrate rho^k on [0,eps] before integrating t:
I_k(eps)=Re integral_0^infty [(Phi/sigma_c)*eps^(k-p)/(k-p)] dt/pi.
Absolute convergence follows from gamma<0, k>=0 and Phi=O(t^-3/2).
Use pinned archive module's factorization, lambda, A; independent evaluation of partial moment integral, not an independent boundary-value solution.
Exact denominators m0=-.988826693411276, m1=-.2835851366272719.
Executed in container with extracted original module using numpy/scipy trapezoid, c,T,dt=(-.48,960,.025),(-.51,1920,.025), and eps=1 plus eight radii from S06.
First contour relative full-moment deviations [-3.54320276e-6,-1.23469852e-5].
Second contour [-1.25261817e-6,-4.36645236e-6].
Second contour F0 at eps_max for q=10,20,50,100:
[.0307822514,.0106659306,.00261533559,.000901343971].
F1: [8.15938725e-5,4.91955337e-6,1.18672632e-7,7.05504399e-9].
Maximum relative difference to leading-pole estimate across eight radii and both moments: 0.000326987012 (0.0326987012%).
This new check evaluates integrated spectra directly; it is not spatial displacement reconstruction and does not quantify actual nonlinear correction. No new field inversion or FEM. Committed check_sa_moments.py is an equivalent wrapper using the pinned CSV, not itself executed from the remote checkout in this session.
Appendix included in default build; final full-note audit and Windows layout check pending.
