# D07 — ADHD-200 research explorer
Independent, non-commercial educational portfolio by Malyka Mabom.

**Default: methodology-only.** Public repository contains no ADHD-200 aggregate snapshot, participant records, fitted models or diagnosis interface. Run locally to study the methods:
```bash
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py --server.address 127.0.0.1
```
For the private research view, extract the separately delivered D07 ZIP on an authorized machine (never commit or upload private_data). The supplied snapshot is integrity-pinned. Or reproduce it by placing the six verified D01–D06 aggregate ZIPs in a local directory and running:
```bash
python prepare_data.py --source-dir /path/to/verified/archives
```
The contract pins exact member hashes of the previously executed archives, including metadata; a newly executed archive with different timestamps or numerical results will fail until explicitly reviewed. No archive is extracted or downloaded by the app. The private mode requires an explicit local environment variable. In Windows PowerShell:
```powershell
$env:ADHD200_PRIVATE_DATA="1"
python -m streamlit run streamlit_app.py --server.address 127.0.0.1
```
In macOS/Linux:
```bash
ADHD200_PRIVATE_DATA=1 python -m streamlit run streamlit_app.py --server.address 127.0.0.1
```
Open http://127.0.0.1:8501 on that machine. Stop the server with Ctrl+C. To execute the automated checks (requires verified private snapshot), run `python test_dashboard.py`. No clinical use, no external hosting of the private view, no population inference. Review current source terms and disclosure before any release. No Dr. Gurel research materials.
