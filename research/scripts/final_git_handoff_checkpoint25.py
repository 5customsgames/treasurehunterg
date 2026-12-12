from pathlib import Path
import subprocess,hashlib,json,shutil
root=Path.cwd();local=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip();remote=subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],text=True).split()[0];assert local==remote;assert not subprocess.check_output(['git','status','--porcelain'],text=True)
p=Path('work/SESSION_CHECKPOINT.txt');p.write_text('''GIT BACKUP AND HANDOFF COMPLETED — USER REQUESTS FULFILLED
Remote https://github.com/spamkenny02/treasure branchmain. Initialsourcecommit4935ccdd91eac095d6e7aec60931f504a3c99f24; verificationcommit63c32cb waspushedandremoteHEADcomparedexactly. Laterdocumentationcommitsmayfollowthese; usegitlogforcurrentHEAD. Cloneofinitialcommitrebuiltpublishedalpha24IPSandverifiedROMSHA2e27835f77b0f0ff254811a511d8ad8032d1371dc357a054a4ebeb988e0c3d30 exactly. Reportresearch/reports/git_backup_verification.json. NoROMs/SRAM/savestates/emulator/workjunctioncommitted. 43productmanifesthashesverified;releaseZIPscheckednoROM/savefiles. Gitidentityexisting5CUSTOMSretained. Stable24referenceandunsafe25researchbothdocumented.
UseralsoexplicitlyrequestedconsignesforanotherLLM. RootHANDOFF.md containsfullpriorities/state/constraints/files/tests/nativebattleanchors/rejectedprototype/nextstep; rootAGENTS.md instructsreaditfirst. READMElinksdocsandlatest24. NewLLMshouldreadHANDOFFbeforehugecheckpoint; oldnotescontaininvalidatedhypotheses. Toolstools/snapshot_research.py copiesallrootresearchtextfiles+selectedevidenceintoGit; tools/verify_git_backup.py clonesGitandbyte-rebuilds24. Originalworkjunctionstilllocalunchangedandignored. FulltranslationgoalACTIVE/incomplete; noagentsauthorized/nodesktopinputautomation. No processrunning. Gitbackupdoesnotconstitutefullgoalcompletion.

'''+p.read_text(encoding='utf-8'),encoding='utf-8')
dest=Path('research/notes/SESSION_CHECKPOINT.txt');shutil.copy2(p,dest)
manifest_path=Path('research/SNAPSHOT.json');manifest=json.loads(manifest_path.read_text(encoding='utf-8'))
for entry in manifest['files']:
 if entry['path']==dest.as_posix():entry.update(bytes=dest.stat().st_size,sha256=hashlib.sha256(dest.read_bytes()).hexdigest())
manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS GitHub HEAD equals local HEAD and initial worktree clean; updated handoff checkpoint')
