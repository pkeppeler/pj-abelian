"""Exact Python mirror of SandpileL8/Checker (QT/QS integer arithmetic, bt, bern2, critPos, cellPoly, checkTree)."""
from math import comb
Ln = 17148059167339864725708089277161519932886
Un = 17148059167339864725708089277161519932887
Dn = 10**40
def lb(x):
    a,b,c = x
    return a*Dn*Dn + b*(Ln if b >= 0 else Un)*Dn + c*(Ln*Ln if c >= 0 else Un*Un)
def isZero(x): return x == (0,0,0)
def pos(x): return lb(x) > 0
def ok(x): return isZero(x) or pos(x)
def qs_to_qt(x): a,b,c = x; return (a, 2*b, 4*c)
def add(x,y): return (x[0]+y[0], x[1]+y[1], x[2]+y[2])
def smul(k,x): return (k*x[0], k*x[1], k*x[2])
Z3=(0,0,0)
def addL(p,q):
    n=max(len(p),len(q)); return [add(p[i] if i<len(p) else Z3, q[i] if i<len(q) else Z3) for i in range(n)]
def binomRow(n): return [comb(n,k) for k in range(n+1)]
def bt(n, c):
    # q_k = sum_{m<=k} C(n-m, k-m) c_m  (c padded to n+1)
    c = list(c) + [Z3]*(n+1-len(c))
    out=[]
    for k in range(n+1):
        acc=Z3
        for m in range(k+1):
            acc=add(acc, smul(comb(n-m,k-m), c[m]))
        out.append(acc)
    return out
def bern2(ds, dw, P):
    R=[bt(dw, r) for r in P]
    R=R+[ [Z3]*(dw+1) ]*0
    cols=[[R[i][j] for i in range(len(R))] for j in range(dw+1)]
    return [bt(ds, col) for col in cols]
def headD(l, d): return l[0] if l else d
def lastD(l, d): return l[-1] if l else d
def critPos(ds, dw, B, rs0, rs1, rw0, rw1):
    if len(B) != dw+1 or any(len(c) != ds+1 for c in B): return False
    if not all(ok(x) for c in B for x in c): return False
    if not any(pos(x) for c in B for x in c): return False
    if rs0 and not any(pos(headD(c,Z3)) for c in B): return False
    if rs1 and not any(pos(lastD(c,Z3)) for c in B): return False
    if rw0 and not any(pos(x) for x in B[0]): return False
    if rw1 and not any(pos(x) for x in B[-1]): return False
    if rs0 and rw0 and not pos(B[0][0]): return False
    if rs0 and rw1 and not pos(B[-1][0]): return False
    if rs1 and rw0 and not pos(B[0][-1]): return False
    if rs1 and rw1 and not pos(B[-1][-1]): return False
    return True
def critNN(B): return all(ok(x) for c in B for x in c)
def shiftL_row(b, l, n, c):
    # 2^(l n) c((b+v)/2^l) as poly in v; c length <= n+1
    out=[]
    # Horner: H = c_n; H = (b+v) H + 2^{l(n-m)} c_m
    c=list(c)+[Z3]*(n+1-len(c))
    H=[c[n]]
    for m in range(n-1,-1,-1):
        H = addL([smul(b,x) for x in H], [Z3]+H)
        H = addL(H, [smul(2**(l*(n-m)), c[m])])
    return H
def cellPoly(ds, dw, a, k, b, l, P):
    # w-shift rows, then s-shift (outer)
    if not (b==0 and l==0):
        P=[shiftL_row(b,l,dw,r) for r in P]
    if a==0 and k==0: return P
    rows=list(P)+[[]]*(ds+1-len(P))
    width=max([len(r) for r in rows]+[1])
    rows=[list(r)+[Z3]*(width-len(r)) for r in rows]
    # Horner over rows
    H=[rows[ds]]
    for m in range(ds-1,-1,-1):
        H=[ [smul(a,x) for x in r] for r in H]
        H2=[[]]+[list(r) for r in H[:]]  # placeholder
        # (a+u)H = a H + u H : shift rows by one
        aH=H
        uH=[[Z3]*width]+[list(r) for r in (H_prev)] if False else None
        break
    # direct Taylor shift instead (same polynomial): Q(u) = sum_m rows[m] 2^{k(ds-m)} (a+u)^m
    out=[[Z3]*width for _ in range(ds+1)]
    for m in range(ds+1):
        f=2**(k*(ds-m))
        for i in range(m+1):
            coef=comb(m,i)*(a**(m-i))*f
            out[i]=[add(out[i][j], smul(coef, rows[m][j])) for j in range(width)]
    return out
def degs(P): return len(P)-1, max([len(r) for r in P]+[1])-1
def check_cell(P, ds, dw, a, k, b, l, oe, strict=True):
    C=cellPoly(ds, dw, a, k, b, l, P)
    if len(C) > ds+1 or any(len(r) > dw+1 for r in C): return False
    B=bern2(ds, dw, C)
    if not strict: return critNN(B)
    os0,os1,ow0,ow1=oe
    rs0=not(os0 and a==0); rs1=not(os1 and a+1==2**k); rw0=not(ow0 and b==0); rw1=not(ow1 and b+1==2**l)
    return critPos(ds, dw, B, rs0, rs1, rw0, rw1)
def find_tree(P, oe, a, k, b, l, strict=True, depth=0, maxd=10, wsplit=False):
    """tree: 'L' | ('S', t1, t2) | ('W', t1, t2); None if fails."""
    ds, dw = degs(P)
    if check_cell(P, ds, dw, a, k, b, l, oe, strict): return 'L'
    if depth >= maxd: return None
    t1=find_tree(P, oe, 2*a, k+1, b, l, strict, depth+1, maxd)
    if t1 is None: return None
    t2=find_tree(P, oe, 2*a+1, k+1, b, l, strict, depth+1, maxd)
    if t2 is None: return None
    return ('S', t1, t2)
def tree_lean(t):
    if t=='L': return ".leaf"
    return f"(.{'ss' if t[0]=='S' else 'sw'} {tree_lean(t[1])} {tree_lean(t[2])})"
