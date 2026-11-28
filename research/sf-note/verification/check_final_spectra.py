"""Reproduce FINAL AUDIT spectral checks; no full-field inversion.
Usage: python check_final_spectra.py /path/to/Dudyk_SF_pilot.zip
"""
import hashlib
import importlib.util
import sys
import tempfile
import zipfile
from pathlib import Path
import numpy as np
from scipy.integrate import quad, trapezoid
from scipy.special import loggamma


def main(archive):
    assert hashlib.sha256(Path(archive).read_bytes()).hexdigest() == '5d4729e7aa825d80d88eafc1e26da71c9d1a6ec0d598dbf1a2570b2b06dbb6b7'
    with zipfile.ZipFile(archive) as z, tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/'stress_pilot.py'
        path.write_bytes(z.read('stress_pilot.py'))
        spec = importlib.util.spec_from_file_location('stress_pilot', path)
        s = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(s)
        w, c = s.w, s.comp
        errors = []
        for p in [-.51+0j,-.51+.2j,-.51+1j,-.55+2j,-.48+3j]:
            def rows(x):
                a,b=1-p,1+p
                v=np.array([np.cos(a*x),np.sin(a*x),np.cos(b*x),np.sin(b*x)])
                d=np.array([-a*np.sin(a*x),a*np.cos(a*x),-b*np.sin(b*x),b*np.cos(b*x)])
                dd=-np.array([a*a,a*a,b*b,b*b])*v
                ddd=-np.array([a*a,a*a,b*b,b*b])*d
                return np.array([(1-p)*v+dd,p*(p-1)*v,p*d,ddd/(2*(p+1))])
            L=[rows(0),rows(0)]; R=[rows(w[0]),rows(w[1])]
            M=np.zeros((8,8),complex); rhs=np.zeros(8); rhs[6]=1
            M[0,:4]=L[0][2]; M[1,4:]=L[1][2]
            M[2,:4]=R[0][2]; M[3,4:]=R[1][2]
            M[4,:4]=R[0][1]; M[4,4:]=-R[1][1]
            M[5,:4]=c[0]*R[0][3]; M[5,4:]=c[1]*R[1][3]
            M[6,:4]=L[0][3]; M[7,4:]=L[1][3]
            v=np.linalg.solve(M,rhs); old=s.solve_angular([p],[1])[0]
            for j in range(2):
                for x in np.linspace(0,w[j],7):
                    a=rows(x)[:3]@v[4*j:4*j+4]
                    b=s.rows([p],j,x)[0,:3]@old[4*j:4*j+4]
                    errors.append(np.max(abs(a-b))/max(1,np.max(abs(b))))
        print('trigonometric basis max error',max(errors)); assert max(errors)<1e-10
        for x in (1,s.a,s.ai):
            g=np.exp(x/np.pi*quad(lambda t:float(s.logkernel(t))/(t*t+x*x),0,45,epsabs=1e-12,epsrel=1e-11)[0])
            err=abs(g-s.plus([-x])[0]); print('adaptive factor error',x,err); assert err<1e-10
        p=-s.ai; X=np.sin(p*w)**2-p*p*np.sin(w)**2; Y=np.sin(2*p*w)+p*np.sin(2*w); Z=np.cos(2*p*w)-np.cos(2*w)
        Xp=w*np.sin(2*p*w)-2*p*np.sin(w)**2; Yp=2*w*np.cos(2*p*w)+np.sin(2*w); Zp=-2*w*np.sin(2*p*w)
        Np=2*c[1]*(Zp[1]*X[0]+Z[1]*Xp[0])+c[0]*(Yp[0]*Y[1]+Y[0]*Yp[1]); D,N=s.det(p)
        res=s.lam*s.A*s.kp(p)*s.plus([p])[0]/((p+1)*(p+s.a)*Np/(D*np.tan(np.pi*p)))
        radial=(s.rows([p],0,0)[0,0]@s.solve_angular([p],[1])[0,:4]*res).real
        print('analytic derivative residue',res,radial); assert abs(radial+.6856261069747854)<1e-10
        for p in [-.51+0j,-.5+0j,-.48+0j,-.51+1j,-.48+10j]:
            D,N=s.det(p); Kplus=np.exp(loggamma(1-p)-loggamma(.5-p))
            alt=s.lam*s.A*p*s.plus([p])[0]*D/(Kplus*N*(p+1)*(p+s.a))
            if p == -.5:
                assert abs(alt+7.0413517225882565)<1e-10
                print('removable point',alt)
            else:
                std=s.lam*s.A*np.exp(loggamma(1+p)-loggamma(.5+p))*s.plus([p])[0]*D*np.tan(np.pi*p)/(N*(p+1)*(p+s.a))
                assert abs(std-alt)/abs(alt)<1e-12
        for T in (5,20,45):
            l,r=-s.ai+1e-5,-s.a-1e-5
            p=np.r_[np.linspace(l,r,1000)-1j*T,r+1j*np.linspace(-T,T,16001)[1:],np.linspace(r,l,1000)[1:]+1j*T,l+1j*np.linspace(T,-T,16001)[1:]]
            for name,v in zip(('D','D1'),s.det(p)):
                v=v*np.exp(-2*np.pi*abs(p.imag)); phase=np.angle(v[1:]/v[:-1]); winding=phase.sum()/(2*np.pi)
                print('sampled winding',T,name,winding,'phase step',abs(phase).max()); assert abs(winding)<1e-10 and abs(phase).max()<2
        rho=np.array([.001,.01,.1,.25,.5,.9,.99,1,1.01,1.1,2,4,8]); m0=-.988826693411276
        for c,T,dt in ((-.48,960,.025),(-.51,1920,.025)):
            t=np.arange(round(T/dt)+1)*dt; p=c+1j*t; G=np.ones(len(p),complex); mask=t<45
            D,N=s.det(p[mask]); G[mask]=N/D/np.tan(np.pi*p[mask])
            phi=s.lam*s.A*np.exp(loggamma(1+p)-loggamma(.5+p))*s.plus(p)/G/((p+1)*(p+s.a))
            opening=trapezoid((-phi[:,None]/p[:,None]*rho[None,:]**(-p[:,None])).real,t,axis=0)/np.pi-m0
            err=abs(opening[rho>=1]).max(); print('axis opening',c,opening,'closure error',err)
            assert np.all(opening[rho<1]>0) and err<4e-6


if __name__=='__main__':
    main(sys.argv[1])
