"""Aggregate-only educational OCEAN explorer. No microdata or prediction."""
from pathlib import Path
import hashlib, io, json
import pandas as pd
import streamlit as st
import altair as alt
import numpy as np

ROOT = Path(__file__).resolve().parent
TRAITS = list("OCEAN")
NAMES = dict(zip(TRAITS, ["Openness", "Conscientiousness", "Extraversion", "Agreeableness", "Neuroticism"]))
DESCRIPTIONS = dict(zip(TRAITS, ["Curiosity and imagination", "Organization and self-discipline", "Social energy and assertiveness", "Cooperation and compassion", "Tendency to experience negative emotions"]))
PAGES = ["Overview", "Trait explorer", "Correlations", "Psychometrics", "Clustering", "Robustness & fairness", "Methods & provenance"]
NAVY = "#305b89"
TEAL = "#29878b"

@st.cache_data
def load_snapshot():
    snap = json.loads((ROOT / "aggregate_snapshot.json").read_text(encoding="utf-8"))
    assert snap["schema_version"] == 1
    data = {}
    for a in snap["artifacts"]:
        p = a["path"]
        assert p.startswith("reports/ocean/") and p not in data
        b = a["content"].encode("utf-8")
        assert hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest() == a["git_blob_sha"], p
        data[p] = a["content"]
    return snap, data

def table(stage, name):
    d = pd.read_csv(io.StringIO(DATA[f"reports/ocean/{stage}/{name}.csv"]))
    banned = {"respondent_id", "seqn", "ip_address", "email", "name"}
    assert not banned.intersection(c.lower() for c in d.columns)
    return d

def meta(stage):
    return json.loads(DATA[f"reports/ocean/{stage}/research_metadata.json"])

def labeled(d, col="trait"):
    return d.assign(Trait=d[col].map(NAMES))

def bars(d, x, y, title=None, domain=None):
    return alt.Chart(d).mark_bar(color=NAVY, cornerRadiusEnd=4).encode(
        x=alt.X(x+":Q", scale=alt.Scale(domain=domain) if domain else alt.Scale(zero=True), title=title or x),
        y=alt.Y(y+":N", sort="-x", title=None), tooltip=list(d.columns)
    ).properties(height=max(180, 38*len(d)))

def show_table(d):
    st.dataframe(d, hide_index=True, use_container_width=True)

st.set_page_config(page_title="OCEAN | Computational Psychology Lab", page_icon="📊", layout="wide")
st.markdown("""<style>
.block-container {max-width: 1120px; padding-top: 2rem;}
[data-testid="stMetric"] {border:1px solid rgba(130,155,181,.22);padding:14px;border-radius:12px;}
h1,h2,h3 {letter-spacing:-.035em}
</style>""", unsafe_allow_html=True)
SNAP, DATA = load_snapshot()
A02 = meta("a02"); A06 = meta("a06")
counts = A02["a01_counts"]
traits = labeled(table("a03", "trait_summary"))
st.sidebar.title("Computational Psychology Lab")
st.sidebar.caption("OCEAN • Independent portfolio research")
page = st.sidebar.radio("Research sections", PAGES, key="section")
st.sidebar.divider()
st.sidebar.caption("19,719 source questionnaires • aggregate-only • not a diagnostic instrument")
st.title(page)
st.caption("Malyka Mabom · OCEAN Five-Factor personality research · OpenPsychometrics")

if page == "Overview":
    c = st.columns(4)
    c[0].metric("Source questionnaires", f"{counts['records']:,}")
    c[1].metric("Complete profiles", f"{counts['complete']:,}")
    c[2].metric("Items", "50")
    c[3].metric("Trait dimensions", "5")
    st.subheader("Five continuous traits")
    st.altair_chart(bars(traits[["Trait","mean","sd"]],"mean","Trait","Mean score (1–5)",[0,5]), use_container_width=True)
    st.subheader("Data quality")
    q = pd.DataFrame({"Check":["Incomplete questionnaires","Missing item responses (zero)","Invalid item responses","Exact duplicate excess","Constant complete responses"],"Count":[counts["records"]-counts["complete"],counts["zero_missing"],counts["invalid"],counts["exact_duplicate_excess"],counts["constant_complete"]]})
    show_table(q)
    st.caption("Constant responses were flagged, not excluded from primary scoring. No response timing recorded.")
    st.info("The sample is voluntary and online, not representative. The scores describe dimensions, not fixed personality types.")

