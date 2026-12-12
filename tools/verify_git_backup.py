"""Verify tracked product bytes and rebuild the current release from a local Git clone."""
from pathlib import Path
import hashlib,json,subprocess,sys,uuid
ROOT=Path(__file__).resolve().parents[1]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
 rom=Path(sys.argv[1]).resolve();revision=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 restore=ROOT/'work'/('git_restore_'+uuid.uuid4().hex[:8]);assert not restore.exists()
 subprocess.run(['git','clone','--quiet','--local','--no-hardlinks',str(ROOT),str(restore)],check=True)
 product=restore/'outputs/treasure_hunter_fr';manifest=json.loads((product/'manifest_files.json').read_text(encoding='utf-8'))
 assert manifest and all(sha(product/n)==h for n,h in manifest.items())
 state=json.loads((product/'etat_projet.json').read_text(encoding='utf-8'));version='alpha'+state['version'].split('.')[-1]
 ips=ROOT/('work/git_'+version+'_rebuilt.ips');out=ROOT/('work/git_'+version+'_rebuilt.sfc')
 subprocess.run([sys.executable,'-X','utf8',str(product/'thg_project.py'),'build',str(rom),str(product/'projet_fr.json'),str(ips),'--rom-output',str(out)],cwd=restore,check=True)
 assert ips.read_bytes()==(product/('treasure_hunter_fr_'+version+'.ips')).read_bytes()
 expected=state['built_rom_sha256'];assert sha(out)==expected
 report=dict(tested_commit=revision,checks=[f'{len(manifest)} release payload hashes match after Git clone',f'Git clone rebuilds identical published {version} IPS',f'Rebuilt ROM matches verified {version} SHA256'],built_rom_sha256=expected,limits='Checks current release backup/reproducibility, not completion of the full translation.')
 (ROOT/'research/reports/git_backup_verification.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
 print('PASS Git restore and exact release reconstruction from',revision)
if __name__=='__main__':main()
