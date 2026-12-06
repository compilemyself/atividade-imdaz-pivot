
from pathlib import Path

pasta = Path.cwd()
arquivo_md = pasta / "checklist.md"

# lê o checklist existente, caso exista
conteudo = arquivo_md.read_text(encoding="utf-8") if arquivo_md.exists() else ""

# identifica os nomes já registrados
registrados = {
    linha.split("] ", 1)[1]
    for linha in conteudo.splitlines()
    if linha.startswith("- [") and "] " in linha
}

# encontra arquivos .piv ainda não registrados
novos_arquivos = sorted(
    arquivo.name
    for arquivo in pasta.glob("*.piv")
    if arquivo.name not in registrados
)

# acrescenta os novos arquivos ao checklist
if novos_arquivos:
    if conteudo and not conteudo.endswith("\n"):
        conteudo += "\n"

    conteudo += "\n".join(
        f"- [ ] {nome}" for nome in novos_arquivos
    ) + "\n"

    arquivo_md.write_text(conteudo, encoding="utf-8")

print(f"{len(novos_arquivos)} novos arquivos adicionados.")