from pathlib import Path
import io,json
import streamlit as st
import pandas as pd
import altair as alt
from data import load_snapshot
st.set_page_config(page_title='NSCH | Computational Psychology Lab',page_icon='📊',layout='wide')
st.markdown("""<style>
.stApp {background:#f4f7fb;color:#14263c}
[data-testid="stSidebar"] {background:#10243b;color:#e4edf8}
[data-testid="stSidebar"] p,[data-testid="stSidebar"] label,[data-testid="stSidebar"] span {color:#e4edf8}
[data-testid="stSidebar"] h2 {color:#f8fafc}
[data-testid="stMetric"] {background:#fff;border:1px solid #d9e2ec;border-radius:10px;padding:15px 18px}
[data-testid="stMetricValue"] {color:#164f7e;font-weight:650}
.block-container {padding-top:2rem;max-width:1380px}
h1,h2,h3 {letter-spacing:-.025em;color:#14263c}
</style>""",unsafe_allow_html=True)
@st.cache_data
def snapshot():return load_snapshot()
try:data,verification=snapshot()
except Exception:
    st.error('Aggregate snapshot integrity check failed. Replace the package with a verified copy.');st.stop()
def csv(stage,name):return pd.read_csv(io.StringIO(data[f'reports/nsch/{stage}/{name}.csv']))
def meta(stage):return json.loads(data[f'reports/nsch/{stage}/research_metadata.json'])
m1,m2,m3,m4,m5,m6=[meta(f'c0{i}') for i in range(1,7)]
pages=['Overview','Prevalence & co-occurrence','Disparities & access','Regression & sensitivity','Model validation','Explainability & fairness','Methods & provenance']
with st.sidebar:
    st.header('Computational\nPsychology Lab')
    st.caption('NSCH · 2023 topical survey')
    page=st.radio('Research sections',pages,key='page')
    st.divider()
    st.caption('Malyka Mabom | Independent portfolio\n\nAggregate data only. No individual screening.')
st.title(page)
st.caption('National Survey of Children’s Health · 2023 corrected public-use release · independent research portfolio')
st.warning('Research and education only. Caregiver-reported outcomes are not clinical diagnoses. Do not use the retrospective model to screen or make decisions about children.')
BLUE='#286c9f'; TEAL='#1e817e'; GRAY='#7a8ca4';RED='#be6053'
def chart(c):st.altair_chart(c.configure_view(strokeWidth=0).configure_axis(labelColor='#40556e',titleColor='#233a54',gridColor='#e0e7ef'),use_container_width=True)
def show_table(d,filename,cols=None):
    d=d[cols].copy() if cols else d.copy()
    st.dataframe(d,hide_index=True,use_container_width=True)
    st.download_button('Download displayed aggregate CSV',d.to_csv(index=False).encode(),file_name=filename+'.csv',mime='text/csv',key='dl_'+filename)
def supported(d):
    return d[d.status=='ok'].copy() if 'status' in d else d.copy()
def forest(d,label,value='weighted_pct',low='ci_low',high='ci_high',axis='Weighted percentage',log=False):
    d=supported(d).dropna(subset=[value,low,high])
    if d.empty:st.info('No estimates with sufficient statistical support for this selection.');return
    base=alt.Chart(d).encode(y=alt.Y(label+':N',sort=None,title=None,axis=alt.Axis(labelLimit=300)))
    scale=alt.Scale(type='log',zero=False) if log else alt.Scale(zero=False)
    points=base.mark_point(filled=True,size=95,color=BLUE).encode(x=alt.X(value+':Q',title=axis,scale=scale),tooltip=[label,value,low,high])
    rules=base.mark_rule(color=GRAY,strokeWidth=2).encode(x=alt.X(low+':Q',scale=scale,title=axis),x2=high+':Q')
    layers=rules+points
    if log:layers=layers+alt.Chart(pd.DataFrame({'ref':[1]})).mark_rule(color=RED,strokeDash=[4,4]).encode(x=alt.X('ref:Q',scale=scale))
    chart(layers.properties(height=max(170,32*len(d))))
