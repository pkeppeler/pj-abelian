import pickle, sys
sys.setrecursionlimit(100000)
import lring as R, lchk as C
D = pickle.load(open("m4_pieces.pkl", "rb")); HL = D["HL"]
PT = pickle.load(open("m4_points.pkl", "rb"))
ws = {}
for (r, i, nm) in PT["roles"]:
    W = HL[nm][2]
    for e in (1, -1):
        if C.find_tree(R.toQT(R.mul(R.const(R.ofInt(e)), W)), (True,)*4, 0, 0, 0, 0, True, maxd=0) == 'L':
            ws[(r, i)] = e; break
    else: print("no sign", r, i, nm)
pickle.dump(ws, open("m4_wsign.pkl", "wb")); print(ws)
