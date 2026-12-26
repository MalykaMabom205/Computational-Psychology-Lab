from pathlib import Path
from streamlit.testing.v1 import AppTest
import json
APP=Path(__file__).resolve().parent/"app.py"
def test_all():
    at=AppTest.from_file(str(APP),default_timeout=60).run()
    results=[]
    def check(label):
        assert not at.exception, (label,[e.message for e in at.exception])
        results.append(label)
    check("Overview")
    for page in ["Epidemiology","Statistical associations","Model validation","Explainability","Fairness & errors","Methods & provenance"]:
        at.radio(key="section").set_value(page).run();check(page)
        if page=="Epidemiology":
            at.selectbox(key="epi_dim").set_value("Poverty ratio").run();check("Epidemiology filter")
        elif page=="Statistical associations":
            at.selectbox(key="reg_term").set_value("sedentary_per_120min").run();check("Regression sensitivity filter")
        elif page=="Model validation":
            at.radio(key="ml_weight").set_value("unweighted").run();at.selectbox(key="ml_metric").set_value("recall").run();check("Model weighting and metric")
            at.radio(key="cal_stage").set_value("validation").run();check("Calibration partition")
        elif page=="Fairness & errors":
            at.selectbox(key="fair_dim").set_value("Race/ethnicity").run();at.selectbox(key="fair_metric").set_value("false_positive_rate").run();check("Fairness dimension and metric")
            at.radio(key="ablation_policy").set_value("common_0.12").run();check("Ablation threshold policy")
    return results
if __name__=="__main__":
    checks=test_all();print(json.dumps({"passed":len(checks),"checks":checks},indent=2))
