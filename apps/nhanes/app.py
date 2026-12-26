from pathlib import Path
import io, json, hashlib
import pandas as pd
import altair as alt
import streamlit as st

BASE = Path(__file__).resolve().parent
st.set_page_config(page_title="Computational Psychology Lab", page_icon="📊", layout="wide")
st.markdown("""<style>
[data-testid="stSidebar"] {background:#101c30;}
[data-testid="stSidebar"] * {color:#f1f5f9;}
[data-testid="stMetric"] {border:1px solid #8aa3bc55;border-radius:12px;padding:13px;}
h1,h2,h3 {letter-spacing:-.025em;}
</style>""",unsafe_allow_html=True)

@st.cache_data
def load_snapshot():
    data=json.loads((BASE/"aggregate_snapshot.json").read_text())
    for k,v in data.items():
        b=v["content"].encode("utf-8")
        assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==v["sha"],f"Snapshot integrity failure: {k}"
        assert v["path"]=="reports/nhanes/"+k
    return data

snap=load_snapshot()
def read(key):
    assert key in snap and key.endswith(".csv")
    df=pd.read_csv(io.StringIO(snap[key]["content"]))
    assert len(df)<=150 and not any(str(c).upper() in {"SEQN","RESPONDENT_ID","PATIENT_ID"} for c in df.columns)
    if "status" in df:
        bad=df[df.status.str.startswith("suppressed",na=False)]
        if len(bad):
            cols=[c for c in df.select_dtypes("number") if c not in ["df"]]
            assert bad[cols].isna().all().all(),"Unexpected values in suppressed rows"
    return df

def table(df, key=None):
    st.dataframe(df,hide_index=True,use_container_width=True)
    if key:
        st.download_button("Download displayed aggregate CSV",df.to_csv(index=False).encode(),file_name=key+".csv",mime="text/csv",key="download_"+key)
def bar(df, x, y, title, color=None, percent=False):
    enc={"x":alt.X(x+":Q",title=title,axis=alt.Axis(format=".0%" if percent else "~g")),
         "y":alt.Y(y+":N",sort="-x",title=None), "tooltip":[y,x]}
    if color: enc["color"]=alt.Color(color+":N",scale=alt.Scale(scheme="tableau10"),title=None)
    else: enc["color"]=alt.value("#467ba9")
    chart=alt.Chart(df).mark_bar(cornerRadiusEnd=3).encode(**enc).properties(height=max(200,31*len(df)))
    st.altair_chart(chart,use_container_width=True)

def intervals(df, label, val, low, high, title, log=False):
    sc=alt.Scale(type="log",zero=False) if log else alt.Scale(zero=False)
    base=alt.Chart(df).encode(y=alt.Y(label+":N",sort=None,title=None))
    line=base.mark_rule(color="#7596b4",strokeWidth=2).encode(x=alt.X(low+":Q",title=title,scale=sc),x2=high+":Q")
    pts=base.mark_point(color="#285b8b",filled=True,size=80).encode(x=alt.X(val+":Q",scale=sc),tooltip=[label,val,low,high])
    chart=line+pts
    if log: chart+=alt.Chart(pd.DataFrame({"ref":[1]})).mark_rule(strokeDash=[4,4],color="#888").encode(x="ref:Q")
    st.altair_chart(chart.properties(height=max(220,34*len(df))),use_container_width=True)

PAGES=["Overview","Epidemiology","Statistical associations","Model validation","Explainability","Fairness & errors","Methods & provenance"]
with st.sidebar:
    st.header("Computational Psychology Lab")
    st.caption("Malyka Mabom · NHANES 2017–2018")
    page=st.radio("Research sections",PAGES,key="section")
    st.divider()
    st.caption("Aggregate research results only. No individual assessment or clinical recommendations.")
st.title(page)
st.caption("NHANES 2017–2018 · Independent computational psychology portfolio · B01–B06 evidence")
st.info("PHQ-9 ≥10 is a positive symptom screen, not a diagnosis. Results are cross-sectional and exploratory. Model estimates are internal, not nationally representative or clinically validated.")
if page=="Overview":
    overall=read("b03/overall_weighted.csv"); prevalence=overall.iloc[0]; mean=overall.iloc[1]
    models=read("b05/test_metrics.csv"); rf=models[(models.model=="Random forest")&(models.weighting=="survey_weighted")].iloc[0]
    c=st.columns(4)
    c[0].metric("Adult MEC records","5,533");c[1].metric("Complete PHQ-9",f"{int(prevalence.n):,}")
    c[2].metric("Weighted screen positive",f"{prevalence.estimate:.2%}")
    c[3].metric("Selected model AP",f"{rf.average_precision:.3f}")
    st.caption(f"Weighted screening estimate: approximate 95% CI {prevalence.ci_low:.2%}–{prevalence.ci_high:.2%}, conditional on complete outcomes. ML test partition: 925 adults, five survey PSUs.")
    a,b=st.columns(2)
    with a:
        st.subheader("PHQ-9 severity")
        sev=read("b03/weighted_severity.csv");bar(sev,"estimate","severity","Weighted fraction",percent=True)
    with b:
        st.subheader("Key findings and limitations")
        st.markdown("**Socioeconomic association:** lower poverty-income ratio was associated with higher screening-positive odds after adjustment.\n\n**Model:** modest discrimination; weighted Random Forest recall 32.81%, with substantial differences in subgroup errors.\n\n**Implication:** use this as an educational research audit, not a screening or care tool.")
    st.subheader("Data quality and lineage")
    with st.expander("B01 acquisition audit"): st.markdown(snap["b01/audit_summary.md"]["content"])
    with st.expander("B02 integration audit"): st.markdown(snap["b02/audit_summary.md"]["content"].replace(" B03 not started.",""))
