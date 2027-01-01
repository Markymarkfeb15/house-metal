# level_outline.py for the buildings round a castle: how much of level 6's outline each lower level shares. python place_outline.py gullwatch ... (or: all) [dir]
import sys,os,glob
from level_outline import shape,same,LIMIT,PREV
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/battle3d/still')
if __name__=='__main__':
    A=sys.argv[1:];D=A.pop() if len(A)>1 and '/' in A[-1] else D;N=A if A and A!=['all'] else sorted({os.path.basename(p).split('-')[3] for p in glob.glob(D+'/castle-campaign-place-*-armory-6*.webp')})
    print('building                same outline as level 6: 1  2  3  4  5   | as the level before: 2  3  4  5  6')
    for n in N:
        for r in('armory','barracks','stables','magetower'):
            F=[next((f for f in(f'{D}/castle-campaign-place-{n}-{r}-{l}{s}.webp' for s in('','_snow')) if os.path.exists(f)),None) for l in range(1,7)]
            if None in F:continue
            S=[shape(f) for f in F];a=[same(s,S[5]) for s in S[:5]];b=[same(S[i],S[i+1]) for i in range(5)];bad=[f'{l} is like 6' for l in LIMIT if a[l-1]>LIMIT[l]]+[f'{i+2} is like {i+1}' for i in range(4) if b[i]>PREV]
            print(f'{n+" "+r:23}',*(f'{v:3}' for v in a),'  |',*(f'{v:3}' for v in b),'  TOO ALIKE: '+', '.join(bad) if bad else '')
