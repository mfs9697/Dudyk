# S03 — spectral reconstruction audit (2026-11-28)

Source of the analytical solution: submission/ijf/IJF_manuscript.tex at 5f90fb3d274322f6dafbd4c8753f6b828a97d609.
Inspected actual archived code:
- Dudyk_SF_pilot.zip / stress_pilot.py: SHA-256 377a81423d3b8a523dce82677607478bfcb4a05c90c2561d4a38a4fbf9fd207b
- Dudyk_SF_pilot.zip / refine_pilot.py: SHA-256 6a90ff6b961b35df0b4725587dbab1cf8de9c04a2e382feedf63a39fb922c455
- sf_axis/axis.py: SHA-256 171445d9ea0a421621d48ee2dc2cef5f45a112c54cb01aa2f428cb4b6bee549c

## Mathematical checks
- Re-derived Airy-mode stress formulas, plane-strain Hooke/kinematic equations and opening-positive boundary gradient; verified interface compatibility sign.
- Distinguished correction-field WH strip from total-field inversion strip. Initial eigenfield is not added a second time.
- Axis difference identity follows by separating the two exponential pairs. Absolute convergence at the active-axis tip uses the stated nondegenerate high-frequency asymptotics; not an all-direction boundedness proof.
- Determinants use common elastic multiplier (source determinants divided by 2 E1/(1+nu1)).
- Original code uses normalized traction, E=[1,2] and nu=[.3,.3].

## Executed point checks
Original archived Python module extracted into a temporary directory and imported. Unit active gradient used for transfer check. Eight complex points:
- p = -.51 + i*t, t = 0,.2,1,5,10,30; -.55+2i; -.48+3i.
- max scaled scalar traction mismatch: 3.621066151675897e-15.
- max absolute hoop-strain identity residual over both sectors, three angles per sector: 7.564383973787289e-15.
- max absolute shear-free gradient identity residual: 1.807312143953211e-15.
- max absolute interface displacement amplitude jump: 8.368490162674559e-16.
- initial eigenmode active gradient: -2.3498569359634157e-16 - 9.071944287710153e-17 i.
- difference identity at p=-.51+i*t, t=.2,1,5,10,20,30: max absolute mismatch 5.3705425095741715e-15.

Accompanying script reproduces the point checks from original archive. They are algebraic and spectral checks, not independent FEM, not physical-space displacement checks, and not an exhaustive proof of absence of complex poles. No new field campaign or changes to archived results. Local Windows XeLaTeX build remains to be checked.
