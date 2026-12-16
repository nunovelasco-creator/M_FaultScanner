import hashlib,json,shutil,sys,tarfile
from pathlib import Path
root=Path(sys.argv[1]).resolve()
app=root/'apps/dtc_scanner'
spec=json.loads((app/'app.json').read_text(encoding='utf-8'))
out=Path('release');out.mkdir(exist_ok=True)
pkg=out/'dtc_scanner@2.15.11.tgz';icon=out/'dtc_scanner.png'
shutil.copyfile(root/'dist'/pkg.name,pkg);shutil.copyfile(app/'icon.png',icon)
with tarfile.open(pkg,'r:gz') as t:
    names=set(t.getnames())
    assert 'package/javascript/hidden_faults.js' in names
    manifest=json.load(t.extractfile('package/package.json'))
    assert manifest['name']=='dtc_scanner' and manifest['version']=='2.15.11'
    assert t.extractfile('package/rhmiData/variantGroups/Common/images/dtc_scanner_icon.png').read()==icon.read_bytes()
    assert t.extractfile('package/javascript/hidden_faults.js').read()==(app/'hidden_faults.js').read_bytes()
    runtime=json.load(t.extractfile('package/javascript/kit/app-spec.json'))
    assert runtime['title']=='M_FaultScanner'
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
url='https://github.com/nunovelasco-creator/M_FaultScanner/releases/download/v2.15.11/'
entry={'id':spec['id'],'kind':'app','title':spec['title'],'version':spec['version'],'description':spec['description'],'author':'cauliflowermossgrape and contributors; M_FaultScanner adaptation by nunovelasco-creator','requires':spec['requires'],'mguHmi':spec['mguHmi'],'uninstallable':True,'texts':spec.get('texts',{}),'artifact':{'name':pkg.name,'size':pkg.stat().st_size,'sha256':sha(pkg),'url':url+'dtc_scanner%402.15.11.tgz'},'icon':url+icon.name,'iconSha256':sha(icon)}
(out/'catalog.json').write_text(json.dumps({'schema':2,'components':[entry]},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print('Package verified')
