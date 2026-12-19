"""Instala (o actualiza) la skill editar-anuncios en este computador. Lo abre instalar.bat / instalar.command."""
import filecmp
import shutil
import sys
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ORIGEN = AQUI / "skills" / "editar-anuncios"
CLAUDE = Path.home() / ".claude"
DEST = CLAUDE / "skills" / "editar-anuncios"

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass


def main():
    print("Instalando editar-anuncios…")
    if not ORIGEN.exists():
        sys.exit("No encuentro la carpeta 'skills' junto a este instalador. Descomprime todo el zip.")
    respaldo = CLAUDE / "respaldos-skills" / f"editar-anuncios-{datetime.now():%Y%m%d-%H%M%S}"
    nuevos = guardados = 0
    for src in sorted(ORIGEN.rglob("*")):
        rel = src.relative_to(ORIGEN)
        if src.is_dir() or "__pycache__" in rel.parts:
            continue
        dst = DEST / rel
        if dst.exists():
            if filecmp.cmp(src, dst, shallow=False):
                continue
            (respaldo / rel).parent.mkdir(parents=True, exist_ok=True)   # puede tener reglas que Claude aprendió contigo
            shutil.copy2(dst, respaldo / rel)
            guardados += 1
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        nuevos += 1
    print(f"  Skill en {DEST} ({nuevos} archivos nuevos o actualizados)")
    if guardados:
        print(f"  Tu versión anterior de {guardados} archivos quedó en {respaldo}")
        print("  Si Claude ya había aprendido reglas contigo, pídele que las pase de ahí a la versión nueva.")

    if not (CLAUDE / "skills" / "editar-videos").exists():
        print("\n  FALTA la skill editar-videos, que trae las herramientas de CapCut:")
        print("  https://github.com/lichtnicolasoficial-hub/kit-editar-videos-ia")
        print("  Sin ella, Claude conoce las reglas, pero no puede armar el proyecto.")
    if shutil.which("ffmpeg") is None:
        print("\n  ffmpeg no está instalado: el revisor no podrá medir si una palabra quedó cortada.")
    print("\nLISTO. Abre Claude Code y escribe:  /editar-anuncios")


if __name__ == "__main__":
    main()
