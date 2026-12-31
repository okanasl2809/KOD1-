import json,sys,glob,math,random
import numpy as np, pandas as pd
R=sys.argv[1]
def load():
    out={}
    for f in glob.glob(R+'/mcp-TradingView_MCP-mcp-tv-get-ohlcv-*.txt'):
        j=json.load(open(f)); b=j['bars']
        d=pd.DataFrame(b); d.index=pd.to_datetime(d.t,unit='s').dt.normalize()
        d=d[~d.index.duplicated()]
        sym=j.get('symbol') or j.get('description')
        out[sym]=d
    return out
BASE=dict(dLen=20,xLen=20,tAtr=3.0,bbLen=20,bbM=1.5,tr=200,mAtr=2.0,mMax=10)
def rma(x,n):
    a=np.full(len(x),np.nan); a[n-1]=x[:n].mean()
    for i in range(n,len(x)): a[i]=(a[i-1]*(n-1)+x[i])/n
    return a
def prep(d,p):
    h,l,c=d.h,d.l,d.c
    tr=pd.concat([h-l,(h-c.shift()).abs(),(l-c.shift()).abs()],axis=1).max(axis=1).values
    basis=c.rolling(p['bbLen']).mean()
    return dict(o=d.o.values,h=h.values,l=l.values,c=c.values,
      up=h.rolling(p['dLen']).max().shift().values,lo=l.rolling(p['xLen']).min().shift().values,
      a20=rma(tr,20),a14=rma(tr,14),basis=basis.values,
      lbb=(basis-p['bbM']*c.rolling(p['bbLen']).std(ddof=0)).values,
      sma=c.rolling(p['tr']).mean().values,dates=d.index)
def portfolio(data,p=BASE,cost=0.0015,cap=None,maxw=0.20,risk=0.015,start=None,end=None,engines='TM',rand=None,rng=None):
    P={s:prep(d,p) for s,d in data.items()}
    idx={s:{t:i for i,t in enumerate(v['dates'])} for s,v in P.items()}
    dates=sorted(set().union(*[set(v['dates']) for v in P.values()]))
    if start: dates=[t for t in dates if t>=pd.Timestamp(start)]
    if end: dates=[t for t in dates if t<=pd.Timestamp(end)]
    cash=1.0; pos={}; pend={}; last={}; eq=[]; trades=[]; expo=[]
    def close(k,px):
        nonlocal cash
        q=pos.pop(k); v=q['u']*px*(1-cost); cash+=v
        trades.append((k[0],k[1],v-q['spent'],(v/q['spent']-1),q['held']))
    for t in dates:
        today=[s for s in P if t in idx[s]]
        # orders from the previous close fill at today's open
        for s in today:
            v=P[s]; i=idx[s][t]; o=v['o'][i]
            for e in 'TM':
                od=pend.pop((s,e),None)
                if od is None: continue
                if od[0]=='sell' and (s,e) in pos: close((s,e),o)
                elif od[0]=='buy' and (s,e) not in pos:
                    equity=cash+sum(q['u']*last[k[0]] for k,q in pos.items())
                    w=od[1]
                    if cap is not None:
                        w=min(w,cap-sum(q['u']*last[k[0]] for k,q in pos.items())/equity)
                    amt=min(w*equity,cash/(1+0))  # no leverage
                    if amt<=0.002*equity: continue
                    cash-=amt; pos[(s,e)]=dict(u=amt*(1-cost)/o,spent=amt,stop=od[2],held=0)
        for s in today:
            v=P[s]; i=idx[s][t]
            for e in 'TM':
                q=pos.get((s,e))
                if q and v['l'][i]<=q['stop']: close((s,e),min(v['o'][i],q['stop']))
            last[s]=v['c'][i]
        for s in today:
            v=P[s]; i=idx[s][t]; c=v['c'][i]
            if i<p['tr']+1: continue
            for e in engines:
                q=pos.get((s,e))
                a=v['a20'][i] if e=='T' else v['a14'][i]; mult=p['tAtr'] if e=='T' else p['mAtr']
                if q:
                    q['held']+=1
                    if rand: ex = rng.random()<rand[1][e]
                    elif e=='T': ex = c<v['lo'][i]
                    else: ex = c>v['basis'][i] or q['held']>=p['mMax']
                    if ex: pend[(s,e)]=('sell',)
                else:
                    if rand: en = rng.random()<rand[0][(s,e)]
                    elif e=='T': en = c>v['up'][i]
                    else: en = c>v['sma'][i] and c<v['lbb'][i]
                    if en:
                        d=mult*a
                        pend[(s,e)]=('buy',min(risk/(d/c),maxw),c-d)
        total=cash+sum(q['u']*last[k[0]] for k,q in pos.items())
        eq.append(total); expo.append(1-cash/total)
    return pd.Series(eq,index=dates),trades,np.array(expo)
def stats(e,tr=None,ex=None):
    y=(e.index[-1]-e.index[0]).days/365.25
    cagr=(e.iloc[-1]/e.iloc[0])**(1/y)-1
    dd=(e/e.cummax()-1).min()
    m=e.resample('ME').last().pct_change().dropna()
    sh=m.mean()/m.std()*math.sqrt(12) if m.std()>0 else 0
    s=f"net {100*(e.iloc[-1]/e.iloc[0]-1):7.1f}% yillik {100*cagr:5.1f}% dusus {100*dd:6.1f}% sharpe {sh:4.2f}"
    if tr is not None:
        g=sum(x[2] for x in tr if x[2]>0); l=-sum(x[2] for x in tr if x[2]<0)
        s+=f" islem {len(tr):4d} KF {g/l if l else 0:4.2f}"
    if ex is not None: s+=f" ort.poz {100*ex.mean():4.0f}% max {100*ex.max():4.0f}%"
    return s
