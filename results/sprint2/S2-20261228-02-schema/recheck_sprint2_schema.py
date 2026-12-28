#!/usr/bin/env python3
"""承認済み専用venvで保存済みSBOMだけを厳密再検証する。Trivyは再実行しない。"""
from datetime import datetime, timezone
from importlib.metadata import distributions
import json
from pathlib import Path
import shutil
import sys
from run_sprint2 import ROOT, INPUT, sha, read, write, verify_freeze, validate_artifacts, schema_profile


def main():
    run=ROOT/'results/sprint2/S2-20261228-02-schema'
    if (run/'schema-validation.json').exists():
        raise SystemExit('既存結果の上書きは禁止')
    started=datetime.now(timezone.utc).isoformat()
    expected={'jsonschema':'4.10.3','attrs':'23.2.0','pyrsistent':'0.20.0','six':'1.16.0','rfc3339-validator':'0.1.4','rfc3987':'1.3.8'}
    packages={d.metadata['Name'].lower().replace('_','-'):d.version for d in distributions()}
    assert packages==expected,packages
    assert Path(sys.prefix).resolve()==(ROOT/'.cache/sprint2-execution/schema-venv').resolve()
    freeze,_=verify_freeze()
    for p in [freeze,INPUT/'oracle.json',Path(__file__),ROOT/'scripts/run_sprint2.py']:
        shutil.copy2(p,run/p.name)
    original=ROOT/'results/sprint2/S2-20261228-01'
    inputs=[]
    for name in ['legacy.cdx.json','lock.cdx.json','license.cdx.json','lock.spdx.json','license.spdx.json']:
        p=original/name;shutil.copy2(p,run/name);inputs.append({'path':str(p.relative_to(ROOT)),'sha256':sha(p)})
    result=validate_artifacts(run)
    _,checker,_,_=schema_profile()
    details=[]
    for fmt,values in read(INPUT/'oracle.json')['format_controls'].items():
        for kind,value in values.items():
            try:
                checker.check(value,fmt);error=None
            except Exception as exc:
                error={'type':type(exc).__name__,'message':str(exc)}
            details.append({'format':fmt,'kind':kind,'value':value,'error':error})
    write(run/'format-error-details.json',details)
    code=0 if result['passed'] else 1
    write(run/'execution.json',{'run_id':run.name,'started_at':started,'finished_at':datetime.now(timezone.utc).isoformat(),
        'argv':[sys.executable,*sys.argv],'exit_code':code,'python':sys.version,'prefix':sys.prefix,'packages':packages,
        'source_inputs':inputs,'freeze_sha256':sha(freeze),'runner_sha256':sha(Path(__file__)),
        'validator_source_sha256':sha(ROOT/'scripts/run_sprint2.py'),'scope':'保存出力のSchema再検証のみ。Trivy・DB・入力・期待値は変更しない。'})
    write(run/'checksums.json',{p.name:sha(p) for p in sorted(run.iterdir()) if p.is_file() and p.name!='checksums.json'})
    print(json.dumps({'passed':result['passed'],'formats':result['formats'],'controls':len(result['schema_controls']),
                      'artifacts':len(result['artifacts']),'missing_formats':result['missing_formats']},ensure_ascii=False))
    return code


if __name__=='__main__':
    raise SystemExit(main())
