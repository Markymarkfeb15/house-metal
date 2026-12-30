# How different are the six levels of a castle in outline? Each summer picture is scaled to the same width, blacked in, and laid over
# the others with the gate side down. 100 means the same shape. python level_outline.py redcliff oldmill ...   (or: all)
import sys,os,glob
import numpy as np
from PIL import Image
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/battle3d/still/castle-campaign-seat-')
LIMIT={1:70,2:72,3:75,4:80,5:88}      # the most a level may share with the grand castle's outline
PREV=85      # and with the level before it
def shape(p,W=200,H=420):
    a=Image.open(p).convert('RGBA');a=a.crop(a.split()[3].point(lambda v:255*(v>110)).getbbox());a=a.resize((W,max(1,round(a.height*W/a.width))),Image.LANCZOS);m=np.asarray(a.split()[3])>110;o=np.zeros((H,W),bool);h=min(H,m.shape[0]);o[H-h:]=m[-h:];return o
def same(a,b):return round(100*(a&b).sum()/(a|b).sum())
if __name__=='__main__':
    N=sys.argv[1:]
    if N in([],['all']):N=sorted({os.path.basename(p)[21:-7] for p in glob.glob(D+'*-6.webp')})
    print('castle          same outline as level 6: 1  2  3  4  5   | as the level before: 2  3  4  5  6')
    for n in N:
        S=[shape(f'{D}{n}-{l}.webp') for l in range(1,7)];A=[same(s,S[5]) for s in S[:5]];B=[same(S[i],S[i+1]) for i in range(5)];bad=[f'{l} is like 6' for l in LIMIT if A[l-1]>LIMIT[l]]+[f'{i+2} is like {i+1}' for i in range(4) if B[i]>PREV]
        print(f'{n:15}',*(f'{v:3}' for v in A),'  |',*(f'{v:3}' for v in B),'  TOO ALIKE: '+', '.join(bad) if bad else '')
