"""Rend le code et les journaux en HTML sombre (style éditeur / terminal), pour les captures du deck.

Usage : python3 -I slides/captures/rendus.py <dossier de sortie>
puis, pour chaque page, une capture WebKit sans fenêtre (Chrome sans fenêtre est interdit sur le poste de l'auteur) :
  npx playwright screenshot --browser webkit --viewport-size <largeur>,200 --full-page file://<page>.html <image>.png
(largeur : 1280 pour scenario-et-step, 820 pour html-avant-apres, 1060 pour les journaux CI).
Les extraits de journal viennent du job CI reference-cucumber-v2, run 45566605569 (gh run view --log), sans
horodatages ni pile d'appels. Les écrans de l'appli : copier docs/app (ou docs/app-v2) dans un dossier temporaire,
ajouter <script src="../etat.js"></script> après app.js, et ouvrir ?etat=panier ou ?etat=livraison (voir etat.js).
"""
import html, sys
from pathlib import Path
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
CSS = """
*{box-sizing:border-box}body{margin:0;background:#121416;padding:24px;font:22px/1.5 Menlo,ui-monospace,monospace;color:#e9e4d8;width:1280px}
.pane{background:#0b0c0d;border:1px solid #2c3034;border-radius:10px;overflow:hidden;margin-bottom:22px}
.pane:last-child{margin-bottom:0}
.bar{background:#1b1e21;color:#9a958a;font-size:17px;padding:10px 18px;display:flex;gap:10px;align-items:center;border-bottom:1px solid #2c3034}
.dot{width:12px;height:12px;border-radius:50%;background:#3a3f44;display:inline-block}
pre{margin:0;padding:18px 22px;white-space:pre;overflow:hidden}
.ln{color:#4c5257;display:inline-block;width:2.6em;text-align:right;margin-right:1em;user-select:none}
.kw{color:#c792ea}.str{color:#a5d6a7}.cm{color:#6b7177;font-style:italic}.tag{color:#82aaff}
.hl{background:#ffb000;color:#121416;border-radius:4px;padding:0 4px}
.hlr{background:#ff6b5b;color:#121416;border-radius:4px;padding:0 4px}
.ok{color:#7bd389}.ko{color:#ff6b5b}.skip{color:#6b7177}.dim{color:#9a958a}.am{color:#ffb000}
.note{color:#ffb000;font-size:18px;padding:0 22px 16px}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:22px}
"""
def page(nom, corps, largeur=1280):
    (OUT / f"{nom}.html").write_text(f"<!doctype html><html lang='fr'><head><meta charset='utf-8'><style>{CSS.replace('width:1280px', f'width:{largeur}px')}</style></head><body>{corps}</body></html>", encoding="utf-8")
def pane(titre, lignes, note=""):
    n = f"<div class='note'>{note}</div>" if note else ""
    return f"<div class='pane'><div class='bar'><span class='dot'></span><span class='dot'></span><span class='dot'></span>&nbsp;{titre}</div><pre>{lignes}</pre>{n}</div>"
def numerote(debut, lignes):
    return "\n".join(f"<span class='ln'>{debut+i}</span>{l}" for i, l in enumerate(lignes))

# A. Scénario Gherkin + step definition Java
gherkin = numerote(9, [
  "<span class='tag'>@attendu:passe</span>",
  "<span class='kw'>Scénario:</span> Ajouter un produit",
  "  <span class='kw'>Quand</span> <span class='hl'>j'ajoute \"Marteau\" au panier</span>",
  "  <span class='kw'>Alors</span> le panier contient 1 article",
  "  <span class='kw'>Et</span> le total est \"12,00 €\"",
])
java = numerote(94, [
  "<span class='tag'>@Quand</span>(<span class='str'>\"j'ajoute {string} au panier\"</span>)",
  "<span class='kw'>public void</span> jAjouteAuPanier(String produit) {",
  "    page.getByRole(AriaRole.BUTTON, <span class='kw'>new</span> Page.GetByRoleOptions()",
  "            .setName(<span class='hl'>\"Ajouter \" + produit + \" au panier\"</span>).setExact(<span class='kw'>true</span>)).click();",
  "}",
])
page("scenario-et-step", pane("features/panier.feature  ·  le scénario, lisible par le métier", gherkin)
     + pane("src/test/java/…/bddagent/Etapes.java  ·  sa step definition (Java + Playwright)", java,
            "↑ le sélecteur Playwright : il cherche le bouton par son nom pour les lecteurs d'écran (aria-label), invisible à l'écran"))

