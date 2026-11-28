"""Reproduce S03 spectral checks using original stress_pilot.py.
Usage: python check_s03_spectra.py /path/to/Dudyk_SF_pilot.zip
"""
import hashlib
import importlib.util
from pathlib import Path
import sys
import tempfile
import zipfile
import numpy as np


def main(archive):
    with zipfile.ZipFile(archive) as z:
        code = z.read("stress_pilot.py")
    assert hashlib.sha256(code).hexdigest() == (
        "377a81423d3b8a523dce82677607478bfcb4a05c90c2561d4a38a4fbf9fd207b"
    ), "Unexpected pilot code"
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp) / "stress_pilot.py"
        path.write_bytes(code)
        spec = importlib.util.spec_from_file_location("stress_pilot", path)
        s = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(s)
        p = np.array([-.51+0j, -.51+.2j, -.51+1j, -.51+5j,
                      -.51+10j, -.51+30j, -.55+2j, -.48+3j])
        co = s.solve_angular(p, np.ones(len(p)))
        D, N = s.det(p)
        a = np.einsum("ni,ni->n", s.rows(p, 0, 0)[:, 1], co[:, :4])
        traction = np.max(abs(a+N/D)/np.maximum(1, abs(N/D)))
        hoop, grad, traces = [], [], []
        for j in range(2):
            for x in (0, s.w[j], .37*s.w[j]):
                pp, k, v = s.basis(p, j, x)
                b = co[:, j*4:j*4+4]
                E, nu = s.E[j], s.nu[j]
                R = (1-pp+k*k)*v
                S = pp*(pp-1)*v
                T = pp*k*v
                U = -(1+nu)/E*((1-nu)*R-nu*S)/pp
                V = (U*k-2*(1+nu)/E*T)/(pp+1)
                er = np.sum((U+V*k-(1+nu)/E*((1-nu)*S-nu*R))*b, axis=1)
                hoop.append(np.max(abs(er)))
                if x in (0, s.w[j]):
                    H = s.rows(p, j, x)[:, 3]
                    grad.append(np.max(abs(np.sum((-pp*V-s.comp[j]*H)*b, axis=1))))
                if x == s.w[j]:
                    traces.append(np.sum(V*b, axis=1))
        jump = np.max(abs(traces[0]+traces[1]))
        p = np.array([-.51+1j*t for t in (.2, 1, 5, 10, 20, 30)])
        co = s.solve_angular(p, np.ones(len(p)))[:, :4]
        pp, k, v = s.basis(p, 0, 0)
        R, S = np.einsum("nki,ni->kn", s.rows(p, 0, 0)[:, :2], co)
        fgp = np.sum(np.where(k.real > 0, k*v*co, 0), axis=1)
        difference = np.max(abs(R-S+4j*p*fgp))
        initial = abs(s.rows([-s.a], 0, 0)[0, 3] @ s.base[:4])
        results = dict(traction=traction, hoop=max(hoop),
                       gradient=max(grad), interface_displacement=jump,
                       axis_difference=difference, initial_gradient=initial)
        for name, value in results.items():
            print(f"{name}: {value:.16e}")
            assert value < 1e-11, name


if __name__ == "__main__":
    main(sys.argv[1])
