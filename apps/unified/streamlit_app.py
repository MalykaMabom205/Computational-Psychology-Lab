"""Computational Psychology Lab — unified, aggregate-only portfolio explorer."""
from pathlib import Path
import io,json
import pandas as pd
import numpy as np
import streamlit as st
import altair as alt
from data import load_snapshot

st.set_page_config(page_title="Computational Psychology Lab",page_icon=":material/psychology:",layout="wide",initial_sidebar_state="expanded")
st.markdown("""
<style>
.stApp {background:#f5f7fa;color:#16273b}
[data-testid="stSidebar"] {background:#12253b}
[data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,[data-testid="stSidebar"] p,[data-testid="stSidebar"] label,[data-testid="stSidebar"] span {color:#e2eaf3}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] a {color:#aacae9}
[data-testid="stMetric"]{background:#fff;border:1px solid #d9e3ed;border-radius:10px;padding:14px 16px}
[data-testid="stMetricValue"] {color:#235b85;font-size:1.9rem}
h1,h2,h3{letter-spacing:-.025em;color:#142944}
.block-container {padding-top:2.35rem;max-width:1420px}
[data-testid="stVerticalBlockBorderWrapper"] {background:#fff;border-color:#d9e3ed;border-radius:12px}
.stCaption {color:#526981}
</style>
""",unsafe_allow_html=True)
BLUE='#356f9e'; TEAL='#24877e'; NAVY='#142944'; GRAY='#98a9b9';RED='#b85e52'
TRAITS=dict(zip('OCEAN',['Openness','Conscientiousness','Extraversion','Agreeableness','Neuroticism']))
REPO='https://github.com/MalykaMabom205/Computational-Psychology-Lab'
@st.cache_data
def verified():return load_snapshot()
try:S,D=verified()
except Exception:
    st.error('Source snapshot verification failed. Replace the snapshot with the verified copy.');st.stop()
def read(key):return pd.read_csv(io.StringIO(D['reports/'+key+'.csv']))
def meta(key):return json.loads(D['reports/'+key+'.json'])
def show(d,key):
    st.dataframe(d,hide_index=True,use_container_width=True)
    st.download_button('Download aggregate CSV',d.to_csv(index=False).encode(),file_name=key+'.csv',mime='text/csv',key='dl_'+key)
def ok(d):
    return d[d.status.isin(['ok','reportable'])].copy() if 'status' in d else d.copy()
def chart(c):
    st.altair_chart(c.configure_view(strokeWidth=0).configure_axis(labelColor='#415b70',titleColor=NAVY,gridColor='#e0e6ed'),use_container_width=True)
def bars(d,label,values,title,domain=None,fmt='~g'):
    d=ok(d);g=d.melt(id_vars=[label],value_vars=values,var_name='Metric',value_name='Value').dropna(subset=['Value'])
    if g.empty:st.info('No reportable estimates in this selection.');return
    chart(alt.Chart(g).mark_bar(cornerRadiusEnd=3).encode(x=alt.X('Value:Q',title=title,scale=alt.Scale(domain=domain) if domain else alt.Scale(zero=True),axis=alt.Axis(format=fmt)),y=alt.Y(label+':N',sort=None,title=None,axis=alt.Axis(labelLimit=300)),yOffset='Metric:N',color=alt.Color('Metric:N',legend=alt.Legend(title=None),scale=alt.Scale(range=[BLUE,TEAL,RED,GRAY])),tooltip=[label,'Metric',alt.Tooltip('Value:Q',format='.4f')]).properties(height=max(175,35*len(d))))
def forest(d,label,value='estimate',low='ci_low',high='ci_high',title='Estimate',domain=None,fmt='~g',log=False):
    d=ok(d).dropna(subset=[value,low,high])
    if d.empty:st.info('No reportable estimates in this selection.');return
    scale=alt.Scale(type='log',zero=False) if log else (alt.Scale(domain=domain) if domain else alt.Scale(zero=False))
    base=alt.Chart(d).encode(y=alt.Y(label+':N',sort=None,title=None,axis=alt.Axis(labelLimit=320)))
    rule=base.mark_rule(strokeWidth=2,color=GRAY).encode(x=alt.X(low+':Q',title=title,scale=scale,axis=alt.Axis(format=fmt)),x2=high+':Q')
    dots=base.mark_point(color=BLUE,filled=True,size=90).encode(x=alt.X(value+':Q',title=title,scale=scale,axis=alt.Axis(format=fmt)),tooltip=[label,value,low,high])
    layers=rule+dots
    if log:layers=layers+alt.Chart(pd.DataFrame({'ref':[1]})).mark_rule(color=RED,strokeDash=[4,4]).encode(x=alt.X('ref:Q',scale=scale))
    chart(layers.properties(height=max(160,32*len(d))))
