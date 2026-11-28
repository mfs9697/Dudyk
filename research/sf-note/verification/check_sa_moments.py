"""Check partial Mellin moments without recomputing spatial fields.

Usage: python verification/check_sa_moments.py PATH_TO_Dudyk_SF_pilot.zip
Requires numpy, scipy, matplotlib. Historical files are read-only.
"""
import hashlib
import importlib.util
from pathlib import Path
import sys
import tempfile
import zipfile

import numpy as np
from scipy.integrate import trapezoid
from scipy.special import loggamma


def main(archive):
    expected = "5d4729e7aa825d80d88eafc1e26da71c9d1a6ec0d598dbf1a2570b2b06dbb6b7"
    assert hashlib.sha256(Path(archive).read_bytes()).hexdigest() == expected
    with zipfile.ZipFile(archive) as z, tempfile.TemporaryDirectory() as tmp:
        code = z.read("stress_pilot.py")
        assert hashlib.sha256(code).hexdigest() == (
            "377a81423d3b8a523dce82677607478bfcb4a05c90c2561d4a38a4fbf9fd207b"
        )
        path = Path(tmp) / "stress_pilot.py"
        path.write_bytes(code)
        spec = importlib.util.spec_from_file_location("stress_pilot", path)
        s = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(s)
        csv = Path(__file__).resolve().parents[1] / "evidence" / "violation_metrics.csv"
        assert hashlib.sha256(csv.read_bytes()).hexdigest() == (
            "c0f6e09e294bb374fef6100eb281d58ad2513158184375eb9d17188c45f07850"
        )
        rows = np.loadtxt(csv, delimiter=",", skiprows=1)
        q = (10, 20, 50, 100)
        emax = [rows[rows[:, 0] == x, 3].max() for x in q]
        eaxis = [rows[(rows[:, 0] == x) & (rows[:, 1] == 1), 4].item() for x in q]
        eps = np.array([1., *emax, *eaxis])
        m = np.array([-.988826693411276, -.2835851366272719])
        b = -.7947316203847719
        asym = np.array([b*eps**(1+k+s.lami)/((1+k+s.lami)*m[k])
                         for k in (0,1)])
        for c,T,dt in ((-.48,960,.025),(-.51,1920,.025)):
            t = np.arange(round(T/dt)+1)*dt
            p = c+1j*t
            G = np.ones(len(p),complex)
            mask = t<45
            d,n = s.det(p[mask])
            G[mask] = n/d/np.tan(np.pi*p[mask])
            phi = s.lam*s.A*np.exp(loggamma(1+p)-loggamma(.5+p))*s.plus(p)/G/((p+1)*(p+s.a))
            vals = np.array([trapezoid((phi[:,None]*eps[None,:]**(k-p[:,None])/
                                 (k-p[:,None])).real,t,axis=0)/np.pi for k in (0,1)])
            frac = vals/m[:,None]
            rel = frac[:,1:]/asym[:,1:]-1
            print("contour",c,T,dt)
            print("full moments",vals[:,0],"relative error",frac[:,0]-1)
            print("partial fractions",frac[:,1:])
            print("relative to residue estimate",rel)
            assert np.max(abs(frac[:,0]-1)) < 1.3e-5
            assert np.max(abs(rel)) < 3.3e-4


if __name__ == "__main__":
    main(sys.argv[1])
