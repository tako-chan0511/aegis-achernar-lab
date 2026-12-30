"""保存済みSprint 4証跡の読取り照合。Trivy・Schema検証器は起動しない。"""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent

def read(p): return json.loads(p.read_text())
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rel(p): return p.relative_to(ROOT).as_posix()
def evidence(p): return {'path':rel(p),'sha256':sha(p)}

def normalized(doc, fmt):
    ids, libs, raw_licenses, pointers, errors, wrappers = {}, {}, {}, {}, [], []
    def add(ident, name, islib, version=None, purl=None, license_value=None, pointer=None):
        if ident in ids: errors.append('duplicate-id:'+str(ident))
        ids[ident] = name if islib else None
        if islib:
            if name in libs: errors.append('duplicate-library:'+name)
            libs[name]={'version':version,'purl':purl}
            raw_licenses[name]=license_value; pointers[name]=pointer
        else: wrappers.append({'id':ident,'name':name})
    if fmt=='cyclonedx':
        def walk(nodes,prefix):
            for i,node in enumerate(nodes):
                path=f'{prefix}/{i}'
                add(node.get('bom-ref'),node.get('name'),node.get('type')=='library',node.get('version'),node.get('purl'),node.get('licenses',[]),path)
                walk(node.get('components',[]),path+'/components')
        walk(doc.get('components',[]),'/components')
        node=doc.get('metadata',{}).get('component')
        if node:add(node.get('bom-ref'),node.get('name'),node.get('type')=='library',node.get('version'),node.get('purl'),node.get('licenses',[]),'/metadata/component')
        relations=[]
        for entry in doc.get('dependencies',[]):
            if entry['ref'] not in ids:errors.append('unresolved-dependency-ref:'+entry['ref'])
            relations.extend((entry['ref'],n,'DEPENDS_ON') for n in entry.get('dependsOn',[]))
    else:
        add(doc['SPDXID'],doc.get('name'),False)
        for i,f in enumerate(doc.get('files',[])):add(f['SPDXID'],f.get('fileName'),False)
        for i,n in enumerate(doc.get('packages',[])):
            purls=[r['referenceLocator'] for r in n.get('externalRefs',[]) if r.get('referenceType')=='purl']
            if len(purls)>1:errors.append('multiple-purls:'+n['name'])
            islib=n.get('primaryPackagePurpose')=='LIBRARY'
            if not islib and purls:errors.append('unclassified-purl:'+n['name'])
            add(n['SPDXID'],n['name'],islib,n.get('versionInfo'),purls[0] if len(purls)==1 else None,
                {k:n.get(k) for k in ['licenseDeclared','licenseConcluded']},f'/packages/{i}')
        relations=[(r['spdxElementId'],r['relatedSpdxElement'],r['relationshipType']) for r in doc.get('relationships',[])]
    edges, other, direct=set(),[],set()
    for a,b,kind in relations:
        if a not in ids or b not in ids:errors.append('unresolved-relationship:'+str((a,b,kind)));continue
        if kind=='DEPENDENCY_OF':a,b,kind=b,a,'DEPENDS_ON'
        if ids[a] and ids[b] and kind=='DEPENDS_ON':edges.add((ids[a],ids[b]))
        else:
            other.append({'from':a,'to':b,'kind':kind})
            if not ids[a] and ids[b] and kind in ('DEPENDS_ON','CONTAINS'):direct.add(ids[b])
    return {'libraries':libs,'edges':sorted(map(list,edges)),'direct_from_wrapper_relations':sorted(direct),
            'raw_licenses':raw_licenses,'json_pointers':pointers,'reference_errors':errors,'wrappers':wrappers,'other_relationships':other}

