"""Construire puis vérifier les cinq archives. PyYAML pour le frontmatter.
Exécuter à la racine du dépôt après génération du guide PDF."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,tempfile,zipfile
import yaml
R=Path(__file__).resolve().parents[2]
P=R/"pharma-regional"
D=R/"distribution_DR_PHARMA_RC1_MIT"
skills=[
("DR-01","diagnostic-performance-regionale"),
("DR-02","allocation-capacite-regionale"),
("DR-03","coaching-terrain-pharma"),
("DR-04","prevision-regionale-pharma"),
("DR-05","plan-action-investissement-pharma")]
examples={
"diagnostic.py":["exemple-diagnostic.json","exemple-pont.json"],
"allocation.py":["exemple-allocation.json"],
"prevision.py":["exemple-scenario.json","exemple-stress.json","exemple-backtest.json"],
"arbitrage.py":["exemple-investissement.json","exemple-pilote.json"]}
def add(z,name,data):
    i=zipfile.ZipInfo(name,date_time=(2026,12,18,0,0,0))
    i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=0o100644<<16
    z.writestr(i,data)
def normalized(p):
    return p.read_bytes().replace(b"\r\n",b"\n")
def main():
    D.mkdir(exist_ok=True)
    assets=[]
    for ident,name in skills:
        root=P/name
        actual=(root/"SKILL.md").read_text(encoding="utf-8")
        assert actual.startswith("---\n") and len(actual.splitlines())<=500
        meta=yaml.safe_load(actual.split("---",2)[1])
        assert meta["name"]==name and re.fullmatch(r"[a-z0-9-]{1,64}",name)
        assert 0<len(meta["description"])<=1024 and meta["metadata"]["version"]=="1.0.0-rc.1"
        assert meta["license"]=="MIT" and (root/"LICENSE").is_file()
        assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",name)
        # File references in skill body must exist in standalone ZIP.
        refs=re.findall(r"`((?:references|scripts|assets)/[^`\s]+)`",actual)
        assert refs and all((root/r).is_file() for r in refs), (name,refs)
        assert (root/"references/cadre-reglementaire.md").is_file()
        file=D/f"{ident}_{name.replace('-','_')}_RC1.zip"
        with zipfile.ZipFile(file,"w") as z:
            for p in sorted(root.rglob("*")):
                if p.is_file() and "__pycache__" not in p.parts and p.suffix not in (".pyc",".pyo"):
                    add(z,f"{name}/{p.relative_to(root).as_posix()}",normalized(p))
        with tempfile.TemporaryDirectory() as tmp,zipfile.ZipFile(file) as z:
            assert z.testzip() is None
            assert {p.split("/")[0] for p in z.namelist()}=={name}
            assert all(".." not in Path(p).parts and not p.startswith("/") for p in z.namelist())
            z.extractall(tmp)
            ext=Path(tmp)/name
            expected={p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix not in (".pyc",".pyo")}
            actual_files={p.relative_to(ext).as_posix() for p in ext.rglob("*") if p.is_file()}
            assert expected==actual_files
            assert all((ext/p).read_bytes()==normalized(root/p) for p in expected)
            for test in sorted((ext/"scripts").glob("test_*.py")):
                subprocess.run([sys.executable,str(test)],check=True,cwd=ext,capture_output=True)
            for script, cases in examples.items():
                if (ext/"scripts"/script).exists():
                    for ex in cases:
                        r=subprocess.run([sys.executable,str(ext/"scripts"/script),str(ext/"assets"/ex)],check=True,cwd=ext,capture_output=True)
                        assert isinstance(json.loads(r.stdout),dict)
            print("ARCHIVE_PASS",name,len(expected))
        assets.append(file)
    for name in ["commun.py"]:
        copies=[normalized(P/n/"scripts"/name) for _,n in skills if (P/n/"scripts"/name).exists()]
        assert len(copies)==4 and all(c==copies[0] for c in copies)
    for pdf in ["Guide_installation_et_utilisation_Direction_regionale.pdf","Cas_pratique_Business_Review_Direction_regionale.pdf"]:
        assert (D/pdf).read_bytes().startswith(b"%PDF")
        assets.append(D/pdf)
    assets.append(D/"Notes_de_publication.md")
    pack=D/"Pack_Direction_regionale_RC1.zip"
    with zipfile.ZipFile(pack,"w") as z:
        for p in assets:add(z,p.name,p.read_bytes())
    with zipfile.ZipFile(pack) as z:
        assert z.testzip() is None and set(z.namelist())=={p.name for p in assets}
        for p in assets:assert z.read(p.name)==p.read_bytes()
    assets.append(pack)
    manifest={p.name:{"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"octets":p.stat().st_size} for p in sorted(assets)}
    (D/"empreintes.json").write_bytes((json.dumps(manifest,indent=2,ensure_ascii=False)+"\n").encode("utf-8"))
    print("DISTRIBUTION_PASS",len(assets))
if __name__=="__main__":main()