elif page == "Trait explorer":
    st.write("Compare the observed median, interquartile range and 5th–95th percentiles. These are sample summaries, not population norms.")
    d = traits[["Trait","p05","q25","median","q75","p95","mean"]]
    y = alt.Y("Trait:N",sort=list(NAMES.values()),title=None)
    x = lambda k: alt.X(k+":Q",scale=alt.Scale(domain=[1,5]),title="Mean item score (1–5)")
    base=alt.Chart(d)
    outer=base.mark_rule(strokeWidth=2,color="#8ca8c1").encode(y=y,x=x("p05"),x2="p95:Q")
    inner=base.mark_rule(strokeWidth=9,color=NAVY).encode(y=y,x=x("q25"),x2="q75:Q")
    dot=base.mark_point(filled=True,size=100,color=TEAL).encode(y=y,x=x("median"),tooltip=list(d.columns))
    st.altair_chart((outer+inner+dot).properties(height=250),use_container_width=True)
    trait=st.selectbox("Trait definition",TRAITS,format_func=lambda t:NAMES[t],key="trait")
    st.write(DESCRIPTIONS[trait]+".")
    show_table(traits.loc[traits.trait==trait,["Trait","mean","sd","median","q25","q75","p05","p95","floor_pct","ceiling_pct"]])
    st.subheader("Illustrative profiles")
    profiles={"Example A":[4.5,3,4,4,2.5],"Example B":[3,4.5,2,3.5,4],"Balanced example":[3,3,3,3,3]}
    preset=st.selectbox("Fictional example (not a participant)",list(profiles),key="preset")
    import matplotlib.pyplot as plt
    angles=np.linspace(0,2*np.pi,5,endpoint=False).tolist(); angles += angles[:1]
    sample=traits.set_index("trait").loc[TRAITS,"median"].tolist()
    fig,ax=plt.subplots(figsize=(5.5,4.5),subplot_kw={"polar":True})
    for vals,label,color in [(profiles[preset],preset,NAVY),(sample,"Sample median",TEAL)]:
        ax.plot(angles,vals+vals[:1],label=label,color=color,linewidth=2);ax.fill(angles,vals+vals[:1],alpha=.08,color=color)
    ax.set_xticks(angles[:-1],list(NAMES.values()),fontsize=9);ax.set_ylim(0,5);ax.set_yticks([1,2,3,4,5]);ax.legend(loc="lower center",bbox_to_anchor=(.5,-.22),ncol=2,fontsize=8)
    st.pyplot(fig);plt.close(fig)
    st.caption("Fictional scores are fixed examples. No individual questionnaire, classification, or personal records are collected.")

elif page == "Correlations":
    kind=st.radio("Correlation",["pearson_r","spearman_rho"],format_func=lambda k:{"pearson_r":"Pearson (linear)","spearman_rho":"Spearman (rank)"}[k],horizontal=True,key="corr")
    c=table("a03","trait_correlations")
    rows=[{"x":NAMES[t],"y":NAMES[t],"r":1.0} for t in TRAITS]
    for r in c.itertuples():
        v=getattr(r,kind)
        rows.extend([{"x":NAMES[r.trait_a],"y":NAMES[r.trait_b],"r":v},{"x":NAMES[r.trait_b],"y":NAMES[r.trait_a],"r":v}])
    heat=pd.DataFrame(rows);base=alt.Chart(heat).encode(x=alt.X("x:N",sort=list(NAMES.values()),title=None),y=alt.Y("y:N",sort=list(NAMES.values()),title=None))
    st.altair_chart((base.mark_rect().encode(color=alt.Color("r:Q",scale=alt.Scale(domain=[-1,1],scheme="redblue")),tooltip=["x","y","r"])+base.mark_text().encode(text=alt.Text("r:Q",format=".2f"),color=alt.condition("abs(datum.r)>0.65",alt.value("white"),alt.value("black")))).properties(height=390),use_container_width=True)
    st.write("Correlation does not demonstrate causation. Holm-adjusted significance refers to exploratory Pearson tests in this sample.")
    show_table(c)

elif page == "Psychometrics":
    reliability=table("a04","reliability")
    subset=st.selectbox("Evaluation subset",reliability["subset"].unique().tolist(),key="reliability_subset")
    r=labeled(reliability[reliability.subset==subset])
    st.altair_chart(bars(r[["Trait","alpha","omega_single_factor"]],"alpha","Trait","Cronbach’s alpha",[0,1]),use_container_width=True)
    show_table(r[["Trait","n","alpha","omega_single_factor","one_factor_corr_rmse"]])
    st.subheader("Exploratory factor models")
    f=table("a04","factor_model_metrics");show_table(f[["factors","converged","heldout_corr_rmse","heldout_avg_loglik"]])
    st.altair_chart(alt.Chart(f).mark_bar(color=NAVY).encode(x=alt.X("factors:O",title="Factors"),y=alt.Y("heldout_corr_rmse:Q",title="Held-out correlation RMSE"),tooltip=["factors","heldout_corr_rmse"]).properties(height=220),use_container_width=True)
    show_table(table("a04","factor_stability"))
    st.info("Reliability is not proof of construct validity. Ordinal items were approximated as continuous for exploratory factor analysis; not confirmatory factor analysis or measurement invariance.")