def select(label,options,key):
    return st.selectbox(label,list(options),key=key)
def title(k,subtitle):
    st.title(k);st.caption(subtitle)
    st.divider()
def labeled(d,col='trait'):
    return d.assign(Trait=d[col].map(TRAITS))
def report_link(branch,stage):
    st.markdown(f'[Full research notebook and aggregate results]({REPO}/tree/main/reports/{branch}/{stage})')
pages=['Lab overview','OCEAN | Personality','NHANES | Adult mental health','NSCH | Child mental health','Model validation & fairness','Research library','Methods & roadmap']
with st.sidebar:
    st.markdown('## Computational\nPsychology Lab')
    st.caption('Malyka Mabom · research portfolio')
    page=st.radio('Explore',pages,key='page')
    st.divider()
    st.caption('Three independent studies · aggregate estimates only')
    st.markdown(f'[Public GitHub repository]({REPO})')
    st.caption('Educational research. No clinical screening or individual predictions.')
o=meta('ocean/a02/research_metadata');n=meta('nsch/c03/research_metadata');b=read('nhanes/b03/overall_weighted')
if page=='Lab overview':
    title('Computational Psychology Lab','PERSONALITY PSYCHOMETRICS  /  EPIDEMIOLOGY  /  RESPONSIBLE MACHINE LEARNING')
    st.markdown('An independent research portfolio exploring behavior and mental health through reproducible statistics, SQL and responsible machine learning.')
    cols=st.columns(3)
    with cols[0]:
        with st.container(border=True):
            st.caption('OCEAN · OpenPsychometrics')
            st.metric('Questionnaires',f"{o['a01_counts']['records']:,}")
            st.markdown('**Five-factor personality**\n\nPsychometrics, factor structure, clustering and measurement limitations.')
            st.button('Explore personality',key='go_ocean',on_click=lambda:st.session_state.update(page=pages[1]))
    with cols[1]:
        with st.container(border=True):
            st.caption('NHANES · 2017–2018')
            st.metric('Complete adult PHQ-9',f"{int(b.n.iloc[0]):,}")
            st.markdown('**Depressive symptoms**\n\nSurvey-weighted epidemiology, regression and retrospective model validation.')
            st.button('Explore adult mental health',key='go_nhanes',on_click=lambda:st.session_state.update(page=pages[2]))
    with cols[2]:
        with st.container(border=True):
            st.caption('NSCH · corrected 2023 release')
            st.metric('Children aged 3–17',f"{n['primary_n']:,}")
            st.markdown('**Child mental health**\n\nCaregiver-reported ADHD, depression, anxiety, socioeconomic factors and care access.')
            st.button('Explore child mental health',key='go_nsch',on_click=lambda:st.session_state.update(page=pages[3]))
    st.subheader('Evidence at a glance')
    left,right=st.columns(2)
    with left:
        st.markdown('**NHANES | Adult depressive symptoms**')
        r=b[b.unit=='proportion'].iloc[0];st.metric('PHQ-9 ≥10 (weighted)',f'{r.estimate:.2%}')
        st.caption(f'95% design-based CI {r.ci_low:.2%}–{r.ci_high:.2%}. Screening threshold, not a diagnosis.')
        d=read('nhanes/b03/weighted_severity');bars(d,'severity',['estimate'],'Weighted proportion',[0,1],'.0%')
    with right:
        st.markdown('**NSCH | Current caregiver-reported conditions**')
        d=read('nsch/c03/prevalence').query("domain=='ages_3_17'")
        r=d[d.outcome=='Any current'].iloc[0];st.metric('Any of three (weighted)',f'{r.weighted_pct:.2f}%')
        st.caption('Conditions overlap. Age-eligible valid responses differ by outcome.')
        forest(d,'outcome','weighted_pct',title='Weighted percentage',domain=[0,25])
    st.info('These are different studies, instruments, age domains and years. The dashboard does not pool records or make cross-study prevalence or performance comparisons.')
    c=st.columns(3);c[0].metric('Notebook stages executed','24');c[1].metric('Verified source files',len(D));c[2].metric('Prior dashboard checks','56')
