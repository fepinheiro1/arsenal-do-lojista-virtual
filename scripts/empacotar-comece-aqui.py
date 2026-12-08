"""Cria o ZIP instalável do Arsenal — Comece aqui."""

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("saida", type=Path, help="Caminho do novo arquivo ZIP")
    args = parser.parse_args()

    raiz = Path(__file__).resolve().parents[1]
    pasta = raiz / "arsenal-comece-aqui"
    catalogo = sorted(raiz.glob("[0-9][0-9]-*/*/SKILL.md"))
    if not catalogo:
        parser.error("Nenhuma skill especializada encontrada no repositório")

    with ZipFile(args.saida, "x", compression=ZIP_DEFLATED) as pacote:
        for nome in ("SKILL.md", "prompt.md", "exemplo.md"):
            pacote.write(pasta / nome, f"{pasta.name}/{nome}")
        for skill in catalogo:
            caminho = skill.relative_to(raiz).as_posix()
            pacote.write(skill, f"{pasta.name}/referencias/{caminho}")

    print(f"{args.saida} — Comece aqui e {len(catalogo)} ferramentas")


if __name__ == "__main__":
    main()