def review():
    source_sha=sha(ROOT/'management/poc/achernar.json')
    frozen=ROOT/'samples/sprint4/freeze.json'
    results,source_files,run_records=[],{},[]
    for run in sorted((ROOT/'results/sprint4').glob('S4-*')):
        for p in run.rglob('*'):
            assert not p.is_symlink(),str(p)
            if p.is_file():source_files[rel(p)]=sha(p)
        checksums=read(run/'checksums.json')
        assert all(sha(run/n)==h for n,h in checksums.items()),run.name
        plan=read(run/'plan-snapshot.json')
        assert str(plan['expectation_revision'])=='3' and plan['management_sha256']==source_sha
        assert plan['freeze_sha256']==sha(frozen) and (run/'freeze.json').read_bytes()==frozen.read_bytes()
        commands=read(run/'execution.json');schemas=read(run/'schema-validation.json')
        assert '0.77.0' in (run/'trivy-version.txt').read_text()
        assert read(run/'preservation.json')['fixture_unchanged'] is True
        run_records.append({'run_id':run.name,'plan_snapshot':plan,'execution':evidence(run/'execution.json'),'checksums':evidence(run/'checksums.json'),
                            'schema_validation':evidence(run/'schema-validation.json'),'runner_source':evidence(run/'runner.py') if (run/'runner.py').exists() else None})
        for index,command in enumerate(commands):
            case=command.get('case',plan.get('case'));fmt=command['format'];suffix='cdx' if fmt=='cyclonedx' else 'spdx'
            expected_file=(run/'expected.json') if 'case' in plan else run/case/'expected.json'
            assert expected_file.read_bytes()==(ROOT/f'samples/sprint4/{case}/expected.json').read_bytes()
            expected=read(expected_file);output=Path(command['argv'][command['argv'].index('--output')+1])
            assert output.is_relative_to(run) and sha(output)==command['output_sha256']
            assert command['exit_code']==0 and not command['watchdog_timeout'] and command['output_exists']
            assert ('--include-dev-deps' in command['argv'])==(case=='npm-dev')
            assert command['argv'][-1]==f'samples/sprint4/{case}/input'
            schema=next(s for s in schemas if s['file']==output.relative_to(run).as_posix())
            assert schema['structural_passed'] and schema['declaration_matched'] and not schema['errors']
            doc=read(output);actual=normalized(doc,fmt);assert not actual['reference_errors'],actual['reference_errors']
            if fmt=='cyclonedx':assert doc['bomFormat']=='CycloneDX' and doc['specVersion']=='1.7'
            else:assert doc['spdxVersion']=='SPDX-2.3' and doc['dataLicense']=='CC0-1.0'
            oracle=expected['expected_detection'];want={n:{k:c[k] for k in ['version','purl']} for n,c in oracle['libraries'].items()}
            component_missing=sorted(set(want)-set(actual['libraries']));component_extra=sorted(set(actual['libraries'])-set(want))
            identity_differences=[n for n in set(want)&set(actual['libraries']) if want[n]!=actual['libraries'][n]]
            e1=set(map(tuple,oracle['edges']));e2=set(map(tuple,actual['edges']));edge_missing=sorted(e1-e2);edge_extra=sorted(e2-e1)
            assert not any([component_missing,component_extra,identity_differences,edge_missing,edge_extra]),case
            if oracle['direct'] is not None:assert actual['direct_from_wrapper_relations']==sorted(oracle['direct']),(case,fmt,actual['direct_from_wrapper_relations'])
            license_records=[]
            for name,lic in oracle['licenses'].items():
                if not lic['component_in_detection_scope']:continue
                raw=actual['raw_licenses'][name]
                if fmt=='cyclonedx':
                    observed=[x.get('expression') or x.get('license',{}).get('id') or x.get('license',{}).get('name') for x in raw]
                    assert observed==([lic['expected_expression']] if lic['availability']=='available' else []),(case,name,observed)
                else:
                    assert all(value==(lic['expected_expression'] if lic['availability']=='available' else 'NOASSERTION') for value in raw.values()),(case,name,raw)
                license_records.append({'name':name,'oracle_kind':lic['oracle_kind'],'availability':lic['availability'],
                    'expected_expression':lic['expected_expression'],'raw':raw,'pointer':actual['json_pointers'][name]+('/licenses' if fmt=='cyclonedx' else '/licenseDeclared|licenseConcluded')})
            conditional=None
            if case=='conditional':
                text=output.read_text()
                assert 'sys_platform' not in text and 'win32' not in text
                conditional={'input_marker':expected['exploration']['marker'],'expression_preserved':False,'raw_lock_counts_matched':True,
                             'os_specific_completeness':'未確認','source_input':evidence(ROOT/'samples/sprint4/conditional/input/poetry.lock'),
                             'meaning':'5部品4辺の無条件グラフはlinux/win32別の完全性の証明ではない。内部原因は追加調査していない。'}
            assert actual['libraries']==want and actual['edges']==sorted(oracle['edges'])
            results.append({'id':case+'-'+suffix,'case':case,'classification':'探索' if case in ['cycle','conditional'] else '必須',
                'format':fmt,'run_id':run.name,'started_at':command['started_at'],'finished_at':command['finished_at'],
                'argv':command['argv'],'virtual_env':command.get('virtual_env'),'exit_code':command['exit_code'],
                'execution_record':evidence(run/'execution.json'),'execution_pointer':'/'+str(index),
                'output':evidence(output),'expected':evidence(expected_file),'schema_record':evidence(run/'schema-validation.json'),
                'schema_pointer':'/'+str(schemas.index(schema)),'schema_errors':len(schema['errors']),'reference_errors':actual['reference_errors'],
                'counts':{'libraries':len(actual['libraries']),'library_edges':len(actual['edges'])},
                'difference_counts':{'missing_components':len(component_missing),'extra_components':len(component_extra),'identity':len(identity_differences),'missing_edges':len(edge_missing),'extra_edges':len(edge_extra)},
                'licenses':license_records,'normalized':actual,'conditional':conditional,
                'verdict':'合格（必須・固定条件）' if case not in ['cycle','conditional'] else ('探索完了・循環構造一致' if case=='cycle' else '探索完了・条件式欠落／OS別完全性未確認')})
    assert len(results)==14 and len({r['id'] for r in results})==14
    required=[r for r in results if r['classification']=='必須'];exploratory=[r for r in results if r['classification']=='探索']
    assert len(required)==10 and len(exploratory)==4
    for case in {r['case'] for r in results}:
        values=[r for r in results if r['case']==case];assert len(values)==2
        assert values[0]['normalized']['libraries']==values[1]['normalized']['libraries'] and values[0]['normalized']['edges']==values[1]['normalized']['edges']
    report={'reviewed_at':datetime.now(timezone.utc).isoformat(),'scope':'保存済み出力・実行記録・チェックサム・独立正解の整合照合のみ。Trivy/Schemaの再実行なし。',
        'source_sha256_before_registration':source_sha,'review_source':evidence(Path(__file__).resolve()),'source_file_hashes':source_files,'runs':run_records,
        'summary':{'required_passed':10,'required_total':10,'exploratory_completed':4,'exploratory_total':4,'generation_count':14,'schema_error_count':0,'reference_error_count':0,
                   'cycle':'両形式5部品5辺一致','conditional':'両形式5部品4辺、sys_platform式未保持。OS別完全性未確認。'},
        'results':results,'limits':['Schemaエラー0は保存済みschema-validation.jsonの結果の照合。今回Schema検証器を起動していない。',
             'Poetry単独runにはrunnerソース本体が保存されていない。各runの実行時に読み込まれたSchema補助モジュールの厳密なコード版はこの記録だけでは完全に追跡できない。',
             'OS別依存管理、任意入力・任意規模の一般的完全性、物理遮断、法的な利用権は未確認。']}
    target=OUT/'comparison.json'
    with target.open('x') as f:f.write(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report['summary'],ensure_ascii=False,indent=2))

if __name__=='__main__':review()
