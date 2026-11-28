"""Recheck archived S04 field/axis evidence and residual pole.
Usage: python check_s04_pole.py Dudyk_SF_pilot.zip axis_profile.csv
Requires numpy, scipy and matplotlib.
"""
import hashlib
import importlib.util
from pathlib import Path
import sys
import tempfile
import zipfile
import numpy as np


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main(archive, axis):
    assert sha(Path(axis).read_bytes()) == (
        "eae9075885e588165b0f86e46fe6081495198d6dd405f7470cd5b73456a817db"
    )
    with zipfile.ZipFile(archive) as z, tempfile.TemporaryDirectory() as tmp:
        code, fields = z.read("stress_pilot.py"), z.read("fields.npz")
        assert sha(code) == "377a81423d3b8a523dce82677607478bfcb4a05c90c2561d4a38a4fbf9fd207b"
        assert sha(fields) == "e426e7c63a94e860c3d2c2fa0579ac2f909874e31b874f6f36843e50fe4507fe"
        path = Path(tmp) / "stress_pilot.py"
        path.write_bytes(code)
        spec = importlib.util.spec_from_file_location("stress_pilot", path)
        s = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(s)
        from io import BytesIO
        f = np.load(BytesIO(fields))
        p = -s.ai
        D, _ = s.det(p)
        for h in (1e-4, 1e-5, 1e-6):
            gp = s.det(p+1j*h)[1].imag / h / D / np.tan(np.pi*p)
            phi = s.lam*s.A*s.kp(p)*s.plus([p])[0] / ((p+1)*(p+s.a)*gp)
            v = s.solve_angular([p], [1])[0]*phi
            radial = (s.rows([p], 0, 0)[0,0] @ v[:4]).real
            print("h, radial residue:", h, radial)
            assert abs(radial+0.685626107) < 3e-8
        for j in range(2):
            k = j+1
            theta = f[f"theta{k}"]
            res = np.array([s.rows([p],j,x)[0,:3] @ v[4*j:4*j+4]
                            for x in theta]).real
            R,S,T = res.T
            eig = np.maximum((R+S)/2+np.hypot((R-S)/2,T),s.nu[j]*(R+S))
            print("material, residue eigenvalue range:",k,eig.min(),eig.max())
            assert eig.max() < 1e-12
            after,before = s.principal(f[f"after{k}"],j),s.principal(f[f"before{k}"],j)
            new = (before<=1)&(after>1)
            print("material, new crossing count:",k,new.sum())
            if j==0:
                assert new.sum()==38 and np.all(np.where(new)[0]==0)
            else:
                assert not new.any()
        x=np.genfromtxt(axis,delimiter=",",names=True)
        r,R=x["r_over_d"],x["sigma_rr_over_sigma_c"]
        assert np.all(np.diff(R[r<=1])>0)
        tip=R[r==1].item()
        print("tip, scaled corner stress, Mises coefficient:",tip,
              R[0]/r[0]**s.lami, -radial*np.sqrt(1-s.nu[0]+s.nu[0]**2))
        assert abs(tip-.42277668208860164)<1e-12


if __name__=="__main__":
    main(*sys.argv[1:])