elif page=='OCEAN | Personality':
    title('OCEAN · Personality psychology','OpenPsychometrics | IPIP 50-item Big Five | convenience sample, not representative')
    d=labeled(read('ocean/a02/trait_summary'))
    c=st.columns(3);c[0].metric('Source questionnaires',f"{o['a01_counts']['records']:,}");c[1].metric('Complete questionnaires',f"{o['a01_counts']['complete']:,}");c[2].metric('Traits','5')
    mode=select('Analysis',['Trait distributions','Correlations','Reliability and factors','Clustering and robustness','Subgroup representation'], 'o_mode')
    if mode=='Trait distributions':
        forest(d,'Trait','mean','p05','p95','Mean and 5th–95th sample percentiles',[1,5]);show(d[['Trait','n','mean','sd','median','p05','p95']],'ocean_traits')
        st.caption('Percentiles describe observed score dispersion; they are not confidence intervals. High neuroticism represents lower emotional stability.')
    elif mode=='Correlations':
        a=read('ocean/a03/trait_correlations');metric=select('Correlation method',['pearson_r','spearman_rho'],'o_corr')
        rows=[]
        for r in a.to_dict('records'):
            rows.append({'Trait A':TRAITS[r['trait_a']], 'Trait B':TRAITS[r['trait_b']], 'Correlation':r[metric]})
            if r['trait_a']!=r['trait_b']:rows.append({'Trait A':TRAITS[r['trait_b']], 'Trait B':TRAITS[r['trait_a']], 'Correlation':r[metric]})
        h=pd.DataFrame(rows);chart(alt.Chart(h).mark_rect().encode(x=alt.X('Trait A:N',title=None,axis=alt.Axis(labelAngle=-35)),y=alt.Y('Trait B:N',title=None),color=alt.Color('Correlation:Q',scale=alt.Scale(domain=[-1,1],scheme='redblue')),tooltip=list(h.columns)).properties(height=350));show(a,'ocean_correlations')
    elif mode=='Reliability and factors':
        r=read('ocean/a04/reliability');subset=select('Scoring subset',r.subset.unique(),'o_subset');r=labeled(r[r.subset==subset]);bars(r,'Trait',['alpha','omega_single_factor'],'Internal consistency',[0,1]);show(r,'ocean_reliability');show(read('ocean/a04/factor_model_metrics'),'ocean_factor_models')
        st.caption('Reliability is sample-dependent and does not establish measurement invariance or diagnostic validity.')
    elif mode=='Clustering and robustness':
        h=read('ocean/a05/heldout_metrics');show(h,'ocean_heldout');bars(h.assign(config=h.method+' / k='+h.k.astype(str)),'config',['silhouette'],'Held-out silhouette')
        show(read('ocean/a05/continuous_null_summary'),'ocean_continuous_null');show(read('ocean/a06/feature_ablation'),'ocean_ablation')
        st.warning('Weak cluster separation and continuous-reference comparisons do not support fixed personality types.')
    else:
        a=read('ocean/a06/subgroup_representation');field=select('Grouping variable',a.field.unique(),'o_group');a=a[a.field==field];forest(a,'group','cluster2_share',title='Cluster 2 share (descriptive)',domain=[0,1],fmt='.0%');show(a,'ocean_subgroups')
        st.caption('Subgroup support and suppressed estimates retained. Not a test of personality-type validity or employment suitability.')
    report_link('ocean','a08')