def bars(d,label,metrics,axis,format=None,domain=None):
    if d.empty:st.info('No estimates for this selection.');return
    g=d.melt(id_vars=[label],value_vars=metrics,var_name='metric',value_name='value').dropna(subset=['value'])
    scale=alt.Scale(domain=domain) if domain else alt.Scale(zero=True)
    chart(alt.Chart(g).mark_bar(cornerRadiusEnd=3).encode(x=alt.X('value:Q',title=axis,scale=scale,axis=alt.Axis(format=format or "~g")),y=alt.Y(label+':N',sort=None,title=None,axis=alt.Axis(labelLimit=300)),yOffset='metric:N',color=alt.Color('metric:N',scale=alt.Scale(range=[BLUE,TEAL,RED,GRAY]),legend=alt.Legend(title=None)),tooltip=[label,'metric',alt.Tooltip('value:Q',format=format or '.4f')]).properties(height=max(200,40*len(d))))
def calibration(d,group='family'):
    d=supported(d).dropna(subset=['mean_prediction','observed_rate'])
    if d.empty:st.info('No bins with adequate support.');return
    bound=max(.1,float(d[['mean_prediction','observed_rate']].max().max())*1.1)
    ref=alt.Chart(pd.DataFrame({'x':[0,bound],'y':[0,bound]})).mark_line(color=GRAY,strokeDash=[5,4]).encode(x='x:Q',y='y:Q')
    pts=alt.Chart(d).mark_line(point=True).encode(x=alt.X('mean_prediction:Q',title='Mean predicted probability',scale=alt.Scale(domain=[0,bound])),y=alt.Y('observed_rate:Q',title='Observed label rate',scale=alt.Scale(domain=[0,bound])),color=group+':N',tooltip=[group,'mean_prediction','observed_rate'])
    chart((ref+pts).properties(height=340))
if page=='Overview':
    c=st.columns(4);c[0].metric('Survey records',f"{m1['full_rows']:,}");c[1].metric('Age 3–17 domain',f"{m3['primary_n']:,}");c[2].metric('Survey strata',m3['strata']);c[3].metric('Poverty implicates',m3['mi_implicates'])
    st.subheader('Current condition prevalence')
    d=csv('c03','prevalence').query("domain=='ages_3_17'")
    for col,r in zip(st.columns(4),d.itertuples()):col.metric(r.outcome,f'{r.weighted_pct:.2f}%',help='Valid caregiver responses; survey-weighted estimate')
    forest(d,'outcome')
    st.caption('95% design-based intervals. Conditions overlap; “Any current” is not the sum. Age eligibility and known-response denominators differ by outcome.')
    st.subheader('Evidence overview')
    left,right=st.columns(2)
    with left:
        st.markdown('**Epidemiology**\n\nWeighted prevalence, co-occurrence, access, six pooled poverty implicates, and adjusted odds ratios.')
        st.markdown('**Data lineage**\n\nC01 audit → C02 harmonization → C03 EDA → C04 inference → C05 validation → C06 fairness.')
    with right:
        st.metric('Validation-selected random forest ROC-AUC',f"{m5['test_weighted_roc_auc']:.3f}")
        st.markdown('**Model limitation**\n\nModest discrimination, large subgroup error disparities; no deployment or child-level score.')
elif page=='Prevalence & co-occurrence':
    d=csv('c03','prevalence');domain=st.selectbox('Age domain',['ages_3_17','ages_6_17'],format_func=lambda x:'Ages 3–17' if x=='ages_3_17' else 'Ages 6–17',key='domain')
    d=d[d.domain==domain];forest(d,'outcome')
    show_table(d,'prevalence',['outcome','status','n','weighted_pct','ci_low','ci_high','unweighted_pct'])
    st.subheader('Missing-outcome sensitivity')
    s=csv('c03','missing_sensitivity');s=s[s.domain==domain]
    bars(s,'outcome',['lower_pct','complete_pct','upper_pct'],'Weighted percentage')
    st.caption('Extreme recoding unknowns to negative or positive supplies sensitivity ranges, not confidence intervals.')
    st.subheader('Co-occurrence (ages 3–17)')
    co=csv('c03','cooccurrence');measure=st.selectbox('Co-occurrence measure',co.measure.unique(),key='co_measure')
    co=co[co.measure==measure];forest(co,'group');show_table(co,'cooccurrence',['group','status','n','weighted_pct','ci_low','ci_high'])
    st.caption('Joint and conditional prevalence use pairwise-known responses; condition count uses all-three-known.')
