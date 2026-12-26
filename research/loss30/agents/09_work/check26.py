"""26 Dec: re-check of statements in 09.md that my own saved output seemed to contradict. Reads feat.pkl only; adds the six unplanned cuts to rules.csv."""
import pandas as pd, numpy as np
A='D:/ApexOptions/research/loss30/agents/09_work/'; Y=pd.read_pickle(A+'feat.pkl'); Y['cap']=(Y.ask/Y.trigger_ltp-1)*100; Y['like']=Y.slip/Y.trigger_ltp*100; Y['exp']=Y.day==Y.expiry
P=Y[(Y.book!='random_entry')&(Y.period=='last30')]; U=P.drop_duplicates('trade'); rng=np.random.default_rng(5); BK=['adv_expand','ch_break','sq_expand','rev_fbreak','noise_brk','ec_noise_brk','itm_vw','summit_turn']
s=U[U.how=='STRAIGHT']; print('1 STRAIGHT',len(s),'Nifty at sale: against',(s.nz<0).sum(),'flat',(s.nz==0).sum(),'closest to flat',s.nz.nlargest(4).round(1).tolist())
for b in BK:
    t=P[P.book==b]; q=t[t.how=='STRAIGHT']; o=t[(t.cost<=0)&(t.how!='STRAIGHT')]; w=t[t.cost>0]
    print(f"  {b:13} straight {len(q)}: Nifty after 60 s mean {q.na60.mean():+.1f} middle {q.na60.median():+.1f} each {sorted(q.na60.round(0).astype(int).tolist())[:8]} | 15-minute run: straight {q.run15.mean():.0f} other losers {o.run15.mean():.0f} winners {w.run15.mean():.0f} all {t.run15.mean():.0f}")
print('2 PRICE AT SIGNAL against price paid, of',len(U),'| ask against last price >0.3',(U.cap>.3).sum(),'>1',(U.cap>1).sum(),'| last price against last price >0.3',(U.like>.3).sum(),'>1',(U.like>1).sum(),'missing',U.like.isna().sum(),'| half the spread, average',round(U.spread_pct.mean()/2,2),'| widest spread any book',round(U.spread_pct.max(),2),'rev_fbreak',round(P[P.book=='rev_fbreak'].spread_pct.max(),2),'summit_turn',round(P[P.book=='summit_turn'].spread_pct.max(),2))
for k in (.3,.6,1.):
    q=U[U.cap>k]; print(f"  ceiling {k}: refused {len(q)} on {q.day.nunique()}d avg {q.cost.mean():+.2f} lost {(q.cost<=0).sum()} won {(q.cost>0).sum()} | by book",{b:(int((P[P.book==b].cap>k).sum()),round(P[(P.book==b)&(P.cap>k)].cost.mean(),1)) for b in BK if (P[P.book==b].cap>k).any()})
def sec(r): return (r+19800)%86400
W=[('2026-11-13','11:30','12:23'),('2026-12-03','09:15','15:30'),('2026-12-24','12:33','12:50'),('2026-12-24','14:48','14:51')]; h=lambda x:int(x[:2])*3600+int(x[3:])*60
bad=np.zeros(len(U),bool)
for d,a,z in W:
    m=((U.day==d)&(sec(U.t_in)<h(z))&(sec(U.t_out)>h(a))).values; bad|=m; q=U[m]; print('3 FAULTY TIME',d,a,z,'trades',len(q),'lost',(q.cost<=0).sum(),'straight',(q.how=='STRAIGHT').sum(),'sum',round(q.cost.sum(),1),q.book.value_counts().to_dict())
g=U[~bad]; print('  without them:',len(g),'trades, lost',(g.cost<=0).sum(),'straight',(g.how=='STRAIGHT').sum(),'| unexplained >2 refused',(g.expl60>2).sum(),'avg',round(g[g.expl60>2].cost.mean(),2))
print('4 UNEXPLAINED >2 % by book, last 30 sessions: average trade before > after, day gain is in judge.txt')
for b in BK:
    t=P[P.book==b]; k=t[~(t.expl60>2)]; r=t[t.expl60>2]; print(f"  {b:13} {len(t)} {t.cost.mean():+.2f} > {len(k)} {k.cost.mean():+.2f} (without its best two {(k.cost.sum()-k.cost.nlargest(2).sum())/max(1,len(k)-2):+.2f}) refused {len(r)} {r.cost.mean():+.2f}")
t=P[(P.book=='adv_expand')&(P.day!='2026-11-23')]; r=t[t.expl60>2]; k=t[~(t.expl60>2)]; print(f"  adv_expand without 23 Nov: refused {len(r)} avg {r.cost.mean():+.2f} lost {(r.cost<=0).sum()}, kept {len(k)} avg {k.cost.mean():+.2f}"); q=U[(U.day!='2026-11-23')&(U.expl60>2)]; print('  all eight without 23 Nov: refused',len(q),'avg',round(q.cost.mean(),2))
print('5 CUTS I LOOKED AT BUT DID NOT PLAN OR REPORT (different trades)'); C={'volatility up over 0.05':'iv_rise>.05','spread over 0.27 %':'spread_pct>.27','up over 8 % in 60 s':'prem60>8','over 10 % above 10-min average':'vs_avg10>10','Nifty run over 40 in 15 min':'run15>40','at the top of its 10-min range':'pos10>=.99'}; ds=sorted(U.day.unique()); od=set(ds[::2]); R=[]
for n,e in C.items():
    m=U.eval(e); q=U[m]; G=[(x.cost.values,int(m[x.index].sum())) for _,x in U.groupby('day')]; rr=[sum(c[rng.choice(len(c),j,replace=False)].sum() for c,j in G if j)/len(q) for _ in range(2000)]
    print(f"  {n:32} refused {len(q)} on {q.day.nunique()}d avg {q.cost.mean():+.2f} (odd {q[q.day.isin(od)].cost.mean():+.2f} even {q[~q.day.isin(od)].cost.mean():+.2f}) lost {(q.cost<=0).sum()} won {(q.cost>0).sum()} kept {U[~m].cost.mean():+.2f} | random on the same days as bad {np.mean(np.array(rr)<=q.cost.mean())*100:.1f}% | random_entry: ",end='')
    x=Y[Y.book=='random_entry']; print(' / '.join(f"{p} {len(v)} {v.cost.mean():+.2f}" for p,v in ((p,x[(x.period==p)&x.eval(e)]) for p in ('last30','early16'))))
    for b in BK:
        t=P[P.book==b].sort_values('t_in'); mm=t.eval(e)
        for d,y in t.groupby('day'):
            z=mm[y.index]; R.append(('9 UNPLANNED CUT',n,b,d,round(((1+y.cost/100).prod()-1)*100,3),round(((1+y.cost[~z]/100).prod()-1)*100,3),int(z.sum())))
D=pd.read_csv(A+'rules.csv'); D=pd.concat([D[D.idea!='9 UNPLANNED CUT'],pd.DataFrame(R,columns=D.columns)]); D.to_csv(A+'rules.csv',index=False); print('rules.csv',len(D),D.groupby('idea').setting.nunique().to_dict())
