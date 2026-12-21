"""用 Python 3.10+ 的标准库复核选定算例。检查数值、恒等式与现行源码中的关键结果。"""
from pathlib import Path
from fractions import Fraction as F
from math import log,log10,exp,cos,sin,sqrt,prod,factorial
from collections import Counter
from itertools import permutations
import sys
root=next(p for p in Path(__file__).resolve().parents if (p/'chapters/ch01.tex').exists())
chapters={int(p.stem[-1]):p.read_text(encoding='utf8') for p in (root/'chapters').glob('*.tex')}
count=Counter()
def test(c,b,where):
    if not b:raise ValueError((c,where))
    count[c]+=1
def printed(c,x,d):
    v=f'{float(x):.{d}f}'
    test(c,v in chapters[c] or (v.startswith('-0.') and '-'+v[2:] in chapters[c]) or (v.startswith('0.') and v[1:] in chapters[c]),v)
def det(a):
    return sum((-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))*prod(a[i][j] for i,j in enumerate(p)) for p in permutations(range(len(a))))
def solve(a,b):
    for j in range(len(b)):
        yield F(det([[b[i] if k==j else x for k,x in enumerate(r)] for i,r in enumerate(a)]),det(a))
def regression(x,y):
    n=len(x)
    xx=sum(t*t for t in x)
    xy=sum(t*z for t,z in zip(x,y))
    beta=(n*xy-sum(x)*sum(y))/(n*xx-sum(x)**2)
    return (sum(y)-beta*sum(x))/n,beta
# 1. 真值与近似分母、余弦题、误差保证
for i in range(-12,13):
    for j in (-2,-1,1,2):
        x=F(i,3)
        a=x+F(j,100)
        if not x:continue
        t=(a-x)/a
        test(1,(a-x)/x==t/(1-t) and abs((a-x)/x)<=abs(a-x)/(abs(a)-abs(a-x)),(x,a))
u=cos(.871)/1.30
printed(1,u,10)
extrema=[cos(v)/w for v in (.8705,.8715) for w in (1.295,1.305)]
test(1,.0005<max(abs(v-u) for v in extrema)<.00221,'cos')
test(1,F(513,100)**2-F(508,100)**2==F(5105,10000),'square')
test(1,F(518,100)**2-F(513,100)**2==F(5155,10000),'square')
# 2. 两套插值、四个 Hermite 基函数、自然样条
z=list(map(F,'2.3026 2.3979 2.4849 2.5649'.split()))
values=[]
for start in (0,1):
    ids=range(start,start+3)
    values.append(sum(z[i]*prod((F(3,2)-j)/(i-j) for j in ids if i!=j) for i in ids))
printed(2,values[0],7)
printed(2,values[1],6)
printed(2,sum(values)/2,8)
for k,(a,b,c,d) in enumerate([(1,0,-3,2),(0,0,3,-2),(0,1,-2,1),(0,0,-1,1)]):
    test(2,[a,a+b+c+d,b,b+2*c+3*d]==[int(i==k) for i in range(4)],k)
test(2,6*(-1-1)/4==-3 and 3-3==0,'spline')
# 3. 权重、模型变换、残差回代
rs=[F(277,108)+F(65,54)*x-y for x,y in enumerate([4,F('4.5'),6,8,F('8.5')],1)]
w=[2,1,3,1,1]
for j in (0,1):test(3,sum((i+1)**j*a*r for i,(a,r) in enumerate(zip(w,rs)))==0,j)
test(3,sum(a*r*r for a,r in zip(w,rs))==F(22,27),'weighted residual')
for a in regression([sin(i) for i in range(4)],[1,2,1.05,.01]):printed(3,a,8)
z=[4,6.4,8,8.8,9.22,9.5,9.7,9.86,10,10.2,10.32,10.42,10.5,10.55,10.58,10.6]
x=[1/i for i in range(1,17)]
for transform,inverse in [(lambda x:1/x,lambda x:1/x),(log,exp)]:
    a,b=regression(x,list(map(transform,z)))
    residuals=[inverse(a+b*u)-v for u,v in zip(x,z)]
    s=sum(r*r for r in residuals)
    for t in (s,max(map(abs,residuals)),sqrt(s),sqrt(s/16)):printed(3,t,8)
# 4. 矩条件、八等分、梯形二分、龙贝格、带权高斯
for weights,degree,coef in [([1,1],1,-F(1,12)),([1,4,1],3,-F(1,2880)),([7,32,12,32,7],5,-F(1,1935360))]:
    for j in range(degree+2):
        err=F(1,j+1)-sum(w*F(k,len(weights)-1)**j for k,w in enumerate(weights))/sum(weights)
        test(4,err==(0 if j<=degree else coef*factorial(j)),(j,err))
fs=[F(8*k,256+k*k) for k in range(9)]
for weights,denom in [([1,2,2,2,2,2,2,2,1],16),([1,4,2,4,2,4,2,4,1],24)]:
    printed(4,sum(w*x for w,x in zip(weights,fs))/denom,10)
