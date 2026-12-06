import numpy as np
np.set_printoptions(precision=6, suppress=False, linewidth=140)

k=1e-3; Vth0=0.5; gamma=0.4; phi2=0.7; lam=0.1
RS=1e3; RD=5e3; Vb=1.0; VDD=1.8; RG=1e4
gG,gD,gS=1/RG,1/RD,1/RS
def Vth(vbs): return Vth0+gamma*(np.sqrt(max(1e-9,phi2-vbs))-np.sqrt(phi2))
def f(w):
    ov=w[0]-Vth(w[2])
    return 0.0 if ov<=0 else k*ov*ov*(1+lam*w[1])
def grad(w):
    vt=Vth(w[2]); ov=w[0]-vt
    if ov<=0: return np.zeros(3)
    gm=2*k*ov*(1+lam*w[1]); go=k*ov*ov*lam
    gmb=gm*gamma/(2*np.sqrt(max(1e-9,phi2-w[2])))
    return np.array([gm,go,gmb])
def newton(G,b,a,B,c,v0):
    v=np.array(v0,float)
    for it in range(200):
        w=B@v+c; g=grad(w)
        J=G+np.outer(a,g@B)
        F=G@v+b+a*f(w)
        dv=np.linalg.solve(J,-F)
        v=v+dv
        if np.max(np.abs(F))<1e-13: break
    return v,g,J

print("=========== EXAMPLE 1: Common Source + R_S (+ R_G for Norton input) ===========")
G=np.diag([gG,gD,gS]); b=np.array([-gG*Vb,-gD*VDD,0]); a=np.array([0,1,-1])
B=np.array([[1,0,-1],[0,1,-1],[0,0,-1]],float); c=np.zeros(3)
E=np.array([[gG,0,0,0],[0,1,0,1],[0,0,1,-1]],float)   # cols: v_in, i_nD, i_nS, i_n
v,g,J=newton(G,b,a,B,c,[1.0,1.2,0.3])
print("G=\n",G,"\nb=",b,"\na=",a,"\nB=\n",B,"\nc=",c,"\nE=\n",E)
print("vQ=",v," g=(gm,go,gmb)=",g)
print("J=\n",J)
Ji=np.linalg.inv(J)
print("Rout(drain)=e_d^T J^-1 e_d =",Ji[1,1])
H=Ji[1,:]@E   # output = drain
print("H (drain out) per [v_in,i_nD,i_nS,i_n] =",H)
print("signal gain dv_d/dv_in =",H[0])
kT=4*1.380649e-23*300
print("S_out = H_in^2*? ; noise: (H[3]^2*4kT*gamma*gm)+(H[1]^2*4kT*gD)+(H[2]^2*4kT*gS) =",
      H[3]**2*kT*gamma*g[0] + H[1]**2*kT*gD + H[2]**2*kT*gS)

print()
print("=========== EXAMPLE 2: Common Gate (gate fixed Vb, input at source via R_S) ===========")
G2=np.diag([gD,gS]); b2=np.array([-gD*VDD,0]); a2=np.array([1,-1])
B2=np.array([[0,-1],[1,-1],[0,-1]],float); c2=np.array([Vb,0,0])
E2=np.array([[0,1,0,1],[gS,0,1,-1]],float)  # cols: v_in, i_nD, i_nS, i_n
v2,g2,J2=newton(G2,b2,a2,B2,c2,[1.2,0.3])
print("G=\n",G2,"\nb=",b2,"\na=",a2,"\nB=\n",B2,"\nc=",c2,"\nE=\n",E2)
print("vQ=",v2," g=",g2)
print("J=\n",J2)
Ji2=np.linalg.inv(J2)
print("Rin(source)=e_s^T J^-1 e_s =",Ji2[1,1])
print("Rout(drain)=e_d^T J^-1 e_d =",Ji2[0,0])
Hd=Ji2[0,:]@E2; Hs=Ji2[1,:]@E2
print("H drain per [v_in,i_nD,i_nS,i_n] =",Hd)
print("H source per [v_in,i_nD,i_nS,i_n] =",Hs)
print("CG gain dv_d/dv_in =",Hd[0])
