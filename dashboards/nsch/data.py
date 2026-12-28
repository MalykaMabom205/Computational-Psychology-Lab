"""Immutable aggregate snapshot loader; no respondent records or network requests."""
from pathlib import Path
import json,hashlib,io
import pandas as pd
import numpy as np
ROOT=Path(__file__).resolve().parent
def load_snapshot(path=ROOT/'aggregate_snapshot.json'):
    snap=json.loads(Path(path).read_text(encoding='utf-8'))
    assert snap['schema_version']==1
    assert snap['c06_colab_verified']=={'code_cells':16,'executed':16,'errors':0,'code_parity':True}
    data={};sha={}
    for a in snap['artifacts']:
        key=a['path'];b=a['content'].encode()
        assert key.startswith('reports/nsch/') and key not in data
        assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==a['git_blob_sha'],key
        data[key]=a['content'];sha[key]=a['git_blob_sha']
    assert len(data)==28
    for path,content in data.items():
        if path.endswith('.csv'):
            d=pd.read_csv(io.StringIO(content))
            forbidden={'hhid','respondent_id','child_id','seqn','ip_address','email','name','individual_prediction','score_id'}
            assert not forbidden.intersection(d.columns.str.lower()) and len(d)<1000
            if 'status' in d and d.status.eq('suppressed').any():
                # Descriptive group/bin labels may remain; no suppressed numeric data.
                labels={'dimension','group','status','outcome','measure','family','version','weighting','bin_low','bin_high','domain','implicate'}
                assert d.loc[d.status.eq('suppressed'),d.columns.difference(list(labels))].isna().all().all(),path
    def meta(stage):return json.loads(data[f'reports/nsch/{stage}/research_metadata.json'])
    def csv(stage,name):return pd.read_csv(io.StringIO(data[f'reports/nsch/{stage}/{name}.csv']))
    m1,m2,m3,m4,m5,m6=[meta(f'c0{i}') for i in range(1,7)]
    assert m1['full_rows']==m2['design_full_n']==m3['full_n']==m4['full_n']==m5['full_n']==55162
    assert m1['survey_design']['crossed_strata']==m3['strata']==m4['strata']==102
    assert m2['domain_n']['ages_3_17']==m3['primary_n']==m4['primary_n']==45693
    assert m3['mi_implicates']==m4['mi_implicates']==6 and m4['fits']==m4['converged']==120
    assert all(m['respondent_exports'] is False for m in (m3,m4,m5,m6))
    a=csv('c02','outcome_audit');b=csv('c03','prevalence')
    for r in b.itertuples():
        q=a[(a.domain==r.domain)&(a.condition==r.outcome)].iloc[0]
        assert q.known_n==r.n and q.current_n==r.events
    assert sha['reports/nsch/c03/prevalence.csv']==m4['c03_prevalence_git_blob']
    assert sha['reports/nsch/c04/research_metadata.json']==m5['c04_metadata_git_blob']
    assert sha['reports/nsch/c05/research_metadata.json']==m6['c05_metadata_git_blob']
    assert sha['reports/nsch/c05/test_metrics.csv']==m6['c05_test_metrics_git_blob']
    assert sha['reports/nsch/c05/split_audit.csv']==m6['c05_split_audit_git_blob']
    assert m5['selected_family']==m6['locked_model']=='Random forest' and m5['threshold']==m6['threshold']==.085
    assert sum(m5['splits'].values())==m5['eligible_known_adhd_n']==45258 and m5['splits']['test']==m6['test_n']==6789
    assert csv('c06','c05_parity').abs_difference.max()<1e-4
    d=csv('c05','test_metrics');r=d[(d.family=='Random forest')&(d.weighting=='weighted')&(d.version=='calibrated')].iloc[0]
    assert np.isclose(r.roc_auc,m5['test_weighted_roc_auc']) and np.isclose(r.average_precision,m5['test_weighted_ap'])
    g=csv('c06','subgroup_metrics');assert g.status.eq('ok').sum()==20 and g.status.eq('suppressed').sum()==10
    assert m6['shap_coalitions']==16 and m6['shap_additivity_max_error']<1e-10
    return data,{'aggregate_git_blobs_verified':len(data),'c01_c06_continuity':True,'suppression_preserved':True,'respondent_exports':False,'c06_colab_verified':snap['c06_colab_verified']}
