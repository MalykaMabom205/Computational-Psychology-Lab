import os,json
from pathlib import Path
from streamlit.testing.v1 import AppTest
HERE=Path(__file__).resolve().parent
os.environ.pop('ADHD200_PRIVATE_DATA',None)
at=AppTest.from_file(str(HERE/'streamlit_app.py'),default_timeout=45).run()
assert not at.exception and any('Methodology-only mode' in e.value for e in at.info)
assert len(at.dataframe)==0 and len(at.metric)==0
checks=['public mode renders without private data']
os.environ['ADHD200_PRIVATE_DATA']='1'
at=AppTest.from_file(str(HERE/'streamlit_app.py'),default_timeout=45).run()
assert not at.exception and len(at.metric)==4
pages=list(at.sidebar.radio[0].options)
for page in pages:
    at.sidebar.radio[0].set_value(page).run()
    assert not at.exception,(page,at.exception)
    assert any('Private aggregate research view' in e.value for e in at.warning),page
    checks.append('render: '+page)
    for select in list(at.selectbox):
        if len(select.options)>1:
            select.set_value(select.options[-1]).run()
            assert not at.exception,(page,select.label,at.exception)
            checks.append('alternate: '+page+' / '+select.label)
# Fail closed if hash mismatch.
p=HERE/'snapshot.sha256'; original=p.read_text()
try:
    p.write_text('0'*64)
    at=AppTest.from_file(str(HERE/'streamlit_app.py'),default_timeout=45).run()
    assert not at.exception and any('Private snapshot missing or invalid' in e.value for e in at.error)
    checks.append('tampered snapshot hash rejected')
finally:p.write_text(original)
os.environ.pop('ADHD200_PRIVATE_DATA',None)
(HERE/'test_results.json').write_text(json.dumps({'passed':len(checks),'checks':checks,'sections':pages},indent=2))
print('PASS:',len(checks),'checks,',len(pages),'sections')
