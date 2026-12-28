from pathlib import Path
import json, hashlib, io
import pandas as pd
ROOT=Path(__file__).resolve().parent
IDS={'respondent_id','seqn','hhid','patient_id','child_id','ip_address','email','name','record_id'}
def load_snapshot(path=ROOT/'aggregate_snapshot.json'):
    s=json.loads(Path(path).read_text(encoding='utf-8'))
    assert s['schema_version']==1 and s['c08_colab_verified']=={'code_cells':4,'executed':4,'errors':0,'code_parity':True,'aggregate_sources':36,'zip_entries':8}
    artifacts=s['artifacts']; d={}
    for a in artifacts:
        p=a['path']; b=a['content'].encode()
        assert p not in d and p.startswith(('reports/ocean/','reports/nhanes/','reports/nsch/','apps/ocean/','apps/nhanes/'))
        assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==a['git_blob_sha'],p
        d[p]=a['content']
        if p.endswith('.csv'):
            f=pd.read_csv(io.StringIO(a['content']))
            assert len(f)<1000 and not IDS.intersection(f.columns.str.lower()),p
            if 'status' in f:
                bad=f[f.status.str.startswith('suppressed',na=False)]
                labels={'dimension','field','group','status','outcome','measure','family','version','weighting','bin_low','bin_high','domain','implicate','trait','variant','df'}
                assert bad[bad.columns.difference(list(labels))].isna().all().all(),p
    assert len(d)==78
    assert json.loads(d['reports/ocean/a02/research_metadata.json'])['a01_counts']['records']==19719
    assert json.loads(d['reports/nsch/c03/research_metadata.json'])['primary_n']==45693
    assert pd.read_csv(io.StringIO(d['reports/nhanes/b03/overall_weighted.csv'])).n.eq(5068).all()
    assert json.loads(d['reports/nsch/c08/research_provenance.json'])['aggregate_sources_verified']==36
    assert all(json.loads(d[p])['passed']==n for p,n in [('apps/ocean/test_results.json',16),('apps/nhanes/test_results.json',13),('reports/nsch/c07/test_results.json',27)])
    return s,d