elif page=="Epidemiology":
    st.subheader("Weighted subgroup screening estimates")
    df=read("b03/subgroup_screening.csv");dim=st.selectbox("Dimension",df.dimension.unique(),key="epi_dim")
    sub=df[df.dimension==dim];good=sub[sub.status=="reportable"]
    intervals(good,"group","estimate","ci_low","ci_high","Weighted fraction (pointwise approximate 95% CI)")
    table(sub,"epidemiology")
    st.caption("MEC weights, masked strata and PSUs; domain-aware Taylor linearization and approximate logit-t intervals. Conditional on complete screens. Project-specific suppression, not official CDC clearance.")
    st.subheader("Weighted symptom correlations")
    corr=read("b03/weighted_pearson.csv").rename(columns={"Unnamed: 0":"symptom"})
    long=corr.melt(id_vars="symptom",var_name="other",value_name="correlation")
    heat=alt.Chart(long).mark_rect().encode(x=alt.X("other:N",sort=list(corr.symptom),title=None),y=alt.Y("symptom:N",sort=list(corr.symptom),title=None),color=alt.Color("correlation:Q",scale=alt.Scale(domain=[0,1],scheme="blues")),tooltip=["symptom","other","correlation"]).properties(height=350)
    st.altair_chart(heat,use_container_width=True)
    st.caption("Weighted Pearson correlations among complete responses; not symptom causation.")
    st.subheader("Missing outcome sensitivity")
    table(read("b03/weighted_missing_sensitivity.csv"),"missing_outcomes")
    st.caption("Extreme assignments are sensitivity bounds for prevalence, not confidence intervals.")
elif page=="Statistical associations":
    st.subheader("Mutually adjusted odds ratios")
    df=read("b04/primary_regression.csv");primary=df[df.p_holm.notna()].copy()
    labels={"poverty_lt1":"Poverty ratio <1 vs ≥2","poverty_1_to_lt2":"Poverty ratio 1–<2 vs ≥2","no_vigorous_recreation":"No vigorous recreation vs yes","sedentary_per_120min":"Sedentary time +120 min"}
    primary["contrast"]=primary.term.map(labels)
    intervals(primary,"contrast","odds_ratio","ci_low","ci_high","Adjusted odds ratio (log scale; pointwise 95% CI)",log=True)
    table(primary[["contrast","odds_ratio","ci_low","ci_high","p_holm","df","n"]],"primary_regression")
    st.caption("Four Holm-adjusted primary tests; design-aware Taylor sandwich, conservative residual df=9. Adjusted for age, recorded sex and other primary exposures. Odds ratios are not risk ratios or causal effects.")
    st.subheader("Missingness and model specification")
    sens=read("b04/missing_and_specification_sensitivity.csv")
    term=st.selectbox("Exposure",list(labels),format_func=lambda t:labels[t],key="reg_term")
    selected=sens[sens.term==term];intervals(selected,"scenario","odds_ratio","ci_low","ci_high","Adjusted odds ratio",log=True)
    table(selected[["scenario","n","odds_ratio","ci_low","ci_high"]],"regression_sensitivity")
elif page=="Model validation":
    st.subheader("Held-out classification performance")
    df=read("b05/test_metrics.csv")
    weighting=st.radio("Weighting",["survey_weighted","unweighted"],horizontal=True,key="ml_weight")
    metric=st.selectbox("Metric",["average_precision","roc_auc","f1","recall","precision","brier","balanced_accuracy"],key="ml_metric")
    sub=df[df.weighting==weighting];bar(sub,metric,"model",metric.replace("_"," ").title());table(sub,"model_metrics")
    st.caption("Random Forest chosen on validation weighted AP, threshold 0.12. Lower Brier is better. Prior B03/B04 explored same cycle; test has only five PSUs. XGBoost results use the original independently executed B05 environment, not the later Colab version.")
    st.subheader("Disjoint survey partitions");table(read("b05/split_audit.csv"))
    st.subheader("Calibration before and after")
    cal=read("b05/calibration_metrics.csv");stage=st.radio("Partition",["test","validation"],horizontal=True,key="cal_stage")
    table(cal[cal.stage==stage],"calibration_metrics")
    rel=read("b05/reliability_bins.csv");m=st.selectbox("Weighted test reliability model",rel.model.unique(),key="reliability_model")
    r=rel[rel.model==m];chart=alt.Chart(r).mark_point(filled=True,size=80).encode(x=alt.X("mean_predicted:Q",scale=alt.Scale(domain=[0,1]),title="Mean probability"),y=alt.Y("observed_fraction:Q",scale=alt.Scale(domain=[0,1]),title="Observed fraction"),tooltip=["n","mean_predicted","observed_fraction"])
    diagonal=alt.Chart(pd.DataFrame({"x":[0,1],"y":[0,1]})).mark_line(strokeDash=[4,4],color="gray").encode(x="x:Q",y="y:Q")
    st.altair_chart((chart+diagonal).properties(height=320),use_container_width=True)
    st.caption("Bins with fewer than 30 observations omitted. Calibration uses separate PSUs; use caution interpreting probabilities.")
