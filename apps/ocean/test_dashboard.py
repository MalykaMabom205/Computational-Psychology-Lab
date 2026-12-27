from pathlib import Path
import json
from streamlit.testing.v1 import AppTest
import streamlit, pandas, altair, matplotlib

def test_all():
    at=AppTest.from_file(str(Path(__file__).parent/"app.py"),default_timeout=60).run()
    checks=[]
    def check(label):
        assert not at.exception, (label,[e.message for e in at.exception])
        checks.append(label)
    check("Overview")
    for page in ["Trait explorer","Correlations","Psychometrics","Clustering","Robustness & fairness","Methods & provenance"]:
        at.radio(key="section").set_value(page).run();check(page)
        if page=="Trait explorer":
            at.selectbox(key="trait").set_value("N").run();check("Trait choice")
            at.selectbox(key="preset").set_value("Example B").run();check("Fictional radar choice")
        elif page=="Correlations":
            at.radio(key="corr").set_value("spearman_rho").run();check("Spearman heatmap")
        elif page=="Psychometrics":
            at.selectbox(key="reliability_subset").set_value("discovery").run();check("Reliability subset")
        elif page=="Clustering":
            for method in ["GMM","Ward"]:
                at.selectbox(key="method").set_value(method).run();check(method+" validation curve")
        elif page=="Robustness & fairness":
            for field in ["Native English","Age band"]:
                at.selectbox(key="group_field").set_value(field).run();check(field+" subgroup")
            at.selectbox(key="group_trait").set_value("N").run();check("Subgroup trait")
    return {"passed":len(checks),"checks":checks,"versions":{"streamlit":streamlit.__version__,"pandas":pandas.__version__,"altair":altair.__version__,"matplotlib":matplotlib.__version__},"scope":"Streamlit AppTest; not a live deployment"}
if __name__=="__main__":
    print(json.dumps(test_all(),indent=2))
