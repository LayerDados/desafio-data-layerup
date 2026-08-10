#!/usr/bin/env python3
"""
Regenera design-system/preview.html como arquivo autocontido.

O preview embute uma cópia de styles.css + app-primitives.css num bloco
<style>, para funcionar ao ser aberto solto, sem servidor e sem os arquivos
irmãos por perto. A fonte de verdade continuam sendo os dois arquivos .css.

Rodar sempre que qualquer um deles mudar:
    python3 scripts/build_preview.py
"""

import pathlib
import re
import sys

DS = pathlib.Path(__file__).resolve().parent.parent / "design-system"


def main() -> None:
    base = (DS / "styles.css").read_text(encoding="utf-8")
    app = (DS / "app-primitives.css").read_text(encoding="utf-8")
    preview = DS / "preview.html"
    html = preview.read_text(encoding="utf-8")

    # O @import de fontes precisa ser a primeira regra dentro do <style>.
    match = re.search(r"@import url\('[^']+'\);", base)
    if not match:
        sys.exit("erro: @import de fontes nao encontrado em styles.css")
    font_import = match.group(0)
    css = "\n\n".join(
        [font_import, base.replace(font_import, "").strip(), app.strip()]
    )

    start, end = html.find("<style>"), html.find("</style>")
    if start == -1 or end == -1:
        sys.exit("erro: bloco <style> nao encontrado em preview.html")

    preview.write_text(
        html[:start] + f"<style>\n{css}\n" + html[end:], encoding="utf-8"
    )
    print(f"preview.html regenerado - {len(css)} chars de CSS embutidos")


if __name__ == "__main__":
    main()
