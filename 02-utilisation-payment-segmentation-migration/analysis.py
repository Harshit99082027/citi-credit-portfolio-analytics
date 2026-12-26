"""Utilisation x payment-ratio segmentation and credit migration. Simulated data only."""
import random, json
random.seed(417)
rows=[]
for i in range(30000):
    util=random.betavariate(1.8,2.6); pay=max(0.02,min(1,random.betavariate(1.6,2.2)))
    spend=random.lognormvariate(9.6,0.8)*(0.5+util)
    d30=random.random()<0.003+0.09*util**2*(1.3-pay)
    loss=spend*random.uniform(0.4,1.1) if d30 and random.random()<0.4 else 0
    rows.append(dict(util=util,pay=pay,spend=spend,d30=d30,loss=loss))
def seg(rs):
    return {'share_pct':round(len(rs)/len(rows)*100,1),'d30_pct':round(sum(r['d30'] for r in rs)/len(rs)*100,2),
    'loss_share_pct':round(sum(r['loss'] for r in rs)/sum(r['loss'] for r in rows)*100,1),
    'spend_share_pct':round(sum(r['spend'] for r in rs)/sum(r['spend'] for r in rows)*100,1)}
hot=[r for r in rows if r['util']>0.7 and r['pay']<0.3]
safe=[r for r in rows if r['util']<0.4 and r['pay']>0.5]
out={'n':len(rows),'high_util_low_payment':seg(hot),'low_util_high_payment':seg(safe),
 'scenario_line_decrease_loss_cut_pct':round(0.35*sum(r['loss'] for r in hot)/sum(r['loss'] for r in rows)*100,1),
 'scenario_spend_cost_pct':round(0.08*sum(r['spend'] for r in hot)/sum(r['spend'] for r in rows)*100,2)}
print(json.dumps(out,indent=1))
