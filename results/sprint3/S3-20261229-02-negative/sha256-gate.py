from pathlib import Path
import hashlib,json,sys
p=Path(sys.argv[1]);expected=sys.argv[2]
with p.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
result={'path':str(p),'expected_sha256':expected,'actual_sha256':actual,'match':actual==expected}
print(json.dumps(result,ensure_ascii=False))
if actual!=expected:print('SHA-256 mismatch: expected='+expected+' actual='+actual,file=sys.stderr)
sys.exit(0 if actual==expected else 1)
