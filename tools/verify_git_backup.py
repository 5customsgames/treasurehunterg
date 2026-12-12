"""Verify tracked product bytes and rebuild alpha24 from a local Git clone."""
from pathlib import Path
import hashlib,json,subprocess,sys,uuid
ROOT=Path(__file__).resolve().parents[1]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
 rom=Path(sys.argv[1]).resolve();revision=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 restore=ROOT/'work'/('git_restore_'+uuid.uuid4().hex[:8]);assert not restore.exists()
 subprocess.run(['git','clone','--quiet','--local','--no-hardlinks',str(ROOT),str(restore)],check=True)
 product=restore/'outputs/treasure_hunter_fr';manifest=json.loads((product/'manifest_files.json').read_text(encoding='utf-8'))
 assert len(manifest)==43 and all(sha(product/n)==h for n,h in manifest.items())
 ips=ROOT/'work/git_alpha24_rebuilt.ips';out=ROOT/'work/git_alpha24_rebuilt.sfc'
 subprocess.run([sys.executable,'-X','utf8',str(product/'thg_project.py'),'build',str(rom),str(product/'projet_fr.json'),str(ips),'--rom-output',str(out)],cwd=restore,check=True)
 assert ips.read_bytes()==(product/'treasure_hunter_fr_alpha24.ips').read_bytes()
 expected='2e27835f77b0f0ff254811a511d8ad8032d1371dc357a054a4ebeb988e0c3d30';assert sha(out)==expected
 report=dict(tested_commit=revision,checks=['43 release payload hashes match after Git clone','Git clone rebuilds identical published alpha24 IPS','Rebuilt ROM matches verified alpha24 SHA256'],built_rom_sha256=expected,limits='Checks the alpha24 backup/reproducibility, not completion of the full translation or alpha25 prototype.')
 (ROOT/'research/reports/git_backup_verification.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
 print('PASS Git restore and exact alpha24 reconstruction from',revision)
if __name__=='__main__':main()
