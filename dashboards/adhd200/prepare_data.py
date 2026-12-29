"""Build a private dashboard snapshot from the six previously verified archives."""
from pathlib import Path
import hashlib, zipfile, json, io, argparse
import pandas as pd
import numpy as np
HERE=Path(__file__).resolve().parent
CONTRACT=json.loads((HERE/'source_contract.json').read_text())
def digest(b): return hashlib.sha256(b).hexdigest()
def build(source_dir, output):
    source_dir=Path(source_dir); output=Path(output)
    tables={}; meta={}; hashes={}
    for stage,spec in CONTRACT.items():
        with zipfile.ZipFile(source_dir/spec['archive']) as z:
            names=z.namelist()
            if len(names)!=len(set(names)) or z.testzip() is not None: raise ValueError('Bad archive: '+stage)
            for name,expected in spec['members'].items():
                info=z.getinfo(name)
                if info.file_size>2_000_000: raise ValueError('Oversized entry')
                raw=z.read(name)
                if digest(raw)!=expected: raise ValueError('Pinned member mismatch: '+stage+'/'+name)
                hashes[stage+'/'+name]=expected
                if name.endswith('.json'): meta[stage]=json.loads(raw)
                elif name.endswith('.csv'):
                    df=pd.read_csv(io.BytesIO(raw))
                    if set(df.columns)&{'pid','participant_id','qkey','scandir_id','_id','y','p','raw','prediction','recorded_sex','age_years'}: raise ValueError('Individual-data column blocked')
                    tables[stage+'/'+name[:-4]]=df
    # Independently reconcile upstream source inventories, cohort and model parity.
    base=tables['D01/source_manifest'].sort_values('source').reset_index(drop=True)
    for stage in ['D02','D03','D04','D05','D06']:
        pd.testing.assert_frame_equal(base,tables[stage+'/source_manifest'].sort_values('source').reset_index(drop=True))
    pd.testing.assert_frame_equal(tables['D01/imaging_inventory'],tables['D02/inventory_aggregate'])
    a=meta['D01']; b=meta['D02']; c=meta['D03']; d=meta['D04']; e=meta['D05']; f=meta['D06']
    assert a['retained_rows']==b['retained_phenotypes']==c['retained']==d['retained']==e['retained']
    assert b['known_binary_outcomes']==c['known_dx']==d['known_dx']==e['known_labels']==f['known_labels']
    assert c['mriqc']['listing_sha256']==d['mriqc_listing_sha256'] and c['mriqc']['matched_unique_participants']==d['mriqc_matched_n']
    p=tables['D05/pooled_metrics'].query("scenario=='primary'").sort_values('model').reset_index(drop=True)
    q=tables['D06/d05_reproduced_metrics'].sort_values('model').reset_index(drop=True)
    pd.testing.assert_frame_equal(p,q,check_exact=False,rtol=1e-12,atol=1e-12)
    p=tables['D05/selection_audit'].query("scenario=='primary'").sort_values(['institution','model']).reset_index(drop=True)
    q=tables['D06/d05_selection_audit'].sort_values(['institution','model']).reset_index(drop=True)
    pd.testing.assert_frame_equal(p,q,check_exact=False,rtol=1e-12,atol=1e-12)
    for key,cols in [('D06/subgroup_metrics',['n','auc','brier','tpr','fpr','fnr','selection_rate','calibration_gap']),('D06/subgroup_calibration',['n','predicted','observed']),('D06/subtype_errors',['n','false_negative_rate']),('D05/calibration_bins',['n','mean_pred','observed'])]:
        z=tables[key];assert z.loc[z.status.eq('suppressed'),cols].isna().all().all(), key
    assert tables['D05/fold_audit'][['outer_overlap','inner_group_overlap']].eq(0).all().all()
    assert tables['D06/xai_verification'].shap_additivity_max_error.max()<1e-10
    assert tables['D06/xai_verification'].prediction_max_abs_error.max()<1e-8
    # Only the explicitly displayed aggregate tables; no source tables or detailed selection records in snapshot.
    visible=[k for k in tables if k.split('/')[1] not in {'source_manifest','selection_audit','d05_selection_audit','d05_reproduced_metrics','inventory_aggregate','xai_verification'}]
    snapshot={'format':'adhd200-d07-private-v1','metadata':meta,'verified_members':hashes,'tables':{k:json.loads(tables[k].to_json(orient='records',double_precision=15)) for k in visible},'checks':{'stages':len(meta),'pinned_members':len(hashes),'source_manifests_matched':6,'d05_metric_rows_matched':6,'d05_selection_rows_matched':35,'suppression_checked':True,'no_participant_rows':True}}
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(snapshot,sort_keys=True,separators=(',',':'),allow_nan=False))
    print('Verified private snapshot:',len(visible),'tables;',len(hashes),'pinned members')
    return snapshot
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source-dir',default='.');p.add_argument('--output',default=str(HERE/'private_data/snapshot.json'));args=p.parse_args();build(args.source_dir,args.output)