elif page=='Disparities & access':
    d=csv('c03','subgroup_prevalence');dim=st.selectbox('Demographic dimension',d.dimension.unique(),key='epi_dim');outcome=st.selectbox('Outcome',d.outcome.unique(),key='epi_outcome')
    d=d[(d.dimension==dim)&(d.outcome==outcome)];forest(d,'group');show_table(d,'demographic_prevalence',['group','status','n','weighted_pct','ci_low','ci_high'])
    st.caption('Low-reliability or suppressed rows excluded from charts; all source statuses retained in tables. Descriptive, not causal.')
    st.subheader('Family poverty level')
    p=csv('c03','poverty_pooled');p=p[p.outcome==outcome];forest(p,'group');show_table(p,'pooled_poverty',['group','status','n','weighted_pct','ci_low','ci_high','m'])
    st.caption('Six poverty implicates combined using Rubin pooling. The reported n is a minimum across implicates, not pooled individuals.')
    st.subheader('Healthcare access')
    a=csv('c03','healthcare_access');measure=st.selectbox('Access measure',a.measure.unique(),key='access_measure');a=a[a.measure==measure]
    forest(a,'group');show_table(a,'access',['group','status','n','weighted_pct','ci_low','ci_high'])
    st.caption('Mental-health unmet need among all valid responses and among those reporting receipt or need have different denominators. Groups overlap; not treatment effects.')
elif page=='Regression & sensitivity':
    d=csv('c04','primary_hypotheses');out=st.selectbox('Condition',d.outcome.unique(),key='reg_outcome');q=d[d.outcome==out]
    forest(q,'term','odds_ratio','ci_low','ci_high','Adjusted odds ratio (log scale)',True)
    show_table(q,'primary_hypotheses',['term','odds_ratio','ci_low','ci_high','holm_p','bh_q','holm_reject_0_05'])
    st.caption('Nine primary contrasts: Holm family-wise correction and BH FDR; nominal 95% CIs. Cross-sectional adjusted odds, not causal risks.')
    st.subheader('Crude vs adjusted poverty associations')
    c=csv('c04','confounding_comparison').query("outcome==@out")
    bars(c,'term',['odds_ratio_crude','odds_ratio_adjusted'],'Odds ratio')
    st.caption('Odds ratios are noncollapsible; differences are not evidence of confounding by themselves.')
    st.subheader('Missingness and alternative domains')
    s=csv('c04','sensitivity').query("outcome==@out");term=st.selectbox('Contrast',s.term.unique(),key='reg_term');s=s[s.term==term]
    forest(s,'scenario','odds_ratio','ci_low','ci_high','Adjusted odds ratio (log scale)',True)
    show_table(s,'regression_sensitivity',['scenario','term','odds_ratio','ci_low','ci_high','primary_or'])
    st.subheader('Exploratory associations')
    e=csv('c04','exploratory_associations');e['label']=e.term+' → '+e.outcome
    forest(e,'label','odds_ratio','ci_low','ci_high','Adjusted association (log scale)',True)
    st.caption('Arrow labels identify model response, not causation. Four exploratory contrasts with separate BH correction.')
    show_table(e,'exploratory_associations',['label','odds_ratio','ci_low','ci_high','exploratory_bh_q'])
elif page=='Model validation':
    st.info('Target: existing caregiver-reported ADHD only. Validation-selected random forest; same-cycle held-out evaluation, not prospective screening.')
    c=st.columns(3);c[0].metric('Known outcomes',f"{m5['eligible_known_adhd_n']:,}");c[1].metric('Test partition',f"{m6['test_n']:,}");c[2].metric('Locked research threshold',f"{m6['threshold']:.3f}")
    weighting=st.radio('Evaluation weighting',['weighted','unweighted'],horizontal=True,key='weighting')
    d=csv('c05','test_metrics');d=d[(d.weighting==weighting)&d.version.isin(['calibrated','constant'])]
    bars(d,'family',['roc_auc','average_precision'],'Discrimination score',domain=[0,1])
    show_table(d,'model_comparison',['family','version','selection_winner','roc_auc','average_precision','brier','precision','recall','balanced_accuracy','ece'])
    st.subheader('Calibration')
    r=csv('c05','reliability_bins');r=r[(r.weighting==weighting)&(r.version=='calibrated')]
    calibration(r);st.caption('Adequate-support bins only. The ideal diagonal represents calibration, not discrimination.')
    show_table(r,'calibration_bins',['family','bin_low','bin_high','status','n','mean_prediction','observed_rate'])
    st.subheader('Household-disjoint split audit')
    show_table(csv('c05','split_audit'),'split_audit')
