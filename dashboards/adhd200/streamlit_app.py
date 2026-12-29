"""ADHD-200 aggregate research explorer; no individual prediction or upload."""
import os, json, hashlib
from pathlib import Path
import pandas as pd
import streamlit as st
HERE=Path(__file__).resolve().parent
PAGES={
    'Research overview':'Cohort flow, source-label composition, archive provenance and acquisition audit.',
    'Data quality & integration':'Source-field availability, missingness and institution-held-out split governance.',
    'Neuroimaging quality':'MRIQC technical measures from a deterministic capped subset; no brain anatomy or connectivity inference.',
    'Statistical inference':'Site-adjusted logistic odds ratios, model-based intervals and exploratory sensitivity estimates.',
    'Cross-site machine learning':'Nested institution-held-out model comparison, calibration and weak generalization.',
    'Explainability & fairness':'Exact finite-background Shapley, within-site permutation, subgroup errors and ablation.',
    'Research governance':'Data use, provenance, aggregate-only controls, limitations and reproducibility.'
}
st.set_page_config(page_title='ADHD-200 | Computational Psychology Lab',page_icon='🧠',layout='wide')
st.sidebar.title('Computational Psychology Lab')
st.sidebar.caption('ADHD-200 · Malyka Mabom')
page=st.sidebar.radio('Research section',list(PAGES),key='page')
st.title(page)
st.caption(PAGES[page])
# Fail closed: no public upload or remote acquisition; local private opt-in only.
private=os.environ.get('ADHD200_PRIVATE_DATA')=='1'
if not private:
    st.info('Methodology-only mode. Private ADHD-200 estimates are not included in this public code repository.')
    st.markdown('### Research workflow')
    for section,desc in PAGES.items():
        st.markdown(f'**{section}** — {desc}')
    st.markdown('[Official source and terms](https://fcon_1000.projects.nitrc.org/indi/adhd200/) · [Project notebooks](https://github.com/MalykaMabom205/Computational-Psychology-Lab/tree/main/notebooks/adhd200)')
    st.stop()
path=HERE/'private_data/snapshot.json'
try:
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=(HERE/'snapshot.sha256').read_text().strip(): raise ValueError('Snapshot hash mismatch')
    snap=json.loads(raw)
    if snap['format']!='adhd200-d07-private-v1': raise ValueError('Snapshot schema mismatch')
except (OSError,ValueError,KeyError):
    st.error('Private snapshot missing or invalid. Rebuild locally using prepare_data.py and the verified archives.')
    st.stop()
st.warning('Private aggregate research view · non-commercial educational use only · no diagnosis, prediction for individuals, or public redistribution.')
m=snap['metadata']
def table(key): return pd.DataFrame(snap['tables'][key])
def show(df): st.dataframe(df,hide_index=True,width='stretch')
def bar(df,index,cols):
    st.bar_chart(df.set_index(index)[cols],horizontal=True)
def metric(label,value): st.metric(label,value)
if page=='Research overview':
    a=m['D01']; b=m['D02']; c=m['D03']
    cols=st.columns(4)
    for col,label,value in zip(cols,['Retained phenotypes','Known labels','Institutions','MRI inventory IDs'],[a['retained_rows'],b['known_binary_outcomes'],c['institutions'],a['inventory_subjects']]):
        col.metric(label,f'{value:,}')
    st.subheader('Source-coded diagnostic subgroups')
    sub=table('D03/subgroup_summary');bar(sub.dropna(subset=['n']),'dx_group',['n']);show(sub)
    st.caption('Observational convenience sample. Unknown labels remain unknown; these are not population prevalence estimates.')
    st.subheader('MRI inventory by protocol folder')
    inv=table('D01/imaging_inventory');bar(inv,'site',['t1w_files','bold_files']);show(inv.drop(columns=['listing_sha256']))
elif page=='Data quality & integration':
    st.subheader('Missingness: structural absence vs coded missing')
    v=table('D03/missingness_cohort');bar(v.dropna(subset=['present_pct']),'field',['structural_absent_pct','coded_missing_pct','present_pct']);show(v)
    st.caption('Blank values represent suppressed rates; no attempt is made to reconstruct them.')
    st.subheader('Feature contract')
    show(table('D02/feature_governance'))
    st.subheader('Group-disjoint split plan')
    f=table('D02/fold_design');mode=st.selectbox('Fold design',f.design.unique(),key='design');show(f[f.design.eq(mode)])
    st.caption('Institution and participant identifiers are design keys, not predictors; symptoms and medication are excluded.')