elif page=='NHANES | Adult mental health':
    title('NHANES · Adult depressive symptoms','2017–2018 | adult MEC complete PHQ-9 | survey-weighted estimates')
    r=b[b.unit=='proportion'].iloc[0];c=st.columns(3);c[0].metric('Complete PHQ-9',f'{int(r.n):,}');c[1].metric('Weighted PHQ-9 ≥10',f'{r.estimate:.2%}');c[2].metric('Weighted mean score',f"{b[b.unit=='score'].estimate.iloc[0]:.2f}")
    mode=select('Analysis',['Symptom severity','Subgroup disparities','Adjusted associations','Missing outcome sensitivity','Symptom correlations'],'b_mode')
    if mode=='Symptom severity':
        d=read('nhanes/b03/weighted_severity');forest(d,'severity',title='Weighted proportion',domain=[0,1],fmt='.0%');show(d,'nhanes_severity')
    elif mode=='Subgroup disparities':
        d=read('nhanes/b03/subgroup_screening');group=select('Demographic dimension',d.dimension.unique(),'b_group');d=d[d.dimension==group];forest(d,'group',title='Weighted screening-positive proportion',fmt='.0%');show(d,'nhanes_subgroups')
    elif mode=='Adjusted associations':
        d=read('nhanes/b04/primary_regression');d=d[d.term!='intercept'];forest(d,'term','odds_ratio',title='Adjusted odds ratio (log scale)',log=True);show(d[['term','odds_ratio','ci_low','ci_high','p_holm','holm_reject_005']],'nhanes_regression')
        s=read('nhanes/b04/missing_and_specification_sensitivity');scenario=select('Sensitivity scenario',s.scenario.unique(),'b_scenario');show(s[s.scenario==scenario],'nhanes_regression_sensitivity')
    elif mode=='Missing outcome sensitivity':
        d=read('nhanes/b03/weighted_missing_sensitivity');bars(d,'scenario',['weighted_lower_pct','weighted_upper_pct'],'Weighted percentage (extreme recoding)');show(d,'nhanes_missing')
    else:
        d=read('nhanes/b03/weighted_pearson');h=d.rename(columns={d.columns[0]:'Symptom A'}).melt(id_vars='Symptom A',var_name='Symptom B',value_name='Correlation')
        chart(alt.Chart(h).mark_rect().encode(x=alt.X('Symptom A:N',title=None,axis=alt.Axis(labelAngle=-45)),y=alt.Y('Symptom B:N',title=None),color=alt.Color('Correlation:Q',scale=alt.Scale(domain=[-1,1],scheme='redblue')),tooltip=list(h.columns)).properties(height=390));show(d,'nhanes_symptoms')
    st.caption('Adult PHQ-9 scores reflect reported depressive symptoms, not a diagnosis. WTMEC2YR weights and masked survey design inform the estimates. Associations are cross-sectional.')
    report_link('nhanes','b08')
