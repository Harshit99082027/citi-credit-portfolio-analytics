"""ECM lever vintage and roll-rate monitor. Simulated data only."""
import random, json
random.seed(261017787)
levers={'Balance Consolidation':0.021,'Flex Loan':0.034,'Flex Pay':0.016,'Line Management':0.012}
rows=[]
for i in range(24000):
    lever=random.choices(list(levers),weights=[.24,.22,.28,.26])[0]
    mob=random.randint(1,12); util=random.betavariate(2,3); pay=random.betavariate(2,2)
    risk=levers[lever]*(0.6+mob/12)*(0.5+1.6*util)*(1.4-0.9*pay)
    d30=random.random()<risk; d60=d30 and random.random()<0.46
    rows.append(dict(lever=lever,mob=mob,util=util,d30=d30,d60=d60,bal=random.lognormvariate(10.2,0.7)))
rate=lambda rs,k: round(sum(r[k] for r in rs)/len(rs)*100,2)
out={'n':len(rows)}
for l in levers:
    rs=[r for r in rows if r['lever']==l]
    out[l]={'d30_pct':rate(rs,'d30'),'roll_30_to_60_pct':round(sum(r['d60'] for r in rs)/max(1,sum(r['d30'] for r in rs))*100,1)}
out['vintage_mob_1_3_d30']=rate([r for r in rows if r['mob']<=3],'d30')
out['vintage_mob_10_12_d30']=rate([r for r in rows if r['mob']>=10],'d30')
base_loss=sum(r['bal'] for r in rows if r['d60'])
scen=sum(r['bal']*(0.5 if r['lever']=='Flex Loan' and r['util']>0.6 else 1) for r in rows if r['d60'])
out['scenario_flex_loan_high_util_cap_loss_cut_pct']=round((1-scen/base_loss)*100,1)
print(json.dumps(out,indent=1))
