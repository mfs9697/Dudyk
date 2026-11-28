"""Reproduce S05 postprocessing on original archived Mises fields.

Usage: python verification/check_s05_domains.py /path/to/Dudyk_SF_violation.zip
Dependencies: numpy, scipy, matplotlib. No new full-field inversion.
"""
import hashlib
import importlib.util
import sys
import tempfile
import zipfile
from io import BytesIO
from pathlib import Path

import numpy as np
from scipy.integrate import trapezoid


def read_pinned(z, name, digest):
    data = z.read(name)
    assert hashlib.sha256(data).hexdigest() == digest, name
    return data


def radius(r, v, q):
    hi = v > q
    assert hi[:, 0].all() and not hi[:, -1].any()
    assert not ((~hi[:, :-1]) & hi[:, 1:]).any()
    k = hi.sum(axis=1)-1
    a = np.arange(len(v))
    lr = np.log(r)
    return np.exp(lr[k]+(lr[k+1]-lr[k]) *
                  (q-v[a,k])/(v[a,k+1]-v[a,k]))


def main(archive):
    with zipfile.ZipFile(archive) as z, tempfile.TemporaryDirectory() as tmp:
        fields = read_pinned(z, "violation_fields.npz",
            "b9db63a0124a47c499571d2d28ea63bb9b9af6738282c7350c51c6e12ba5655d")
        csv = read_pinned(z, "violation_metrics.csv",
            "c0f6e09e294bb374fef6100eb281d58ad2513158184375eb9d17188c45f07850")
        code = read_pinned(z, "stress_pilot.py",
            "377a81423d3b8a523dce82677607478bfcb4a05c90c2561d4a38a4fbf9fd207b")
        f = np.load(BytesIO(fields))
        fine, coarse, r = f["fine_metrics"], f["coarse_metrics"], f["r"]
        assert np.array_equal(fine, np.loadtxt(BytesIO(csv), delimiter=",", skiprows=1))
        assert len(r) == 821
        for row in fine:
            q,j = row[:2]
            j = int(j)
            th = f[f"theta{j}"]
            assert len(th) == 241
            a = radius(r,f[f"mises{j}"],q)
            b = radius(r,f[f"before{j}"],q)
            aa, ab = trapezoid(a*a,th), trapezoid(b*b,th)
            assert np.allclose([aa,a.max(),a[0],a[-1],ab,b.max(),b[0],b[-1]],
                row[[2,3,4,5,7,8,9,10]], rtol=1e-12, atol=1e-16)
            delta = a*a-b*b
            new = trapezoid(np.maximum(delta,0),th)
            removed = trapezoid(np.maximum(-delta,0),th)
            assert np.isclose(aa-ab,new-removed,rtol=1e-12,atol=1e-16)
            if q==1 and j==1:
                assert np.isclose(new,.3092304795203251)
                assert np.isclose(removed,.3549088815674557)
            elif q==1:
                assert new==0 and np.isclose(removed,.09442663149297525)
            else:
                assert new==0
            print(f"q={q:g} material={j} new={new:.12g} removed={removed:.12g}")
        for k in (2,3):
            print("max coarse/fine relative diff",k,
                  np.max(abs(fine[:,k]-coarse[:,k])/fine[:,k]))

        path = Path(tmp)/"stress_pilot.py"
        path.write_bytes(code)
        spec = importlib.util.spec_from_file_location("stress_pilot",path)
        s = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(s)
        p = -s.ai
        D,_ = s.det(p)
        h = 1e-6
        gp = s.det(p+1j*h)[1].imag/h/D/np.tan(np.pi*p)
        phi = s.lam*s.A*s.kp(p)*s.plus([p])[0]/((p+1)*(p+s.a)*gp)
        v = s.solve_angular([p],[1])[0]*phi
        expected = [(0.7140162005749666,0.5919471647357448),
                    (0.5662010478263699,0.2017299039860509)]
        for j in range(2):
            th = f[f"theta{j+1}"]
            R,S,T = np.array([s.rows([p],j,x)[0,:3] @ v[4*j:4*j+4]
                              for x in th]).real.T
            Z = s.nu[j]*(R+S)
            M = np.sqrt(.5*((R-S)**2+(S-Z)**2+(Z-R)**2)+3*T*T)
            C = M**(-1/s.lami)
            CR,CA = C.max(),trapezoid(C*C,th)
            assert np.allclose([CR,CA],expected[j],rtol=1e-8,atol=0)
            rows = fine[(fine[:,1]==j+1)&(fine[:,0]>=20)]
            q = rows[:,0]
            print("material",j+1,"CR",CR,"CA",CA)
            print("full/asymptotic radius",rows[:,3]/(CR*q**(1/s.lami)))
            print("full/asymptotic area",rows[:,2]/(CA*q**(2/s.lami)))


if __name__ == "__main__":
    main(sys.argv[1])
