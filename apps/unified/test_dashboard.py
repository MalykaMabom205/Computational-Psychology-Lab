from pathlib import Path
import json,tempfile,sys
from streamlit.testing.v1 import AppTest
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from data import load_snapshot
checks=[]
def check(label,cond=True):
    assert cond,label
    checks.append(label)
s,d=load_snapshot();check('78 pinned aggregate blobs',len(d)==78)
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'tampered.json';s['artifacts'][0]['content']+=' ';p.write_text(json.dumps(s))
    try:load_snapshot(p)
    except AssertionError:check('tamper rejection')
    else:raise AssertionError('tampered data accepted')
at=AppTest.from_file(str(ROOT/'streamlit_app.py'),default_timeout=45).run()
def valid(label):check(label,not at.exception and bool(at.title))
valid('overview')
at.button(key='go_ocean').click().run();valid('overview navigation')
pages={
 'OCEAN | Personality':('o_mode',['Trait distributions','Correlations','Reliability and factors','Clustering and robustness','Subgroup representation']),
 'NHANES | Adult mental health':('b_mode',['Symptom severity','Subgroup disparities','Adjusted associations','Missing outcome sensitivity','Symptom correlations']),
 'NSCH | Child mental health':('c_mode',['Condition prevalence','Co-occurrence','Healthcare access','Subgroup disparities','Adjusted associations','Missing outcome sensitivity'])}
for page,(key,modes) in pages.items():
    at.radio(key='page').set_value(page).run();valid(page)
    for mode in modes:
        at.selectbox(key=key).set_value(mode).run();valid(page+': '+mode)
        check('aggregate table: '+mode,bool(at.dataframe))
        for selector in {'Correlations':['o_corr'],'Reliability and factors':['o_subset'],'Subgroup representation':['o_group'],'Subgroup disparities':['b_group'] if key=='b_mode' else ['c_dim','c_out'],'Adjusted associations':['b_scenario'] if key=='b_mode' else ['c_reg','c_term'],'Co-occurrence':['c_co'],'Healthcare access':['c_access']}.get(mode,[]):
            if len(at.selectbox(key=selector).options)>1:
                at.selectbox(key=selector).select_index(1).run();valid('alternate '+selector)
    if key=='c_mode':
        at.selectbox(key='c_domain').select_index(1).run();valid('alternate NSCH age domain')
at.radio(key='page').set_value('Model validation & fairness').run();valid('model audit')
for study in ['NHANES — PHQ-9 ≥10','NSCH — current ADHD label']:
    at.selectbox(key='ml_study').set_value(study).run();valid(study)
    for mode in ['Weighted model metrics','Calibration','Subgroup errors','Feature attribution','Feature ablation']:
        at.selectbox(key='ml_mode').set_value(mode).run();valid(study+': '+mode)
        check('model aggregate table: '+mode,bool(at.dataframe))
        if mode=='Subgroup errors':
            at.selectbox(key='ml_dim').select_index(1).run();valid('alternate model subgroup '+study)
        if mode=='Feature ablation' and study.startswith('NHANES'):
            at.selectbox(key='ml_policy').select_index(1).run();valid('alternate threshold policy')
at.radio(key='page').set_value('Research library').run();valid('research library')
for i in range(3):
    at.selectbox(key='report_choice').select_index(i).run();valid('research report '+str(i+1))
at.radio(key='page').set_value('Methods & roadmap').run();valid('methods and provenance')
check('manifest has 78 source hashes',len(at.dataframe[0].value)==78)
print(json.dumps({'passed':len(checks),'failed':0,'pages_tested':7,'aggregate_sources_verified':78,'checks':checks},indent=2))