si=sum((-1)**j/((2*j+1)*factorial(2*j+1)) for j in range(13))
rom=[]
for k in range(11):
    n=2**k
    t=((1+sin(1))/2+sum(sin(i/n)/(i/n) for i in range(1,n)))/n
    printed(4,t,7)
    test(4,(abs(t-si)<5e-8)==(k==10),k)
    row=[t]
    for j in range(1,k+1):row.append((4**j*row[-1]-rom[-1][j-1])/(4**j-1))
    if k<=3:
        for r in row:printed(4,r,10)
    rom.append(row)
for j in range(4):
    val=sum((1/3+i*sqrt(70)/150)*(5/9+i*2*sqrt(70)/63)**j for i in (-1,1))
    test(4,abs(val-2/(2*j+3))<1e-14,('Gauss',j))
# 5. 克莱默法则与消元，主子式、有限输入解、希尔伯特近似系统
test(5,11*factorial(10)*9==359251200,'Cramer')
for n in range(1,31):
    test(5,3*(sum(r*r+2*r for r in range(1,n))+n*(n+1)//2)==n**3+3*n*n-n,n)
    test(5,6*(sum(r*r+r for r in range(1,n))+n*(n-1)//2)==n*(n-1)*(2*n+5),n)
A=[[2,-1,1],[-1,-2,3],[1,3,1]]
test(5,[det([row[:i] for row in A[:i]]) for i in (1,2,3)]==[2,-5,-27],'LDL')
for t in solve([[1,2000,3000],[-1000,3712,4623],[-2000,1072,5643]],[1000,2000,3000]):printed(5,t,8)
for t in solve([[1000,500,333],[500,333,250],[333,250,200]],[1830,1080,783]):printed(5,t,10)
# 6. 迭代顺序与停机阈值
x=y=z=F(0)
for k in range(1,11):
    x,y,z=(20+3*y-2*z)/8,(33-4*x+z)/11,(36-6*x-3*y)/12
    if k in (1,2,3,5,10):
        for t in (x,y,z):printed(6,t,9)
x=y=z=F(0)
for _ in range(2):
    x=(20+3*y-2*z)/8
    y=(33-4*x+z)/11
    z=(36-6*x-3*y)/12
test(6,(x,y,z)==(F(131,44),F(491,242),F(243,242)),'GS')
for eps in (1e-2,1e-5):
    counts=[]
    for w in range(10,20):
        v=[0.]*4
        for k in range(1,500):
            for i in range(4):v[i]+=(w/10)*((sum(v)-v[i]-1)/4-v[i])
            if sum((u+1)**2 for u in v)<eps**2:break
        counts.append(k)
    test(6,'&'.join(map(str,counts)) in chapters[6],counts)
for t in (-5,-2,0,3,6):test(6,det([[t,1,3],[1,t,2],[-3,2,t]])==t*(t*t+4),t)
# 7. 取实际步长作停机判断，迭代中不先舍入
for x,g,eps,n in [(2.5,lambda x:2+exp(-x),.001,4),(4,lambda x:4+2*cos(x)/3,.001,5),(1.2,lambda x:x-(x*x-2)/2,1e-5,13),(1.2,lambda x:x-(x*x-2)/(2*sqrt(2)),1e-5,4)]:
    for k in range(1,n+1):
        x,old=g(x),x
        printed(7,x,10)
        test(7,(abs(x-old)<eps)==(k==n),(x,k))
x=1
for _ in range(7):
    x=log10(x+2)
    printed(7,x,10)
x=.5
for _ in range(3):
    x-=(x-exp(-x))/(x+1)
    printed(7,x,12)
x,y=.5,.6
f=lambda x:x-exp(-x)
for _ in range(3):
    x,y=y,y-f(y)*(y-x)/(f(y)-f(x))
    printed(7,y,12)
# 9. 递推与泰勒主项，用单项式逐次匹配
z=2
for k in range(4):
    z=2+.01*sin(1.01*z)
    printed(9,z,10)
for k in (2,3,4):printed(9,sum(exp((j/2)**2)/2 for j in range(k)),9)
for j in range(4):
    d=lambda t:0 if j==0 else j*t**(j-1)
    r=1-F(0**j+(-1)**j,2)-F(4*d(1)-d(0)+3*d(-1),4)
    test(9,r/factorial(j)==[0,0,0,F(-5,8)][j],('11',j))
for b in (-3,-1,0,1,5):
    for j in range(5):
        r=2**j+(b-1)-b*0**j-F((b+3)*d(2)+(3*b+1)*d(0),4)
        test(9,r/factorial(j)==[0,0,0,-F(b+1,3),-F(7*b+9,24)][j],('12',j,b))
print('OK',dict(sorted(count.items())),sum(count.values()))


