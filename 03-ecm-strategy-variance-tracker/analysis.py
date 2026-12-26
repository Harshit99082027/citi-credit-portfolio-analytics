"""Post-implementation ECM strategy variance tracker. Simulated scenario inputs."""
import json
segs=['Prime revolvers','Near-prime revolvers','Transactors','Thin-file']
exp={'Prime revolvers':1.1,'Near-prime revolvers':3.4,'Transactors':0.4,'Thin-file':4.8}
act={'Prime revolvers':1.3,'Near-prime revolvers':4.6,'Transactors':0.5,'Thin-file':6.1}
mix_e={'Prime revolvers':.38,'Near-prime revolvers':.27,'Transactors':.22,'Thin-file':.13}
mix_a={'Prime revolvers':.33,'Near-prime revolvers':.30,'Transactors':.20,'Thin-file':.17}
e=sum(mix_e[s]*exp[s] for s in segs); a=sum(mix_a[s]*act[s] for s in segs); m=sum(mix_a[s]*exp[s] for s in segs)
out={'accounts':18000,'expected_d30_pct':round(e,2),'actual_d30_pct':round(a,2),'variance_pp':round(a-e,2),
 'mix_effect_pp':round(m-e,2),'rate_effect_pp':round(a-m,2),
 'nearprime_thinfile_share_of_variance_pct':round(sum(mix_a[s]*(act[s]-exp[s]) for s in segs[1::2])/(a-e)*100,1) if False else round(sum(mix_a[s]*(act[s]-exp[s]) for s in ['Near-prime revolvers','Thin-file'])/(a-e)*100,1),
 'scenario_recovery_pp':round(0.5*sum(mix_a[s]*(act[s]-exp[s]) for s in ['Near-prime revolvers','Thin-file']),2),
 'attrition_expected_pct':2.0,'attrition_actual_pct':2.7}
print(json.dumps(out,indent=1))