# B. HTML du bouton avant / après la refonte
v1 = ("&lt;<span class='kw'>button</span> type=<span class='str'>\"button\"</span>\n"
      "        data-produit=<span class='str'>\"Marteau\"</span>\n"
      "        aria-label=<span class='hlr'>\"Ajouter Marteau au panier\"</span>&gt;\n"
      "  Ajouter\n&lt;/<span class='kw'>button</span>&gt;")
v2 = ("&lt;<span class='kw'>button</span> type=<span class='str'>\"button\"</span> class=<span class='str'>\"qc-bouton\"</span>\n"
      "        data-article=<span class='str'>\"Marteau\"</span>\n"
      "        aria-label=<span class='hl'>\"Ajouter au panier : Marteau\"</span>&gt;\n"
      "  Ajouter\n&lt;/<span class='kw'>button</span>&gt;")
page("html-avant-apres", largeur=820, corps=pane("docs/app/index.html  ·  avant la refonte", v1)
     + pane("docs/app-v2/index.html  ·  après la refonte", v2,
            "À l'écran, le bouton affiche toujours « Ajouter ». Son nom caché (aria-label), celui que vise la step definition, a changé."))

# C. Cucumber vert sur l'appli d'origine (extrait réel du journal CI)
bar = "Journal de la CI · run 45566605569 · 25/11/2026"
c1 = "\n".join([
  "<span class='dim'>$ mvn -B test -Dapp.url=docs/app/index.html</span>",
  "",
  "<span class='tag'>@parcours:panier @attendu:passe</span>",
  "Scénario: Ajouter un produit   <span class='cm'># features/panier.feature:10</span>",
  "  <span class='ok'>✔</span> Soit je suis sur la page \"Catalogue\"",
  "  <span class='ok'>✔</span> Quand j'ajoute \"Marteau\" au panier",
  "  <span class='ok'>✔</span> Alors le panier contient 1 article",
  "  <span class='ok'>✔</span> Et le total est \"12,00 €\"",
])
page("cucumber-v1-vert", largeur=1060, corps=pane(bar + " · appli d'origine (docs/app)", c1))

# D. Cucumber rouge sur l'appli refondue (extrait réel du journal CI)
c2 = "\n".join([
  "<span class='dim'>$ mvn -B test -Dapp.url=docs/app-v2/index.html</span>",
  "",
  "<span class='tag'>@parcours:panier @attendu:passe</span>",
  "Scénario: Ajouter un produit   <span class='cm'># features/panier.feature:10</span>",
  "  <span class='ok'>✔</span> Soit je suis sur la page \"Catalogue\"",
  "  <span class='ko'>✘ Quand j'ajoute \"Marteau\" au panier</span>",
  "        <span class='ko'>com.microsoft.playwright.TimeoutError: Timeout 2000ms exceeded.</span>",
  "        - waiting for getByRole(AriaRole.BUTTON, …",
  "              .setName(<span class='hlr'>\"Ajouter Marteau au panier\"</span>).setExact(true))",
  "  <span class='skip'>↷ Alors le panier contient 1 article</span>",
  "  <span class='skip'>↷ Et le total est \"12,00 €\"</span>",
  "",
  "<span class='am'>### Robustesse Cucumber : 7 scénario(s) cassé(s) sur 17</span>",
  "<span class='am'>Scénarios justes qui passent encore : 4/11.</span>",
])
page("cucumber-v2-rouge", largeur=1060, corps=pane(bar + " · appli refondue (docs/app-v2)", c2))
print("ok")
