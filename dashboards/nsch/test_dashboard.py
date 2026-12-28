"""Offline integration tests for every dashboard page and selected alternate controls."""
import sys, json, tempfile
from pathlib import Path
from streamlit.testing.v1 import AppTest
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from data import load_snapshot
checks=[]
def check(name,condition):
    assert condition,name
    checks.append(name)
data,verification=load_snapshot()
check('28 verified aggregate blobs',len(data)==28)
check('cross-stage parity and suppression',verification['c01_c06_continuity'] and verification['suppression_preserved'] and not verification['respondent_exports'])
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'tampered.json'
    obj=json.loads((ROOT/'aggregate_snapshot.json').read_text())
    obj['artifacts'][0]['content']+=' '
    p.write_text(json.dumps(obj))
    rejected=False
    try:load_snapshot(p)
    except AssertionError:rejected=True
    check('tampered aggregate rejected',rejected)
at=AppTest.from_file(str(ROOT/'app.py'),default_timeout=30).run()
pages=['Overview','Prevalence & co-occurrence','Disparities & access','Regression & sensitivity','Model validation','Explainability & fairness','Methods & provenance']
for page in pages:
    at.radio(key='page').set_value(page).run()
    check('page: '+page,not at.exception and bool(at.title) and at.title[0].value==page)
    if page!='Overview':
        check('aggregate table: '+page,bool(at.dataframe))
    if page=='Overview':
        check('overview metrics',len(at.metric)>=9)
    if page=='Prevalence & co-occurrence':
        at.selectbox(key='domain').set_value('ages_6_17').run()
        check('alternate age domain',not at.exception)
    if page=='Disparities & access':
        for key in ['epi_dim','epi_outcome','access_measure']:
            at.selectbox(key=key).select_index(1).run()
            check('alternate '+key,not at.exception)
    if page=='Regression & sensitivity':
        at.selectbox(key='reg_outcome').select_index(1).run()
        check('alternate condition',not at.exception)
        at.selectbox(key='reg_term').select_index(1).run()
        check('alternate contrast',not at.exception)
    if page=='Model validation':
        at.radio(key='weighting').set_value('unweighted').run()
        check('alternate evaluation weighting',not at.exception)
    if page=='Explainability & fairness':
        at.selectbox(key='fair_dim').select_index(1).run()
        check('alternate fairness dimension',not at.exception)
        at.selectbox(key='fair_metric').set_value('Calibration gap').run()
        check('alternate fairness metric',not at.exception)
        if any(s.key=='fair_group' for s in at.selectbox):
            at.selectbox(key='fair_group').select_index(0).run()
            check('calibration group selection',not at.exception)
print(json.dumps({'passed':len(checks),'failed':0,'pages_tested':len(pages),'checks':checks},indent=2))