elif page=='Neuroimaging quality':
    c=m['D03']['mriqc']; cols=st.columns(3)
    for col,label,value in zip(cols,['Matched participants','Selected participants','Validated measures'],[c['matched_unique_participants'],c['selected_unique_participants'],len(c['metric_valid_counts'])]):col.metric(label,value)
    q=table('D03/mriqc_summary');measure=st.selectbox('MRIQC measure',q.metric.unique(),key='mri_measure')
    r=q[q.metric.eq(measure)];st.bar_chart(r.dropna(subset=['median']).set_index('institution')[['median']],horizontal=True);show(r)
    st.caption('Median, Q1 and Q3 in source measure units; capped convenience sample selected without diagnosis. Technical quality and protocol measures, not brain biomarkers.')
    show(table('D03/mriqc_coverage'))
elif page=='Statistical inference':
    st.subheader('Primary institution-adjusted associations')
    q=table('D04/primary_hypotheses')
    st.vega_lite_chart(q,{'layer':[{'mark':{'type':'rule','color':'#6b91ab','strokeWidth':3},'encoding':{'y':{'field':'term','type':'nominal'},'x':{'field':'lower95','type':'quantitative','scale':{'type':'log'},'title':'Odds ratio (log scale)'},'x2':{'field':'upper95'}}},{'mark':{'type':'point','filled':True,'size':100,'color':'#315b7c'},'encoding':{'y':{'field':'term','type':'nominal'},'x':{'field':'odds_ratio','type':'quantitative','scale':{'type':'log'}}}},{'mark':{'type':'rule','color':'gray','strokeDash':[4,3]},'encoding':{'x':{'datum':1,'type':'quantitative','scale':{'type':'log'}}}}]},width='stretch')
    show(q[['term','odds_ratio','lower95','upper95','p_holm','n','institutions']])
    st.caption('Conditional source-label odds ratios, model-based intervals assuming conditional independence; Holm correction for two primary tests. No causal or population inference.')
    s=table('D04/sensitivity_estimates');term=st.selectbox('Sensitivity contrast',s.term.unique(),key='contrast');show(s[s.term.eq(term)])
    st.subheader('Cohort eligibility');show(table('D04/cohort_flow'))
elif page=='Cross-site machine learning':
    p=table('D05/pooled_metrics'); scenario=st.selectbox('Evaluation cohort',p.scenario.unique(),key='scenario')
    metricname=st.selectbox('Pooled metric',['roc_auc','average_precision','balanced_accuracy','brier','log_loss'],key='ml_metric')
    q=p[p.scenario.eq(scenario)];bar(q,'model',[metricname]);show(q)
    st.caption('Pooled metrics compare scores across distinct held-out models; within-site averages are a different estimand. Lower Brier and log loss are better.')
    x=table('D05/macro_site_metrics');show(x[x.scenario.eq(scenario)&x.metric.eq(metricname)])
    st.subheader('Primary-cohort calibration')
    cal=table('D05/calibration_bins');model=st.selectbox('Calibration model',cal.model.unique(),key='cal_model')
    show(cal[cal.model.eq(model)])
    st.caption('Only supported calibration bins are shown. Calibration did not guarantee transfer across institutions.')
elif page=='Explainability & fairness':
    q=table('D06/shap_summary');model=st.selectbox('Audited model',q.model.unique(),key='xai_model')
    bar(q[q.model.eq(model)],'feature',['pooled_mean_abs_shap'])
    st.caption('Exact finite-training-background interventional Shapley on probability scale; not causal.')
    perm=table('D06/permutation_summary');show(perm[perm.model.eq(model)])
    st.subheader('Subgroup metrics')
    z=table('D06/subgroup_metrics');dim=st.selectbox('Subgroup dimension',z.dimension.unique(),key='fair_dim')
    r=z[z.model.eq(model)&z.dimension.eq(dim)];show(r)
    supported=r[r.status.eq('supported')];st.caption(f'{len(supported)} supported rows; {len(r)-len(supported)} suppressed.')
    if len(supported):bar(supported,'group',['tpr','fpr'])
    else:st.info('No groups meet the minimum support.')
    st.caption('Source-recorded sex is not gender identity; sensitivity and false-positive rates refer to recorded labels. No fairness certification or diagnostic use.')
    st.subheader('Same-cohort feature ablation');show(table('D06/ablation_metrics'))
elif page=='Research governance':
    st.subheader('Verified lineage')
    show(pd.DataFrame([{'stage':k,'source':v.get('source',v.get('dataset'))} for k,v in m.items()]))
    st.json(snap['checks'])
    st.markdown('''**Access constraints:** research terms and disclosure review required before public release. Never upload the private snapshot to a public host. No participant records, scan contents, individual scores, model binaries, or faculty research materials. No linkage across datasets.
    
**Scientific limits:** non-probability multisite sample, heterogeneous instruments and acquisition protocols, few institutions, sparse classes and weak demographic-only classification; no external clinical validation or causal inference.

[Official ADHD-200 source](https://fcon_1000.projects.nitrc.org/indi/adhd200/) · [Project source notebooks](https://github.com/MalykaMabom205/Computational-Psychology-Lab/tree/main/notebooks/adhd200)''')
