"""Human approval gate and optional minimal restricted-cloud deployment bundle."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import shutil

ROOT=Path(__file__).resolve().parents[1]
AUDIT=ROOT/"data/deployment_audit"
SUMMARY=ROOT/"reports/180_day9_summary.json"
def read(p):return json.loads(p.read_text(encoding="utf-8-sig"))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    s=read(SUMMARY)
    assert s["validation"]["failed_checks"]==0 and s["validation"]["passed_checks"]==s["validation"]["total_checks"],"Run all Day 9 notebook cells successfully first."
    model=ROOT/s["application"]["model_file"]
    assert digest(model)==s["application"]["model_sha256"],"Model fingerprint mismatch."
    manifest=s["application"]["release_files"]
    for rec in manifest:
        assert digest(ROOT/rec["file"])==rec["sha256"],f"Release file changed: {rec['file']}"
    print("Local vocabulary review:",AUDIT/"vocabulary_review.csv")
    print("Public release requires permission to redistribute the fitted model and review of the entire vocabulary and published aggregate terms. Pattern screening is not sufficient.")
    print("Restricted cloud requires permission to transfer the model to the host and restricted application access.")
    route=input("Choose route (public/restricted): ").strip().lower()
    if route not in {"public","restricted"}:raise SystemExit("No release approved.")
    if route=="public":
        message="I reviewed the full fitted vocabulary and exported aggregate terms; public distribution is authorized and no unresolved sensitive content remains."
    else:
        message="I reviewed the model vocabulary and aggregate terms for sensitive content; authorized external hosting and restricted viewer access are appropriate."
    print(message)
    if input("Type APPROVE only if this statement is true: ").strip()!="APPROVE":raise SystemExit("No release approved. Keep the model local.")
    approval={"approved":True,"route":route,"model_sha256":s["application"]["model_sha256"],"app_sha256":s["application"]["app_sha256"],
        "approved_at":datetime.now(timezone.utc).isoformat(),"manual_review_confirmed":True,"release_files":manifest}
    if route=="restricted":
        bundle=AUDIT/"restricted_bundle";bundle.mkdir(parents=True,exist_ok=True)
        for rec in manifest:
            target=bundle/rec["file"]
            target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/rec["file"],target)
            assert digest(target)==rec["sha256"]
        allowed={rec["file"] for rec in manifest}
        unexpected=[p.relative_to(bundle).as_posix() for p in bundle.rglob("*") if p.is_file() and ".git" not in p.relative_to(bundle).parts and p.relative_to(bundle).as_posix() not in allowed]
        if unexpected:raise SystemExit(f"Unexpected files in bundle. Review before committing: {unexpected}")
        print("Minimal restricted-deployment bundle:",bundle)
        print("Use a separate private GitHub repository, and keep the app restricted to authorized viewers.")
    else:
        print("Public release approved locally. Stage only the exact model and application files listed in reports/172_deployment_file_allowlist.csv.")
    (AUDIT/"release_approval.json").write_text(json.dumps(approval,indent=4),encoding="utf-8")
    print("No files have been pushed or deployed by this script.")
if __name__=="__main__":main()
