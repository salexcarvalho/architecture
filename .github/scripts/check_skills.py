"""Valida que todo skills/*/SKILL.md abre com frontmatter contendo name e description."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
erros = []
arquivos = sorted(ROOT.glob("skills/*/SKILL.md"))

for arq in arquivos:
    texto = arq.read_text(encoding="utf-8")
    rel = arq.relative_to(ROOT)
    if not texto.startswith("---\n"):
        erros.append(f"{rel}: não começa com '---'")
        continue
    fim = texto.find("\n---", 4)
    if fim == -1:
        erros.append(f"{rel}: frontmatter sem fechamento")
        continue
    cabecalho = texto[4:fim]
    for campo in ("name", "description"):
        if not re.search(rf"^{campo}:\s*\S", cabecalho, re.MULTILINE):
            erros.append(f"{rel}: campo '{campo}' ausente ou vazio")
    nome = re.search(r"^name:\s*(\S+)", cabecalho, re.MULTILINE)
    if nome and nome.group(1) != arq.parent.name:
        erros.append(f"{rel}: name '{nome.group(1)}' difere da pasta '{arq.parent.name}'")

if not arquivos:
    erros.append("nenhum skills/*/SKILL.md encontrado")

for e in erros:
    print(f"ERRO {e}")
print(f"{len(arquivos)} skills verificadas, {len(erros)} erro(s)")
sys.exit(1 if erros else 0)