elif page=='Explainability & fairness':
    st.error('The locked model has large subgroup differences. It is not fit for clinical or individual decisions.')
    left,right=st.columns(2)
    with left:
        st.subheader('Grouped Shapley attribution')
        s=csv('c06','grouped_shap');bars(s,'feature',['weighted_mean_abs_shap'],'Mean absolute probability contribution',format='.3f')
        st.caption('Exact finite background game: 16 coalitions, 512 test observations, 40 training draws; not causal attribution.')
    with right:
        st.subheader('Permutation importance')
        p=csv('c06','permutation_importance');bars(p,'feature',['ap_drop_mean'],'Mean weighted AP drop',format='.3f')
        st.caption('15 shuffles; feature dependence and correlated proxies can change importance.')
    st.subheader('Subgroup errors and calibration')
    d=csv('c06','subgroup_metrics');dim=st.selectbox('Fairness dimension',d.dimension.unique(),key='fair_dim');d=d[d.dimension==dim]
    metric=st.selectbox('Error view',['Recall and false-positive rate','Precision and recall','Calibration gap'],key='fair_metric')
    fields={'Recall and false-positive rate':['recall','fpr'],'Precision and recall':['precision','recall'],'Calibration gap':['calibration_gap']}[metric]
    bars(supported(d),'group',fields,'Weighted rate',format='.0%',domain=[0,1] if len(fields)>1 else None)
    show_table(d,'fairness_subgroups',['group','status','n','recall','fpr','precision','roc_auc','average_precision','calibration_gap','ece'])
    st.caption('A common threshold is used; unknown and low-support subgroups are retained as suppressed. Calibration gap = mean probability minus observed rate.')
    if supported(d).empty:st.info('No supported groups for calibration.')
    else:
        group=st.selectbox('Calibration subgroup',supported(d).group.unique(),key='fair_group')
        r=csv('c06','subgroup_calibration');r=r[(r.dimension==dim)&(r.group==group)];calibration(r,'group')
    gap=csv('c06','subgroup_gaps');gap=gap[gap.dimension==dim];st.subheader('Reference-group differences');show_table(gap,'subgroup_gaps',['group','reference','metric','difference','low','high','replicates'])
    st.caption('150 paired conditional test resamples, not full design-based confidence intervals; no fairness certification.')
    st.subheader('Ablation and proxy sensitivity')
    a=csv('c06','feature_ablation');bars(a,'variant',['roc_auc','average_precision'],'Weighted discrimination',domain=[0,1]);show_table(a,'feature_ablation',['variant','roc_auc','average_precision','brier','female_minus_male_recall','female_minus_male_fpr'])
else:
    st.subheader('Study design and data governance')
    st.markdown('''- **Source:** corrected 2023 NSCH topical public-use survey, one selected child per household.
- **Epidemiology:** FWC child weights, 102 crossed state × stratum groups, HHID PSU, design-based Taylor linearization.
- **Missingness:** unknown outcomes excluded from primary denominators; extreme recoding sensitivity. Six federal poverty implicates pooled for descriptive and regression inference.
- **Regression:** adjusted associations, nominal intervals and explicit multiplicity corrections; custom implementation not externally benchmarked to dedicated survey software.
- **ML:** four household-disjoint partitions, training-only transforms, fixed validation selection and independent calibration. Conditional resampling is not national survey inference.
- **Ethics:** nonclinical, retrospective, caregiver-reported data. Reporting/access bias, structural inequities, no causal demographic claims. No individual profiles, records, model files or private faculty research.''')
    st.subheader('Verified sources')
    st.metric('Aggregate Git blobs verified',verification['aggregate_git_blobs_verified'])
    st.caption('All 16 C06 saved Colab code cells verified; original code matched. Snapshot is immutable and offline, not a live repository query.')
    st.markdown('[Census 2023 data release](https://www.census.gov/programs-surveys/nsch/data/datasets/nsch2023.html) · [Methodology](https://www2.census.gov/programs-surveys/nsch/technical-documentation/methodology/2023-NSCH-Methodology-Report.pdf) · [Multiple imputation guide](https://www2.census.gov/programs-surveys/nsch/technical-documentation/methodology/NSCH-Analysis-with-Imputed-Data-Guide.pdf)')
    q=csv('c02','outcome_audit');show_table(q,'outcome_audit',['domain','condition','domain_n','known_n','current_n','unknown_n'])
    st.subheader('Snapshot manifest')
    s=json.loads((Path(__file__).parent/'aggregate_snapshot.json').read_text());manifest=pd.DataFrame([{'path':a['path'],'git_blob_sha':a['git_blob_sha']} for a in s['artifacts']]);show_table(manifest,'source_manifest')
st.divider()
st.caption('NSCH C07 · Aggregate research explorer · Not a clinical or decision-support product.')