elif page=="Explainability":
    st.subheader("Global feature attribution")
    a,b=st.columns(2)
    with a:
        d=read("b06/shap_summary.csv");bar(d,"weighted_mean_abs_shap","feature","Weighted mean absolute SHAP")
        st.caption("Grouped TreeSHAP for original forest probability. Not calibrated probability or causal contribution.")
        table(d,"shap")
    with b:
        d=read("b06/permutation_importance.csv");bar(d,"mean_ap_drop","feature","Mean weighted AP drop")
        st.caption("20 marginal raw-column permutations on calibrated predictions. SD in table is permutation variation, not a confidence interval.")
        table(d,"permutation")
elif page=="Fairness & errors":
    st.subheader("Subgroup performance and calibration")
    df=read("b06/subgroup_metrics.csv")
    dim=st.selectbox("Dimension",df.dimension.unique(),key="fair_dim")
    sub=df[df.dimension==dim];good=sub[sub.status=="reportable"]
    met=st.selectbox("Performance metric",["sensitivity","false_positive_rate","specificity","ppv","f1","calibration_gap"],key="fair_metric")
    bar(good.dropna(subset=[met]),met,"group",met.replace("_"," ").title(),percent=True)
    compared=good.melt(id_vars="group",value_vars=["observed_fraction","mean_probability"],var_name="measure",value_name="fraction")
    st.altair_chart(alt.Chart(compared).mark_bar().encode(x=alt.X("fraction:Q",axis=alt.Axis(format=".0%"),title="Weighted fraction"),y=alt.Y("group:N",title=None),yOffset="measure:N",color=alt.Color("measure:N",title=None),tooltip=["group","measure","fraction"]).properties(height=max(170,50*len(good))),use_container_width=True)
    table(sub,"fairness")
    st.caption("Suppressed groups remain blank: n≥50, ≥10 events and non-events, ≥3 PSUs. PPV requires ≥10 flags. Descriptive, not fairness certification.")
    bins=read("b06/subgroup_calibration_bins.csv");st.subheader("Reportable calibration bins");table(bins[bins.dimension==dim],"subgroup_calibration")
    st.subheader("Overall errors");table(read("b06/error_summary.csv"),"confusion")
    st.subheader("Demographic feature ablation")
    policy=st.radio("Threshold policy",["own_validation_threshold","common_0.12"],horizontal=True,key="ablation_policy")
    d=read("b06/ablation_metrics.csv");d=d[(d.stage=="test")&(d.threshold_policy==policy)]
    bar(d,"average_precision","variant","Weighted AP");table(d,"ablation")
    gaps=read("b06/disparity_gaps.csv");table(gaps[gaps.dimension==dim],"disparity_gaps")
    st.caption("Gap table uses own validation thresholds regardless of ablation policy. Smaller gaps can reflect uniformly poor performance; removing demographics does not eliminate proxies. No new model was selected.")
else:
    st.subheader("Research design and governance")
    st.markdown("**Population:** NHANES 2017–2018 adult MEC participants with complete PHQ-9; B03 inference conditional on observed outcomes. **Survey design:** WTMEC2YR, SDMVSTRA, SDMVPSU. **ML:** PSU-disjoint training, calibration, validation, test; test performance descriptive, not population inference. **Privacy:** read-only precomputed aggregates, no microdata, model bundle, identifiers, clinical inputs or personal predictions. **Independence:** separate from prospective faculty-supervised research.")
    st.markdown("[CDC NHANES documentation](https://wwwn.cdc.gov/nchs/nhanes/) · [DPQ_J codebook](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DPQ_J.htm) · [Variance guidance](https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx)")
    st.subheader("Exact source artifacts")
    prov=pd.DataFrame([{"artifact":k,"repository_path":v["path"],"git_blob_sha":v["sha"]} for k,v in snap.items()])
    table(prov,"provenance")
    st.caption("All source Git blob hashes are verified at load. Snapshot is fixed, not a live data pipeline. B03–B06 results are not independent confirmations.")
