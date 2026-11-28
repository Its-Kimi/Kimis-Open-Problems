#!/usr/bin/env python3
from fractions import Fraction
from decimal import Decimal,localcontext
N=146
M=[89,84,86,83,80,78,22,75,30,32,77,54,40,57,52,38,48,39,36,74,47,50,37,56,53,44,55,49,51,45,43,46,64,65,66,68,71,61,70,69,60,58,62,63,59,67,73,72,87,88,85,81,79,82,76]
PAIRS=[(55,87),(57,88),(58,85),(48,67),(33,64),(34,65),(35,66),(36,68),(42,69),(44,58),(47,59),(43,60),(40,70),(39,61),(37,71),(45,62),(46,63),(6,22),(8,30),(9,32),(18,36),(22,37),(15,38),(17,39),(12,40),(31,43),(25,44),(30,45),(32,46),(20,47),(16,48),(27,49),(21,50),(29,51),(14,52),(24,53),(11,54),(26,55),(23,56),(13,57),(51,72),(49,73),(19,74),(7,75),(63,76),(10,77),(5,78),(61,79),(4,80),(60,81),(62,82),(3,83),(1,84),(2,86),(0,89)]
H=Fraction(141815007225717785884648616779831710277,143753350989097891060894451413015058880)
OLD=Fraction(67362232681442598584984992642255,68281808957461016656047941696064)
LOWER=Fraction(1232827,1250000)
# Independent compact reconstruction.
remaining=set(range(N)); reconstructed=[]
for m in M:
 assert isinstance(m,int) and 1<=m<N and remaining
 a=min(remaining)%m;s=set(range(a,N,m));assert len(s)>=2 and s<=remaining
 reconstructed.append((a,m));remaining-=s
assert not remaining and len(M)==len(set(M))
assert set(reconstructed)==set(PAIRS)
# Direct verification of the full residue-modulus pairs.
seen=[0]*N; q=dist=0
for a,m in PAIRS:
 assert type(a)==type(m)==int and 0<=a<m<N
 xs=range(a,N,m);k=len(xs);assert k>=2
 q+=k//2;dist+=k*k//4*m
 for x in xs:seen[x]+=1
assert seen==[1]*N and len({m for a,m in PAIRS})==len(PAIRS)
assert q*(N-q)==dist
assert sum((Fraction(1,m) for a,m in PAIRS),Fraction())==H<OLD
with localcontext() as c:
 c.prec=65
 d=lambda f:Decimal(f.numerator)/Decimal(f.denominator)
 print('PASS n=',N,'classes=',len(PAIRS),'Q=',q,'defect=',q*(N-q)-dist)
 print('heft=',H,'=',d(H));print('gap=',d(H-LOWER));print('gap reduction percent=',d((OLD-H)/(OLD-LOWER)*100))