elif page=='NSCH | Child mental health':
    title('NSCH · Childhood mental health','Corrected 2023 topical release | caregiver-reported current conditions')
    domain=select('Age domain',['ages_3_17','ages_6_17'],'c_domain');d=read('nsch/c03/prevalence').query("domain==@domain")
    cols=st.columns(4)
    for col,r in zip(cols,d.itertuples()):col.metric(r.outcome,f'{r.weighted_pct:.2f}%')
    mode=select('Analysis',['Condition prevalence','Co-occurrence','Healthcare access','Subgroup disparities','Adjusted associations','Missing outcome sensitivity'],'c_mode')
    if mode=='Condition prevalence':
        forest(d,'outcome','weighted_pct',title='Weighted percentage');show(d,'nsch_prevalence')
    elif mode=='Co-occurrence':
        st.caption('Co-occurrence is calculated for ages 3–17 only, regardless of the overview domain.')
        d=read('nsch/c03/cooccurrence');measure=select('Measure',d.measure.unique(),'c_co');d=d[d.measure==measure];forest(d,'group','weighted_pct',title='Weighted percentage');show(d,'nsch_cooccurrence')
    elif mode=='Healthcare access':
        st.caption('Care access estimates refer to the primary ages 3–17 domain.')
        d=read('nsch/c03/healthcare_access');measure=select('Access measure',d.measure.unique(),'c_access');d=d[d.measure==measure];forest(d,'group','weighted_pct',title='Weighted percentage');show(d,'nsch_access')
    elif mode=='Subgroup disparities':
        st.caption('Subgroup estimates refer to ages 3–17.')
        d=read('nsch/c03/subgroup_prevalence');dim=select('Dimension',d.dimension.unique(),'c_dim');out=select('Outcome',d.outcome.unique(),'c_out');d=d[(d.dimension==dim)&(d.outcome==out)];forest(d,'group','weighted_pct',title='Weighted percentage');show(d,'nsch_subgroups')
        st.caption('Low reliability and suppressed rows excluded from graph; original source status retained in table.')
    elif mode=='Adjusted associations':
        st.caption('Primary regression estimates retain their original C04 analytical domain and model specification.')
        d=read('nsch/c04/primary_hypotheses');out=select('Outcome',d.outcome.unique(),'c_reg');d=d[d.outcome==out];forest(d,'term','odds_ratio',title='Adjusted odds ratio (log scale)',log=True);show(d[['term','odds_ratio','ci_low','ci_high','holm_p','bh_q']],'nsch_regression')
        s=read('nsch/c04/sensitivity');s=s[s.outcome==out];term=select('Contrast',s.term.unique(),'c_term');show(s[s.term==term],'nsch_regression_sensitivity')
    else:
        d=read('nsch/c03/missing_sensitivity').query("domain==@domain");bars(d,'outcome',['lower_pct','complete_pct','upper_pct'],'Weighted percentage');show(d,'nsch_missing')
    st.caption('Child weights, crossed survey strata and six poverty implicates retained; extreme assumptions are not confidence intervals. Conditions are overlapping caregiver reports, not clinical diagnoses.')
    report_link('nsch','c08')
elif page=='Model validation & fairness':
    title('Model validation and fairness','Retrospective research only | separate tasks, test sets and thresholds')
    branch=select('Study',['NHANES — PHQ-9 ≥10','NSCH — current ADHD label'],'ml_study')
    nh=branch.startswith('NHANES')
    if nh:
        t=read('nhanes/b05/test_metrics').query("weighting=='survey_weighted'");family='Random forest';rf=t[t.model==family].iloc[0];name='model'
        g=read('nhanes/b06/subgroup_metrics');g=g[g.variant=='B05 full'].rename(columns={'sensitivity':'recall','false_positive_rate':'fpr'})
        shap=read('nhanes/b06/shap_summary');cal=read('nhanes/b05/reliability_bins').query("model=='Random forest'").rename(columns={'mean_predicted':'prediction','observed_fraction':'observed'})
        ab=read('nhanes/b06/ablation_metrics');n_test=925
    else:
        t=read('nsch/c05/test_metrics');t=t[(t.weighting=='weighted')&t.version.isin(['calibrated','constant'])];family='Random forest';rf=t[t.family==family].iloc[0];name='family'
        g=read('nsch/c06/subgroup_metrics');shap=read('nsch/c06/grouped_shap');cal=ok(read('nsch/c05/reliability_bins'));cal=cal[(cal.family==family)&(cal.version=='calibrated')&(cal.weighting=='weighted')].rename(columns={'mean_prediction':'prediction','observed_rate':'observed'})
        ab=read('nsch/c06/feature_ablation');n_test=6789
    c=st.columns(4);c[0].metric('Test n',f'{n_test:,}');c[1].metric('RF ROC-AUC',f'{rf.roc_auc:.3f}');c[2].metric('RF average precision',f'{rf.average_precision:.3f}');c[3].metric('Locked threshold',f'{rf.threshold:.3f}')
    st.warning('Modest discrimination and large subgroup error differences. Research model only: no clinical, employment, insurance or individual decisions.')
    mode=select('View',['Weighted model metrics','Calibration','Subgroup errors','Feature attribution','Feature ablation'],'ml_mode')
    if mode=='Weighted model metrics':
        bars(t,name,['roc_auc','average_precision'],'Weighted metric',[0,1]);show(t,'ml_metrics')
    elif mode=='Calibration':
        maxv=max(.1,float(cal[['prediction','observed']].max().max())*1.1)
        ref=alt.Chart(pd.DataFrame({'prediction':[0,maxv],'observed':[0,maxv]})).mark_line(color=GRAY,strokeDash=[5,4]).encode(x='prediction:Q',y='observed:Q')
        dots=alt.Chart(cal).mark_point(filled=True,color=BLUE,size=95).encode(x=alt.X('prediction:Q',title='Mean predicted probability',scale=alt.Scale(domain=[0,maxv])),y=alt.Y('observed:Q',title='Observed label rate',scale=alt.Scale(domain=[0,maxv])),tooltip=['prediction','observed','n'])
        chart((ref+dots).properties(height=350));show(cal,'ml_calibration')
    elif mode=='Subgroup errors':
        dim=select('Demographic dimension',g.dimension.unique(),'ml_dim');g=g[g.dimension==dim];bars(g,'group',['recall','fpr'],'Weighted rate',[0,1],'.0%');show(g,'ml_subgroups')
        st.caption('Suppressed estimates remain blank. Group differences reflect labels, sample and model; they do not establish biological or causal differences.')
    elif mode=='Feature attribution':
        bars(shap,'feature',['weighted_mean_abs_shap'],'Mean absolute model attribution');show(shap,'ml_shap')
        st.caption('Attribution scales and SHAP definitions differ by study. Not causal effects.')
    else:
        if nh:
            policy=select('Threshold policy',ab.threshold_policy.unique(),'ml_policy');ab=ab[ab.threshold_policy==policy]
        show(ab,'ml_ablation');st.caption('Ablation changes feature availability and/or threshold. Smaller gaps alone do not establish fairness.')
