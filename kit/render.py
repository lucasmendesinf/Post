"""Gera as imagens PNG (1080x1350) dos posts do LigFlow e da Calutec.

Uso:
    python3 kit/render.py <pasta-do-post>

Renderiza cada arquivo .html da pasta (em ordem alfabetica) para um .png
de mesmo nome. Os HTML seguem os modelos de kit/modelos/ e usam os
marcadores {{LOGO}} / {{LOGO_TRANSPARENTE}} / {{LOGO_CLARO}} (LigFlow;
{{LOGO_CLARO}} e a logo com "LIG" escuro, para fundo branco) e
{{LOGO_CALUTEC}} / {{LOGO_CALUTEC_TRANSPARENTE}} no lugar do caminho
das logos. A fonte Saira e injetada a partir de kit/fontes/, sem
depender do Google Fonts.

Requer: pip install playwright (e um Chrome/Chromium instalado).
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

KIT = Path(__file__).resolve().parent
LOGO = KIT / "logo-ligflow.png"
LOGO_CALUTEC = KIT / "logo-calutec.png"
LOGO_TRANSP = KIT / "logo-ligflow-transparente.png"
LOGO_CLARO = KIT / "logo-ligflow-fundo-claro.png"
LOGO_CALUTEC_TRANSP = KIT / "logo-calutec-transparente.png"
FONTES = KIT / "fontes"
# Fontes dos estilos visuais (kit/modelos/ligflow/estilos/). Saira segue nos modelos classicos.
EXTRAS = [
    ("Anton", 400, "normal", "anton-latin-400-normal.woff2"),
    ("Inter", 400, "normal", "inter-latin-400-normal.woff2"),
    ("Inter", 600, "normal", "inter-latin-600-normal.woff2"),
    ("Inter", 800, "normal", "inter-latin-800-normal.woff2"),
    ("DM Serif Display", 400, "normal", "dm-serif-display-latin-400-normal.woff2"),
    ("DM Serif Display", 400, "italic", "dm-serif-display-latin-400-italic.woff2"),
    ("Bangers", 400, "normal", "bangers-latin-400-normal.woff2"),
    ("Press Start 2P", 400, "normal", "press-start-2p-latin-400-normal.woff2"),
    ("Caveat Brush", 400, "normal", "caveat-brush-latin-400-normal.woff2"),
    ("Overpass", 400, "normal", "overpass-latin-400-normal.woff2"),
    ("Overpass", 700, "normal", "overpass-latin-700-normal.woff2"),
    ("Overpass", 900, "normal", "overpass-latin-900-normal.woff2"),
    ("JetBrains Mono", 400, "normal", "jetbrains-mono-latin-400-normal.woff2"),
    ("JetBrains Mono", 700, "normal", "jetbrains-mono-latin-700-normal.woff2"),
    ("JetBrains Mono", 800, "normal", "jetbrains-mono-latin-800-normal.woff2"),
]
CHROME_CANDIDATOS = ["/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"]


def font_css() -> str:
    css = ""
    for peso in (500, 600, 700, 800, 900):
        for estilo in ("normal", "italic"):
            f = FONTES / f"saira-latin-{peso}-{estilo}.woff2"
            css += (f"@font-face{{font-family:Saira;font-weight:{peso};font-style:{estilo};"
                    f"src:url('file://{f}') format('woff2')}}\n")
    for familia, peso, estilo, arq in EXTRAS:
        css += (f"@font-face{{font-family:'{familia}';font-weight:{peso};font-style:{estilo};"
                f"src:url('file://{FONTES / arq}') format('woff2')}}\n")
    return css


def fontes_com_problema(page) -> list:
    """Carrega todas as fontes do kit e devolve as que falharam."""
    return page.evaluate("""async () => {
        const ruins = [];
        for (const f of document.fonts) {
            try { await f.load(); } catch (e) { ruins.push(f.family); }
        }
        await document.fonts.ready;
        return ruins;
    }""")


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    pasta = Path(sys.argv[1]).resolve()
    paginas = sorted(pasta.glob("*.html"))
    if not paginas:
        sys.exit(f"Nenhum .html em {pasta}")

    chrome = next((c for c in CHROME_CANDIDATOS if Path(c).exists()), None)
    css = font_css()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=chrome, args=["--allow-file-access-from-files"])
        page = browser.new_page(viewport={"width": 1080, "height": 1350})
        for html in paginas:
            fonte = html.read_text(encoding="utf-8")
            marcadores = {"{{LOGO_CLARO}}": LOGO_CLARO, "{{LOGO_CALUTEC_TRANSPARENTE}}": LOGO_CALUTEC_TRANSP, "{{LOGO_TRANSPARENTE}}": LOGO_TRANSP,
                          "{{LOGO_CALUTEC}}": LOGO_CALUTEC, "{{LOGO}}": LOGO}
            resto = fonte
            for m in marcadores:
                resto = resto.replace(m, "")
            if "{{" in resto:
                sys.exit(f"{html.name}: ainda tem marcador {{{{...}}}} sem preencher")
            for m, arq in marcadores.items():
                fonte = fonte.replace(m, f"file://{arq}")
            fonte = fonte.replace("</head>", f"<style>{css}</style></head>", 1)
            tmp = html.with_suffix(".render.tmp.html")
            tmp.write_text(fonte, encoding="utf-8")
            page.goto(f"file://{tmp}")
            ruins = fontes_com_problema(page)
            if ruins:
                sys.exit(f"{html.name}: fonte nao carregou: {', '.join(ruins)}")
            page.wait_for_timeout(300)
            png = html.with_suffix(".png")
            page.screenshot(path=str(png), clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
            tmp.unlink()
            print(f"ok  {png}")
        browser.close()


if __name__ == "__main__":
    main()
