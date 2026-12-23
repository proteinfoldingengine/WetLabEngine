"""High-precision witness checks for four sign patterns. The proof covers all patterns."""
import mpmath as m
m.mp.dps=55
D=m.mpf
h=D('.01')
for beta in map(D,['3.2','3.4']):
    for mode in range(4):
        total=D(0)
        errors=[]; offsets=[]
        for i in range(1,301):
            r=D('.01')*(1+D(i-1)/299)
            mass=6+D('.02')*i
            def rho(x): return m.sqrt(x*x+D('.0064'))
            def B(x): return mass*x/rho(x)**3
            b=B(r); c=D('.02')*rho(r)/mass
            def A(w,prior): return b*(D('.12')*w+(1-D('.12')*w)*c*(i+beta*(prior+w)))
            target=A(D('.4'),D('.4')*(i-1))
            sign=[1,-1,(-1)**i,-(-1)**i][mode]
            def calc(delta):
                u=abs(B(r-delta)-b)
                w=D('.25')*u/(D('.28')*u+D('1e-8'))
                acc=A(w,total)
                return acc-target-2*delta/h**2,w,acc
            lo,hi=D(0),D('1e-10')
            for _ in range(126):
                d=sign*(lo+hi)/2
                if calc(d)[0]>0: hi=abs(d)
                else: lo=abs(d)
            _,w,acc=calc(d)
            total+=w
            v=d/h-h*acc/2
            x2=r+h*(v-h*acc/2)
            assert x2>0 and sign*(r-h*h*target-x2)>0
            errors.append(abs(v+h*target/2))
            offsets.append(abs(d))
        assert max(errors)<D('1e-34')
        print(beta,mode,'max velocity error, min offset',m.nstr(max(errors),5),m.nstr(min(offsets),6))