elif page=='Research library':
    title('Research library','Three independent technical reports and their provenance')
    choice=select('Research report',['OCEAN (A08)','NHANES (B08)','NSCH (C08)'],'report_choice')
    key={'OCEAN (A08)':'reports/ocean/a08/A08_OCEAN_Research_Report.md','NHANES (B08)':'reports/nhanes/b08/B08_NHANES_Research_Report.md','NSCH (C08)':'reports/nsch/c08/C08_NSCH_Research_Report.md'}[choice]
    p=str(Path(key).parent/'research_provenance.json')
    st.download_button('Download research report (Markdown)',D[key].encode(),file_name=Path(key).name,mime='text/markdown')
    st.download_button('Download provenance JSON',D[p].encode(),file_name=choice.split()[0]+'_provenance.json',mime='application/json')
    st.markdown(f'[View full report on GitHub]({REPO}/blob/main/{key})')
    with st.expander('Read report',expanded=True):st.markdown(D[key])
else:
    title('Methods, provenance and roadmap','Scope of evidence and future datasets')
    st.markdown('**Research design** · OCEAN is an online convenience sample; NHANES and NSCH use distinct complex survey designs and different instruments. Never join people across studies, pool prevalence, infer causality, or equate trait scores with diagnosis.')
    st.markdown('**Publication governance** · Aggregate displays only; no individual inputs, identifiers, microdata, model artifacts or private faculty research. Suppressed rows remain blank. Research and education only.')
    c=st.columns(3);c[0].metric('Pinned aggregate sources',len(D));c[1].metric('C08 Colab checks','4/4');c[2].metric('Original app checks','56')
    st.caption('Pinned source commit: '+S['source_commit'])
    manifest=pd.DataFrame([{k:a[k] for k in ['path','git_blob_sha']} for a in S['artifacts']]);show(manifest,'source_manifest')
    st.subheader('Access-gated research expansion')
    st.table(pd.DataFrame([['ADHD-200','Neuroimaging and phenotypes','Review research use terms; site-disjoint design'],['ABCD','Longitudinal cognition and development','Controlled access approval and secure environment'],['MIMIC-IV','Hospital readmission and clinical outcomes','Credentialing, training and DUA; separate healthcare branch']],columns=['Dataset','Research question','Access and governance']))
    st.markdown(f'[Project roadmap]({REPO}/blob/main/ROADMAP.md) · [OCEAN source](https://openpsychometrics.org/_rawdata/) · [NHANES source](https://wwwn.cdc.gov/nchs/nhanes/) · [NSCH source](https://www.census.gov/programs-surveys/nsch/data/datasets.html)')
st.divider();st.caption('Malyka Mabom · Computational Psychology Lab · Independent research portfolio · Not a clinical tool')