elif page == "Clustering":
    v=table("a05","validation_metrics");h=table("a05","heldout_metrics");s=table("a05","stability_summary");null=table("a05","continuous_null_summary").iloc[0]
    method=st.selectbox("Method",v.method.unique().tolist(),key="method")
    z=v[(v.method==method)&v.eligible]
    st.altair_chart(alt.Chart(z).mark_line(point=True,color=NAVY).encode(x=alt.X("k:O",title="Clusters"),y=alt.Y("silhouette:Q",scale=alt.Scale(zero=True),title="Validation silhouette"),tooltip=["k","silhouette"]).properties(height=245),use_container_width=True)
    show_table(h[["method","k","silhouette","davies_bouldin","min_cluster_n"]]);show_table(s)
    c=st.columns(2);c[0].metric("K-means held-out silhouette",f"{A06['heldout_silhouette']:.4f}");c[1].metric("Continuous-null validation p95",f"{null.null_p95:.4f}")
    st.subheader("Locked K-means cluster averages (held-out)")
    p=labeled(table("a05","cluster_profiles"));p["Cluster"]=p.cluster.astype(str)
    st.altair_chart(alt.Chart(p).mark_bar().encode(x=alt.X("Trait:N",sort=list(NAMES.values())),xOffset="Cluster:N",y=alt.Y("mean_score:Q",scale=alt.Scale(domain=[0,5]),title="Mean score"),color=alt.Color("Cluster:N",scale=alt.Scale(range=[NAVY,TEAL])),tooltip=["Cluster","Trait","mean_score","n"]).properties(height=280),use_container_width=True)
    show_table(table("a05","representation_comparison"))
    st.warning("Continuous Gaussian null achieved similar validation separation. Clusters are descriptive groupings, not personality types. PCA and hard cluster labels are not equal-complexity encodings.")

elif page == "Robustness & fairness":
    g=table("a06","subgroup_representation");r=table("a06","subgroup_reliability")
    field=st.selectbox("Demographic dimension",g.field.unique().tolist(),key="group_field")
    selected=g[g.field==field];safe=selected[selected.status=="reportable"].copy()
    assert (safe[["cluster1_n","cluster2_n"]]>=100).all().all()
    safe["Cluster 2 share (%)"]=100*safe.cluster2_share
    st.altair_chart(bars(safe[["group","Cluster 2 share (%)","n"]],"Cluster 2 share (%)","group",domain=[0,100]),use_container_width=True)
    show_table(selected[["group","status","n","cluster2_share","ci_low","ci_high","silhouette"]])
    st.caption("Suppressed cells remain blank; no subgroup intersections or reconstructed counts.")
    t=st.selectbox("Reliability trait",TRAITS,format_func=lambda a:NAMES[a],key="group_trait")
    show_table(r[(r.field==field)&(r.trait==t)][["group","status","n","alpha","ci_low","ci_high"]])
    st.subheader("Feature sensitivity")
    perm=labeled(table("a06","permutation_summary"));perm["Flip (%)"]=100*perm.flip_mean
    st.altair_chart(bars(perm[["Trait","Flip (%)"]],"Flip (%)","Trait",domain=[0,100]),use_container_width=True)
    ab=labeled(table("a06","feature_ablation"),"omitted_trait")
    show_table(ab[["Trait","heldout_ari","heldout_disagreement"]])
    st.write(f"Exploratory conditional item screen: {A06['conditional_holm_significant']} of {A06['conditional_item_tests']} Holm-significant tests; {A06['conditional_practical_flag']} also meet the specified effect threshold.")
    st.warning("No ground-truth classes or outcomes exist. Representation and item-response differences do not prove unfairness, causal differences, or measurement invariance. Feature importance describes model geometry, not clinical importance.")

else:
    st.subheader("Reproducibility and provenance")
    st.write("A01 acquisition → A02 scoring/SQL → A03 EDA → A04 psychometrics → A05 clustering → A06 robustness → A07 aggregate visualization.")
    st.markdown("[Original data publisher](https://openpsychometrics.org/_rawdata/) · [IPIP scoring key](https://ipip.ori.org/New_IPIP-50-item-scale.htm)")
    st.write("Scoring: 10 valid responses per domain; 18 reverse-scored items; 1–5 mean item scale. Higher N indicates neuroticism, not emotional stability. Constants retained in primary analysis.")
    st.write(f"Snapshot integrity: {len(DATA)} aggregate Git blob hashes verified on load. A06 saved Colab: 10/10 executed cells, zero recorded errors.")
    show_table(pd.DataFrame([{"Source":a["path"],"Git blob SHA":a["git_blob_sha"]} for a in SNAP["artifacts"]]))
    st.download_button("Download verified aggregate snapshot",data=(ROOT/"aggregate_snapshot.json").read_bytes(),file_name="ocean_aggregate_snapshot.json",mime="application/json")
    st.warning("Independent educational portfolio, separate from prospective faculty-supervised work. No clinical diagnosis, employment assessment, cross-study linkage, or personal data collection.")
