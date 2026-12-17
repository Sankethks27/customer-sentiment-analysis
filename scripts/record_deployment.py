"""Record actual manual cloud verification without claiming automatic deployment."""
from pathlib import Path
from urllib.parse import urlparse
from datetime import datetime, timezone
import json
import hashlib

ROOT=Path(__file__).resolve().parents[1]
SUMMARY=ROOT/"reports/180_day9_summary.json"
CLOUD=ROOT/"reports/179_day9_cloud_deployment.json"
APPROVAL=ROOT/"data/deployment_audit/release_approval.json"
def read(p):return json.loads(p.read_text(encoding="utf-8-sig"))
def write(p,v):p.write_text(json.dumps(v,indent=4,allow_nan=False),encoding="utf-8")
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def update(path,marker,entry):
    start=f"<!-- {marker} -->";end=f"<!-- /{marker} -->"
    old=path.read_text(encoding="utf-8-sig") if path.exists() else ""
    block=start+"\n"+entry+"\n"+end
    if start in old and end in old:
        before,rest=old.split(start,1);_,after=rest.split(end,1);out=before+block+after
    else:out=old.rstrip()+"\n\n"+block+"\n"
    path.write_text(out,encoding="utf-8")
def main():
    assert SUMMARY.is_file(),"Run Day 9 notebook first: reports/180_day9_summary.json does not exist."
    assert APPROVAL.is_file(),"Complete scripts/prepare_model_release.py first."
    s=read(SUMMARY);a=read(APPROVAL);app=s["application"];v=s["validation"]
    assert v["total_checks"]==v["passed_checks"] and v["failed_checks"]==0
    assert a["approved"] and a["manual_review_confirmed"] and a["model_sha256"]==app["model_sha256"] and a["app_sha256"]==app["app_sha256"]
    for r in app["release_files"]:assert digest(ROOT/r["file"])==r["sha256"],f"Changed release file: {r['file']}"
    url=input("Enter actual deployed Streamlit app URL: ").strip()
    u=urlparse(url)
    assert u.scheme=="https" and u.hostname and u.hostname.endswith(".streamlit.app") and u.path in ("","/") and not u.query and not u.fragment and u.username is None and u.password is None and u.port is None,"Enter the actual HTTPS Streamlit root URL."
    print("Confirm all six live pages, an invented review prediction, decision scores, empty/OOV handling, About fingerprint, and the intended visibility.")
    assert input("Have all these cloud checks passed? (yes/no): ").strip().lower()=="yes","Cloud remains pending."
    assert input("Is cloud visibility consistent with the approved release route? (yes/no): ").strip().lower()=="yes","Cloud remains pending."
    timestamp=datetime.now(timezone.utc).isoformat()
    record={"cloud_deployed":True,"application_url":url.rstrip("/")+"/","verified_at":timestamp,"manual_cloud_verification":True,
        "release_route":a["route"],"model_sha256":app["model_sha256"],"app_sha256":app["app_sha256"],"all_six_pages_verified":True,
        "prediction_and_edge_cases_verified":True,"visibility_verified":True}
    screenshot=ROOT/"images/64_streamlit_cloud_deployment.png"
    if screenshot.is_file():record["screenshot"]="images/64_streamlit_cloud_deployment.png"
    # Restricted URLs are recorded only in the ignored local audit directory.
    if a["route"]=="restricted":
        write(ROOT/"data/deployment_audit/restricted_cloud_deployment.json",record)
        public_record={**record,"application_url":None,"restricted_url_recorded_locally":True}
    else:
        public_record=record
    write(CLOUD,public_record)
    s["deployment"]=public_record;s["status"]="Completed";write(SUMMARY,s)
    if a["route"]=="public":entry=f"## Live application\n[Customer Sentiment Analysis]({record['application_url']})\nManually verified cloud deployment of the exact evaluated model."
    else:entry="## Live application\nRestricted cloud deployment manually verified. Access is limited to authorized viewers."
    update(ROOT/"README.md","project5-day9-cloud",entry)
    update(ROOT/"CHANGELOG.md","project5-day9-cloud","- Cloud deployment manually verified; all six pages and predictions checked.")
    print("Day 9 cloud deployment recorded.")
    print("Application URL:",record["application_url"])
    print("Status: Completed")
if __name__=="__main__":main()
