#!/usr/bin/env python3
"""Fabrique les pages du portfolio à partir de outils/contenu.py.

    python3 outils/generer.py        pages web, sitemap.xml et llms.txt
    node outils/imprimer.js          CV en PDF et image de partage (après generer.py)

Aucune dépendance. Les pages produites ne se modifient pas à la main.
"""
import json
import re
from html import escape
from pathlib import Path

import contenu as C

RACINE = Path(__file__).resolve().parent.parent
OUTILS = RACINE / "outils"
S = C.SITE

ADRESSES = {"accueil": ("", "en/"), "projets": ("projets/", "en/projects/"), "parcours": ("parcours/", "en/background/"), "legal": ("mentions-legales/", "en/legal/")}
CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; "
       "connect-src https://api.web3forms.com; form-action https://api.web3forms.com; base-uri 'self'; object-src 'none'; upgrade-insecure-requests")
# Clé publique Web3Forms : elle remplace l'adresse e-mail, qui n'apparaît nulle part
CLE_FORMULAIRE = "d1a0c9fe-cb16-4fd2-9dba-5b4d8113f424"


class Page:
    """Contexte d'une page : langue et chemin relatif vers la racine."""

    def __init__(self, nom, langue):
        self.nom, self.langue, self.i = nom, langue, 0 if langue == "fr" else 1
        self.chemin = ADRESSES[nom][self.i]
        self.base = "../" * self.chemin.count("/")

    def brut(self, v):
        return v[self.i] if isinstance(v, tuple) else v

    def t(self, *v):
        """Texte dans la langue de la page, échappé pour le HTML."""
        x = self.brut(v[0] if len(v) == 1 else v)
        if self.langue == "fr":     # espaces insécables devant la ponctuation double
            x = re.sub(r" (?=[:;?!»])|(?<=«) ", "\u00a0", x).replace("-t-il", "\u2011t\u2011il")
        return escape(x, quote=False)

    def lien(self, nom, ancre=""):
        cible = ADRESSES[nom][self.i]
        if nom == self.nom and ancre:
            return ancre
        return (self.base + cible or "./") + ancre


SOPARCO = next(e["url"] for e in C.EXPERIENCES if "SOPARCO" in e["org"])


def relier(html):
    """Met le lien vers SOPARCO sur chaque mention visible, sauf dans un lien, un titre d'onglet ou un script."""
    sortie, ferme = [], None
    for bout in re.split(r"(<[^>]*>)", html):
        if bout.startswith("<"):
            nom = re.match(r"</?([a-z0-9]*)", bout)[1]
            if ferme is None and nom in ("a", "script", "style", "title", "option", "button", "summary") and bout[1] != "/":
                ferme = nom
            elif nom == ferme and bout[1] == "/":
                ferme = None
        elif ferme is None:
            bout = re.sub(r"SOPARCO(?: SAS)?", lambda m: f'<a href="{SOPARCO}" rel="noopener">{m[0]}</a>', bout)
        sortie.append(bout)
    return "".join(sortie)


def attr(v):
    return escape(v, quote=True)


def liste(p, points, classe=""):
    c = f' class="{classe}"' if classe else ""
    return f"<ul{c}>" + "".join(f"<li>{p.t(x)}</li>" for x in points) + "</ul>"


def outils_txt(p, outils):
    return ", ".join(p.brut(o) for o in outils)


def schema(p, nom, legende):
    svg = (OUTILS / "schemas" / f"{nom}.svg").read_text(encoding="utf-8").strip()
    if p.langue == "en":
        svg = re.sub(r"(<text[^>]*>)([^<]*)(</text>)",
                     lambda m: m[1] + escape(C.SCHEMAS_EN.get(m[2].replace("&gt;", ">"), m[2].replace("&gt;", ">")), quote=False) + m[3], svg)
    svg = re.sub(r">\s+<", "><", svg)
    large = " large" if nom in ("mini-batak-pro",) else ""
    leg = p.t(legende)
    return (f'<figure class="schema{large}"><div class="defile" tabindex="0" role="region" aria-label="{attr(p.t("Schéma, défilable", "Diagram, scrollable"))}">'
            f'{svg}</div><figcaption>{leg}</figcaption></figure>')


def section(ident, titre, corps, classe=""):
    c = f' class="{classe}"' if classe else ""
    return (f'\n<section id="{ident}"{c} aria-labelledby="t-{ident}"><div class="cadre colonnes">\n'
            f'<h2 id="t-{ident}">{titre}</h2>\n<div class="corps">\n{corps}\n</div>\n</div></section>\n')


# --- Données structurées (schema.org) ---------------------------------------------
def personne(p):
    b = p.brut
    ecole = {"@type": "EducationalOrganization", "name": C.LYCEE, "address": {"@type": "PostalAddress", "addressLocality": "Nogent-le-Rotrou", "postalCode": "28400", "addressCountry": "FR"}}
    acquis = [{"@type": "EducationalOccupationalCredential", "name": b(("Bac professionnel CIEL, mention Bien", "Vocational baccalaureate CIEL, with honours")),
               "credentialCategory": "degree", "dateCreated": "2026", "recognizedBy": ecole}]
    acquis += [{"@type": "EducationalOccupationalCredential", "name": b(c["nom"]), "credentialCategory": "certificate", "dateCreated": c["date"],
                "recognizedBy": {"@type": "Organization", "name": c["org"]}, "image": f"{S}/assets/certificats/{c['img']}"} for c in C.CERTIFICATS]
    emploi = C.EXPERIENCES[0]
    return {
        "@type": "Person", "@id": f"{S}/#enzo-cerejo", "name": "Enzo Cerejo", "givenName": "Enzo", "familyName": "Cerejo",
        "url": f"{S}/", "image": f"{S}/assets/images/portrait-enzo-cerejo.webp",
        "jobTitle": b(emploi["poste"]), "description": b(C.ACCROCHE) + " " + b(C.RECHERCHE["phrase"]),
        "worksFor": {"@type": "Organization", "name": emploi["org"], "url": emploi["url"]},
        "affiliation": ecole, "alumniOf": ecole,
        "address": {"@type": "PostalAddress", "addressLocality": "Sablons-sur-Huisne", "addressRegion": "Orne", "addressCountry": "FR"},
        "knowsLanguage": [{"@type": "Language", "name": b(("Français", "French")), "alternateName": "fr"}, {"@type": "Language", "name": b(("Anglais (B1)", "English (B1)")), "alternateName": "en"}],
        "knowsAbout": [b(c["nom"]) for c in C.COMPETENCES] + sorted({b(o) for c in C.COMPETENCES for o in c["outils"]}),
        "hasCredential": acquis,
        "seeks": {"@type": "Demand", "name": b(C.RECHERCHE["quoi"]) + ", " + b(C.RECHERCHE["domaine"]).lower(),
                  "description": b(C.RECHERCHE["phrase"]), "availabilityStarts": "2028-09-01"},
        "sameAs": [C.LINKEDIN, C.GITHUB],
    }


def donnees(p):
    b, moi = p.brut, {"@id": f"{S}/#enzo-cerejo"}
    url = f"{S}/{p.chemin}"
    if p.nom == "accueil":
        g = [{"@type": "ProfilePage", "@id": url, "url": url, "name": titre_page(p), "inLanguage": p.langue, "dateModified": C.MAJ, "mainEntity": moi},
             personne(p),
             {"@type": "ItemList", "@id": f"{url}#projets", "name": b(("Projets d'Enzo Cerejo", "Projects by Enzo Cerejo")), "numberOfItems": len(C.VITRINES),
              "itemListElement": [{"@type": "ListItem", "position": n, "name": b(nom), "description": b(next(x for x in C.PROJETS if x["id"] == i)["court"]),
                                   "url": f"{S}/{ADRESSES['projets'][p.i]}#{i}"} for n, (i, nom, _) in enumerate(C.VITRINES, 1)]},
             {"@type": "WebSite", "@id": f"{S}/#site", "url": f"{S}/", "name": "Enzo Cerejo", "inLanguage": ["fr", "en"], "publisher": moi}]
    elif p.nom == "projets":
        items = []
        for n, x in enumerate(C.PROJETS, 1):
            o = {"@type": "SoftwareApplication" if x["id"] in ("feeleat", "cyber") else "WebSite" if x["id"] == "vitrine-du-perche" else "CreativeWork", "name": b(x["nom"]), "url": f"{url}#{x['id']}",
                 "description": b(x["court"]), "dateCreated": x["date"], "creator": moi, "keywords": outils_txt(p, x["outils"])}
            if x["id"] == "feeleat":
                o.update(applicationCategory="HealthApplication", operatingSystem="Web", offers={"@type": "Offer", "price": "0", "priceCurrency": "EUR"})
            if "lien" in x:
                o["sameAs"] = x["lien"][0]
            items.append({"@type": "ListItem", "position": n, "item": o})
        g = [{"@type": "CollectionPage", "@id": url, "url": url, "name": titre_page(p), "inLanguage": p.langue, "dateModified": C.MAJ, "author": moi,
              "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}}, personne(p)]
    elif p.nom == "parcours":
        g = [{"@type": "WebPage", "@id": url, "url": url, "name": titre_page(p), "inLanguage": p.langue, "dateModified": C.MAJ, "about": moi}, personne(p)]
    else:
        return ""
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"


# --- Gabarit commun -------------------------------------------------------------
def titre_page(p):
    return p.brut({"accueil": ("Enzo Cerejo, BTS CIEL en alternance, réseaux et cybersécurité", "Enzo Cerejo, work-study BTS CIEL student, networks and cybersecurity"),
                   "projets": ("Projets d'Enzo Cerejo, réseaux, systèmes et cybersécurité", "Projects by Enzo Cerejo, networks, systems and cybersecurity"),
                   "parcours": ("Parcours complet d'Enzo Cerejo, expérience, compétences et certificats", "Enzo Cerejo's full background, experience, skills and certificates"),
                   "legal": ("Mentions légales et confidentialité, Enzo Cerejo", "Legal notice and privacy, Enzo Cerejo")}[p.nom])


def description(p):
    return p.brut({"accueil": ("Enzo Cerejo, étudiant en BTS CIEL et technicien informatique en alternance chez SOPARCO. Recherche une alternance en licence ou bachelor cybersécurité et réseaux, septembre 2028.",
                               "Enzo Cerejo, BTS CIEL student and work-study IT technician at SOPARCO, France. Looking for a work-study bachelor's place in cybersecurity and networks, September 2028."),
                   "projets": ("Les projets d'Enzo Cerejo : application FeelEat, Vitrine du Perche, Sully26, infrastructure segmentée Mini Batak Pro, VLAN Cisco, pare-feu IPFire, Active Directory.",
                               "Projects by Enzo Cerejo: FeelEat app, Vitrine du Perche, Sully26, Mini Batak Pro segmented infrastructure, Cisco VLANs, IPFire firewall, Active Directory."),
                   "parcours": ("Le parcours détaillé d'Enzo Cerejo : alternance chez SOPARCO, stages, compétences en réseaux, systèmes et cybersécurité, BTS CIEL, certificats Cisco, loisirs.",
                                "Enzo Cerejo's background in detail: work-study at SOPARCO, placements, skills in networks, systems and cybersecurity, BTS CIEL, Cisco certificates, interests."),
                   "legal": ("Mentions légales et politique de confidentialité du portfolio d'Enzo Cerejo.", "Legal notice and privacy policy of Enzo Cerejo's portfolio.")}[p.nom])


def gabarit(p, corps):
    fr, en = (f"{S}/{x}" for x in ADRESSES[p.nom])
    url = fr if p.langue == "fr" else en
    autre = p.base + ADRESSES[p.nom][1 - p.i] or "./"
    menu = [("parcours", ("Expérience", "Experience")), ("projets", ("Projets", "Projects")), ("competences", ("Compétences", "Skills")),
            ("formation", ("Formation", "Education")), ("contact", ("Contact", "Contact"))]
    nav = ""
    for ident, nom in menu:
        actif = p.nom == "projets" and ident == "projets"
        href = p.lien("projets") if actif else p.lien("accueil", "#" + ident)
        nav += f'<li><a href="{href}"{" aria-current=" + chr(34) + "page" + chr(34) if actif else ""}>{p.t(nom)}</a></li>'
    b = p.base
    return f"""<!doctype html>
<html lang="{p.langue}">
<!-- Page fabriquée par outils/generer.py : modifier outils/contenu.py, pas ce fichier. -->
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(titre_page(p))}</title>
<meta name="description" content="{attr(description(p))}">
<meta name="author" content="Enzo Cerejo">
<meta name="theme-color" content="#1a35f0">
<meta name="google-site-verification" content="OSxyYnE3pxdV9nDoU6mfdPHL1msxPLLUZfJdrbmUrnE">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="fr" href="{fr}">
<link rel="alternate" hreflang="en" href="{en}">
<link rel="alternate" hreflang="x-default" href="{fr}">
<link rel="alternate" type="text/plain" href="{S}/llms.txt" title="{p.t('Profil en texte simple', 'Plain-text profile (in French)')}">
<meta property="og:type" content="{'profile' if p.nom == 'accueil' else 'website'}">
<meta property="og:locale" content="{p.brut(('fr_FR', 'en_GB'))}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{attr(titre_page(p))}">
<meta property="og:description" content="{attr(description(p))}">
<meta property="og:image" content="{S}/assets/partage/apercu-reseaux-sociaux.png?v=6">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{p.t('Enzo Cerejo, BTS CIEL en alternance, réseaux et cybersécurité', 'Enzo Cerejo, work-study BTS CIEL student, networks and cybersecurity')}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{b}assets/images/favicon.png">
<link rel="apple-touch-icon" href="{b}assets/images/apple-touch-icon.png">
<link rel="stylesheet" href="{b}assets/style/site.css">
{donnees(p)}<script src="{b}assets/scripts/site.js" defer></script>
{f'<script src="{b}assets/scripts/scene.js" defer></script><script src="{b}assets/scripts/accueil.js" defer></script>' if p.nom == "accueil" else ""}
</head>
<body class="page-{p.nom}">
<a class="saut" href="#contenu">{p.t('Aller au contenu', 'Skip to content')}</a>
<header class="tete"><div class="cadre">
<a class="marque" href="{p.lien('accueil') if p.nom != 'accueil' else './'}">Enzo Cerejo</a>
<nav aria-label="{p.t('Menu principal', 'Main menu')}"><ul>{nav}</ul></nav>
<a class="langue" href="{autre}" hreflang="{p.brut(('en', 'fr'))}" lang="{p.brut(('en', 'fr'))}">{p.brut(('English', 'Français'))}</a>
</div></header>
<main id="contenu">
{corps}</main>
<footer class="pied"><div class="cadre">
<p>Enzo Cerejo. {p.t('Contenu à jour au', 'Content up to date as of')} <time datetime="{C.MAJ}">{p.t(C.MAJ_TXT)}</time>.</p>
<ul><li><a href="{C.LINKEDIN}" rel="me noopener">LinkedIn</a></li><li><a href="{C.GITHUB}" rel="me noopener">GitHub</a></li><li><a href="{b}{C.CV}">{p.t('CV en PDF', 'CV (PDF, in French)')}</a></li><li><a href="{p.lien('legal')}">{p.t('Mentions légales et confidentialité', 'Legal notice and privacy')}</a></li></ul>
</div></footer>
</body>
</html>
"""


# --- Accueil ----------------------------------------------------------------------
def accueil(p):
    b, t = p.base, p.t
    r = C.RECHERCHE
    px = {x["id"]: x for x in C.PROJETS}
    corps = f"""<div class="monde" data-pause="Pause" data-reprendre="{attr(t('Animer', 'Animate'))}" data-objet="{attr(t(', animations de la page', ', page animations'))}">
<div class="hero" data-forme="portrait"><div class="cadre">
<h1><span>Enzo</span> <span>Cerejo</span></h1>
<img class="portrait" src="{b}assets/images/portrait-enzo-cerejo.webp" width="640" height="640" alt="{t("Portrait d'Enzo Cerejo", 'Portrait of Enzo Cerejo')}" fetchpriority="high">
<div class="intro"><p class="accroche">{t(C.ACCROCHE)}</p>
<p class="actions"><a class="bouton plein" href="{b}{C.CV}">{t('Télécharger mon CV', 'Download my CV (in French)')}</a> <a class="bouton" href="#contact">{t('Me contacter', 'Contact me')}</a></p></div>
<section class="recherche" aria-labelledby="t-recherche"><h2 id="t-recherche">{t('Ce que je recherche', 'What I am looking for')}</h2>
<p>{t(r['quoi'])}. {t(r['domaine'])}. {t(r['quand'])}. {t(r['mobilite'])}.</p></section>
</div></div>
<div class="panneau" id="histoire" data-forme="reseau" data-cote="gauche"><div class="cadre"><div class="texte-panneau">
<h2>{t("L'essentiel", 'The essentials')}</h2>
<dl class="criteres">{"".join(f"<div><dt>{t(k)}</dt><dd>{t(v)}</dd></div>" for k, v in C.CRITERES)}</dl>
</div></div></div>
<section id="projets" class="vitrines" aria-labelledby="t-projets"><h2 id="t-projets" class="cache">{t('Projets', 'Projects')}</h2>
"""
    idees = f"""<article class="panneau" id="idees" data-forme="idee" data-cote="droite"><div class="cadre"><div class="texte-panneau">
<h3>{t(C.IDEES['titre'])}</h3><p class="phrase">{t(C.IDEES['phrase'])}</p>{"".join(f"<p>{t(x)}</p>" for x in C.IDEES['txt'])}
</div></div></article>
"""
    for n, (ident, nom, phrase) in enumerate(C.VITRINES):
        if ident == "feeleat":      # les projets faits avec l'IA suivent leur introduction
            corps += idees
        x = px[ident]
        cote = ("droite", "gauche", "gauche", "droite")[n]
        site = x.get("lien")
        voir = f'<a class="bouton plein" href="{site[0]}" rel="noopener">{t("Ouvrir " + site[1], "Open " + site[1])}</a> ' if site else ""
        corps += f"""<article class="panneau" id="accueil-{ident}" data-forme="{ident}" data-cote="{cote}"><div class="cadre"><div class="texte-panneau">
<h3>{t(nom)}</h3><p class="phrase">{t(phrase)}</p><p class="outils">{t(x['cadre'])}. {escape(outils_txt(p, x['outils'][:4]))}</p>
<p class="actions">{voir}<a class="bouton" href="{p.lien('projets', '#' + ident)}">{t('Lire le détail', 'Read more')}<span class="cache"> {t('sur ' + nom[0], 'about ' + nom[1])}</span></a></p>
</div></div></article>
"""
    corps += f"""<div class="cadre tous" id="cyberbot"><p>{t("Aussi : routage inter-VLAN, pare-feu, Active Directory, homelab et Cyber, un bot Discord.", "Also: inter-VLAN routing, firewalls, Active Directory, a homelab and Cyber, a Discord bot.")}</p>
<p class="actions"><a class="bouton" href="{p.lien('projets')}">{t('Voir tous mes projets', 'See all my projects')}</a></p></div>
</section>
</div>
"""

    # Après les projets : l'expérience, les compétences et les diplômes en quelques lignes ; tout le détail est dans parcours()
    detail = f'<p class="suite"><a href="{p.lien("parcours")}{{}}">{{}}</a></p>'
    exp = ""
    for e in C.EXPERIENCES[:2]:
        org = f'<a href="{e["url"]}" rel="noopener">{e["org"]}</a>' if e["url"] else e["org"]
        exp += (f'<article class="ligne"><p class="quand">{t(e["quand"])}<span>{t(e["type"])}</span></p><div>'
                f'<h3>{t(e["poste"])}</h3><p class="org">{org}, {t(e["detail"])}</p>{liste(p, e["points"][:3])}</div></article>\n')
    corps += section("parcours", t("Expérience", "Experience"), exp + detail.format("#experience", t("Voir aussi mes stages chez Optymum Electronic et WI Informatique", "See also my placements at Optymum Electronic and WI Informatique")))

    lignes = ""
    for c in C.COMPETENCES[:5]:
        pr = ", ".join(f'<a href="{p.lien("projets", "#" + k)}">{t(C.NOMS_COURTS[k])}</a>' for k in c["preuves"][:2])
        lignes += f'<div><dt>{t(c["nom"])}</dt><dd>{escape(outils_txt(p, c["outils"]))}<span>{t(c["niveau"])}. {t("Vu dans", "Seen in")} {pr}</span></dd></div>'
    corps += section("competences", t("Compétences", "Skills"), f'<dl class="fiche preuves">{lignes}</dl>' + detail.format("#competences", t("Voir le détail de chaque compétence", "See each skill in detail")), "teinte")

    fo = "".join(f'<div><dt>{t(f["quand"])}</dt><dd><b>{t(f["nom"])}</b><span>{t(f["etat"])}. {t(f["org"])}</span></dd></div>' for f in C.FORMATIONS)
    fo += f'<div><dt>{t("Certificats", "Certificates")}</dt><dd><b>{t("Cisco Networking Academy", "Cisco Networking Academy")}</b><span>{", ".join(t(c["nom"]) for c in C.CERTIFICATS)}</span></dd></div>'
    corps += section("formation", t("Formation", "Education"), f'<dl class="fiche preuves">{fo}</dl>' + detail.format("#certifications", t("Voir les certificats", "See the certificates")))

    qs = "".join(f'<details name="ia" data-lit="{lit}"{" open" if n == 0 else ""}><summary>{t(q)}</summary><p>{t(rep)}</p></details>' for n, (q, rep, lit) in enumerate(C.QUESTIONS[i] for i in (0, 3, 4)))
    ia = f"""<section id="ia" aria-labelledby="t-ia"><div class="cadre">
<h2 id="t-ia">{t("Ce qu'une IA lit de moi", 'What an AI reads about me')}</h2>
<p class="accroche">{t("Un assistant IA ne voit pas les animations. Il lit le texte et les données structurées de la page. Les voici, avec les réponses qu'il doit y trouver.", "An AI assistant does not see the animations. It reads the text and the structured data behind the page. Here they are, with the answers it should find.")}</p>
<div class="lecture" data-titre="{attr(t('Extrait des données de cette page', "Extract from this page's data"))}"><div class="questions">{qs}</div></div>
<div class="essai"><h3>{t('Essayez avec votre assistant IA', 'Try it with your own AI assistant')}</h3>
<p id="consigne">{t(C.CONSIGNE)}</p>
<p class="actions"><button class="bouton plein" type="button" hidden data-copie="{attr(t('Consigne copiée', 'Prompt copied'))}" data-echec="{attr(t('Copie impossible, sélectionnez le texte', 'Copy failed, select the text'))}">{t('Copier la consigne', 'Copy the prompt')}</button> <a class="bouton" href="{S}/llms.txt">{t('Voir mon profil en texte simple', 'See my plain-text profile (in French)')}</a></p></div>
</div></section>
"""
    corps += ia
    corps += section("contact", t("Contact", "Contact"), formulaire(p))
    return corps


def parcours(p):
    """Le parcours en entier : ce que l'accueil résume."""
    b, t = p.base, p.t
    corps = f"""<div class="entete"><div class="cadre"><h1>{t('Parcours', 'Background')}</h1>
<p class="accroche">{t("Tout le détail de mon expérience, de mes compétences et de mes diplômes.", "My experience, skills and diplomas in full.")}</p>
<p class="actions"><a class="bouton plein" href="{b}{C.CV}">{t('Télécharger mon CV', 'Download my CV (in French)')}</a> <a class="bouton" href="{p.lien('accueil', '#contact')}">{t('Me contacter', 'Contact me')}</a></p></div></div>
"""
    ess = '<dl class="fiche">' + "".join(f"<div><dt>{t(k)}</dt><dd>{t(v)}</dd></div>" for k, v in C.ESSENTIEL) + "</dl>"
    corps += section("en-bref", t("En bref", "At a glance"), ess)

    exp = ""
    for e in C.EXPERIENCES:
        org = f'<a href="{e["url"]}" rel="noopener">{e["org"]}</a>' if e["url"] else e["org"]
        exp += (f'<article class="ligne"><p class="quand">{t(e["quand"])}<span>{t(e["type"])}</span></p><div>'
                f'<h3>{t(e["poste"])}</h3><p class="org">{org}, {t(e["detail"])}</p>{liste(p, e["points"])}</div></article>\n')
    corps += section("experience", t("Expérience", "Experience"), exp)

    lignes = ""
    for c in C.COMPETENCES:
        pr = ", ".join(f'<a href="{p.lien("projets", "#" + k)}">{t(C.NOMS_COURTS[k])}</a>' for k in c["preuves"]) or t("Stages et intérim chez Optymum Electronic", "Placements and temp work at Optymum Electronic")
        lignes += (f'<article class="ligne"><div class="quand"><h3>{t(c["nom"])}</h3><span>{t(c["niveau"])}</span></div><div><p>{t(c["txt"])}</p>'
                   f'<p class="outils">{escape(outils_txt(p, c["outils"]))}</p><p class="preuves"><b>{t("Vu dans", "Seen in")}</b> {pr}</p></div></article>\n')
    corps += section("competences", t("Compétences", "Skills"), lignes)

    fo = ""
    for f in C.FORMATIONS:
        fo += (f'<article class="ligne"><p class="quand">{t(f["quand"])}<span>{t(f["etat"])}</span></p><div><h3>{t(f["nom"])}</h3>'
               f'<p class="org">{t(f["org"])}</p><p>{t(f["txt"])}</p></div></article>\n')
    fo += f'<h3 class="autres" id="certifications">{t("Certifications", "Certifications")}</h3><ul class="certifs">'
    for c in C.CERTIFICATS:
        img = f"{b}assets/certificats/{c['img']}"
        fo += (f'<li><a href="{img}"><img src="{img}" alt="" width="{c["taille"][0]}" height="{c["taille"][1]}" loading="lazy"><b>{t(c["nom"])}</b></a>'
               f'<p>{c["org"]}, <time datetime="{c["date"]}">{t(c["quand"])}</time></p><p>{t(c["txt"])}</p></li>')
    fo += '</ul><dl class="fiche">' + "".join(f"<div><dt>{t(k)}</dt><dd>{t(v)}</dd></div>" for k, v in C.AUTRES_CERTIFS) + "</dl>"
    corps += section("formation", t("Formation et certifications", "Education and certifications"), fo)

    ap = "".join(f"<p>{t(x)}</p>" for x in C.PROPOS)
    ap += '<div class="deux">' + "".join(f"<div><h3>{t(k)}</h3><p>{t(v)}</p></div>" for k, v in C.LOISIRS) + "</div>"
    corps += section("a-propos", t("À propos", "About me"), ap, "teinte")
    return corps


def formulaire(p):
    t = p.t
    objets = [("Proposition d'alternance (rentrée 2028)", "Work-study offer (September 2028)"), ("Question sur mon parcours", "Question about my background"),
              ("Question sur un projet", "Question about a project"), ("Prise de contact professionnelle", "Professional contact"), ("Autre", "Other")]
    opt = "".join(f'<option value="{attr(o[0])}">{t(o)}</option>' for o in objets)

    def champ(ident, nom, lib, auto, typ="text", requis=True):
        etoile = ' <span aria-hidden="true">*</span>' if requis else ""
        return (f'<p class="champ"><label for="{ident}">{t(lib)}{etoile}</label><input id="{ident}" name="{nom}" type="{typ}" autocomplete="{auto}"'
                f'{" required" if requis else ""}></p>')
    return f"""<p>{t("Une question sur mon parcours, un projet ou une proposition d'alternance ? Laissez-moi un message, je vous réponds dès que possible. Je suis aussi joignable sur", "A question about my background, a project or a work-study offer? Leave me a message and I will reply as soon as possible. You can also reach me on")} <a href="{C.LINKEDIN}" rel="me noopener">LinkedIn</a>.</p>
<form id="formulaire" action="https://api.web3forms.com/submit" method="post">
<input type="hidden" name="access_key" value="{CLE_FORMULAIRE}">
<input type="hidden" name="subject" value="Portfolio, nouveau message">
<input type="hidden" name="Langue du site" value="{p.brut(('Français', 'Anglais'))}">
<input class="piege" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
{champ('f-nom', 'name', ('Prénom et nom', 'Full name'), 'name')}
{champ('f-mail', 'email', ('E-mail', 'Email'), 'email', 'email')}
{champ('f-org', 'Entreprise', ('Entreprise ou école', 'Company or school'), 'organization', requis=False)}
{champ('f-poste', 'Fonction', ('Fonction', 'Job title'), 'organization-title', requis=False)}
{champ('f-tel', 'Téléphone', ('Téléphone', 'Phone'), 'tel', 'tel', False)}
<p class="champ"><label for="f-objet">{t('Objet', 'Subject')} <span aria-hidden="true">*</span></label><select id="f-objet" name="Objet" required><option value="">{t('Choisir', 'Choose')}</option>{opt}</select></p>
<p class="champ entier"><label for="f-msg">Message <span aria-hidden="true">*</span></label><textarea id="f-msg" name="message" rows="6" minlength="10" required></textarea></p>
<p class="entier accord"><input type="checkbox" id="f-accord" required><label for="f-accord">{t("J'accepte que ces informations soient utilisées uniquement pour me recontacter.", "I agree that this information will only be used to get back to me.")} <a href="{p.lien('legal', '#confidentialite')}">{t('Politique de confidentialité', 'Privacy policy')}</a></label></p>
<p class="entier actions"><button class="bouton plein" type="submit">{t('Envoyer le message', 'Send message')}</button> <span class="note">{t("Les champs marqués d'un * sont obligatoires.", 'Fields marked * are required.')}</span></p>
<p class="entier etat" id="etat" role="status" data-envoi="{attr(t('Envoi en cours…', 'Sending…'))}" data-ok="{attr(t('Votre message est envoyé. Je vous réponds dès que possible.', 'Your message has been sent. I will reply as soon as possible.'))}" data-erreur="{attr(t("Le message n'est pas parti. Vérifiez votre connexion et réessayez, ou écrivez-moi sur LinkedIn.", 'The message was not sent. Check your connection and try again, or write to me on LinkedIn.'))}" data-apercu="{attr(t("Cette page est un aperçu : l'envoi ne marche que sur enzocerejo.fr.", 'This page is a preview: sending only works on enzocerejo.fr.'))}"></p>
</form>"""


# --- Projets ------------------------------------------------------------------------
def projets(p):
    t, b = p.t, p.base
    corps = f"""<div class="entete"><div class="cadre"><h1>{t('Projets', 'Projects')}</h1>
<p class="accroche">{t("Des projets en ligne créés avec l'IA, un projet de terminale mené jusqu'au bout, des TP et un stage. Pour chacun : le cadre, ce que j'ai fait et les outils utilisés.", "Live projects created with AI, one completed final-year project, labs and a placement. For each: the context, what I did and the tools used.")}</p>
<ol class="index">"""
    corps += "".join(f'<li><a href="#{x["id"]}">{t(x["nom"])}</a><span>{t(x["cadre"])}</span></li>' for x in C.PROJETS) + "</ol></div></div>\n"
    for n, x in enumerate(C.PROJETS):
        tete = (f'<article class="projet{" teinte" if n % 2 == 0 else ""}" id="{x["id"]}"><div class="cadre colonnes"><header><h2>{t(x["nom"])}</h2>'
                f'<dl><div><dt>{t("Cadre", "Context")}</dt><dd>{t(x["cadre"])}</dd></div><div><dt>{t("Période", "Period")}</dt><dd>{t(x["quand"])}</dd></div>'
                f'<div><dt>{t("Outils", "Tools")}</dt><dd>{escape(outils_txt(p, x["outils"]))}</dd></div></dl></header><div class="corps">')
        m = f'<p class="accroche">{t(x["court"])}</p>'
        if x["faits"]:
            m += f'<h3>{t(x.get("titre_faits", ("Ce que j\'ai fait", "What I did")))}</h3>{liste(p, x["faits"])}'
        if "probleme" in x:
            m += f'<h3>{t("Problème résolu", "Problem solved")}</h3><p>{t(x["probleme"])}</p>'
        if "bilan" in x:
            m += f'<h3>{t("Résultat", "Result")}</h3><p>{t(x["bilan"])}</p>'
        if "lien" in x:
            m += f'<p class="actions"><a class="bouton plein" href="{x["lien"][0]}" rel="noopener">{t("Ouvrir " + x["lien"][1], "Open " + x["lien"][1])}</a></p>'
        if "image" in x:
            img, l, h, leg = x["image"]
            m += f'<figure class="capture"><img src="{b}assets/images/{img}" width="{l}" height="{h}" loading="lazy" alt="{attr(p.brut(leg))}"><figcaption>{t(leg)}</figcaption></figure>'
        if "schema" in x:
            m += schema(p, x["id"], x["schema"])
        corps += tete + m + "</div></div></article>\n"
    return corps


def legal(p):
    txt = (OUTILS / f"legal-{p.langue}.html").read_text(encoding="utf-8")
    maj = p.t("Dernière mise à jour :", "Last updated:") + " " + p.t(C.MAJ_TXT)
    return f'<div class="cadre texte"><h1>{p.t("Mentions légales et confidentialité", "Legal notice and privacy")}</h1>\n{txt}<p>{maj}</p></div>\n'


# --- Profil en texte simple, pour les assistants IA ------------------------------------
def llms():
    b = lambda v: v[0] if isinstance(v, tuple) else v
    bas = lambda v: b(v)[0].lower() + b(v)[1:]      # première lettre en minuscule
    L = ["# Enzo Cerejo", "", "> " + b(C.ACCROCHE) + " " + b(C.RECHERCHE["phrase"]), "",
         f"Ce fichier reprend en texte simple le contenu public de {S}. Contenu à jour au {b(C.MAJ_TXT)}. Version anglaise : {S}/en/", "", "## En bref", ""]
    L += [f"- {b(k)} : {b(v)}" for k, v in C.ESSENTIEL]
    L += [f"- Recherche : {b(C.RECHERCHE['quoi'])}, {bas(C.RECHERCHE['domaine'])}, {bas(C.RECHERCHE['quand'])}. {b(C.RECHERCHE['mobilite'])}", "", "## Expérience", ""]
    for e in C.EXPERIENCES:
        L += [f"### {b(e['poste'])}, {e['org']}", "", f"{b(e['quand'])}. {b(e['type'])}. {b(e['detail'])[0].upper() + b(e['detail'])[1:]}.", ""] + [f"- {b(x)}" for x in e["points"]] + [""]
    L += ["## Formation", ""] + [f"- {b(f['nom'])}, {b(f['quand'])}, {bas(f['etat'])}. {b(f['org'])}. {b(f['txt'])}" for f in C.FORMATIONS]
    L += ["", "## Certifications", ""] + [f"- {b(c['nom'])}, {c['org']}, {b(c['quand'])} : [certificat]({S}/assets/certificats/{c['img']})" for c in C.CERTIFICATS]
    L += [f"- {b(k)} : {b(v)}" for k, v in C.AUTRES_CERTIFS]
    L += ["", "## Compétences", ""]
    noms = {x["id"]: b(x["nom"]) for x in C.PROJETS}
    for c in C.COMPETENCES:
        vu = f" Vu dans : {' ; '.join(noms[k] for k in c['preuves'])}." if c["preuves"] else ""
        L.append(f"- {b(c['nom'])} ({bas(c['niveau'])}) : {b(c['txt'])} Outils : {', '.join(b(o) for o in c['outils'])}.{vu}")
    L += ["", "## Projets", ""]
    for x in C.PROJETS:
        L += [f"### [{b(x['nom'])}]({S}/projets/#{x['id']})", "", f"{b(x['cadre'])}, {b(x['quand'])}. {b(x['court'])}", ""]
        L += [f"- {b(f)}" for f in x["faits"]]
        L += [f"- Problème résolu : {b(x['probleme'])}"] if "probleme" in x else []
        L += [f"- Résultat : {b(x['bilan'])}"] if "bilan" in x else []
        L += [f"- Site : {x['lien'][0]}"] if "lien" in x else []
        L += ["- Outils : " + ", ".join(b(o) for o in x["outils"]), ""]
    L += ["## " + b(C.IDEES["titre"]), "", b(C.IDEES["phrase"])] + [b(x) for x in C.IDEES["txt"]] + ["", "## Questions et réponses", ""]
    for q, rep, _ in C.QUESTIONS:
        L += [f"### {b(q)}", "", b(rep), ""]
    L += ["## À propos", ""] + [b(x) for x in C.PROPOS] + [f"{b(k)} : {b(v)}" for k, v in C.LOISIRS]
    L += ["", "## Liens", "", f"- [CV en PDF]({S}/{C.CV})", f"- [Projets détaillés]({S}/projets/)", f"- [Parcours détaillé]({S}/parcours/)", f"- [Documentation du projet Cyber]({S}/cyberbot/)",
          f"- [LinkedIn]({C.LINKEDIN})", f"- [GitHub]({C.GITHUB})", f"- [Formulaire de contact]({S}/#contact)", ""]
    return "\n".join(L)


def sitemap():
    pages = ""
    for fr, en in ADRESSES.values():
        for u in (fr, en):
            pages += (f'  <url><loc>{S}/{u}</loc><lastmod>{C.MAJ}</lastmod><xhtml:link rel="alternate" hreflang="fr" href="{S}/{fr}"/>'
                      f'<xhtml:link rel="alternate" hreflang="en" href="{S}/{en}"/></url>\n')
    for u in ("cyberbot/", "cyberbot/en/"):
        pages += f"  <url><loc>{S}/{u}</loc><lastmod>2026-11-10</lastmod></url>\n"
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            f'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{pages}</urlset>\n')


def ecrire(chemin, texte):
    f = RACINE / chemin
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(texte, encoding="utf-8")
    print("écrit", chemin)


# --- CV et image de partage : pages intermédiaires, transformées par outils/imprimer.js ---
def cv():
    p = Page("accueil", "fr")
    t = p.t
    def bloc(titre, corps):
        return f"<section><h2>{titre}</h2>{corps}</section>"
    def entree(nom, quand, org, points=()):
        li = "<ul>" + "".join(f"<li>{t(x)}</li>" for x in points) + "</ul>" if points else ""
        return f'<article><h3>{nom}</h3><p class="o"><b>{quand}</b>. {org}</p>{li}</article>'
    px = {x["id"]: x for x in C.PROJETS}
    exp = "".join(entree(t(e["poste"]), t(e["quand"]), f'{e["org"]}, {t(e["detail"])}. {t(e["type"])}.', e["points"]) for e in C.EXPERIENCES)
    fo = "".join(entree(t(f["nom"]), t(f["quand"]), f'{t(f["org"])}. {t(f["etat"])}.' + (" 14,5/20 au dernier semestre." if "Bac" in t(f["nom"]) else "")) for f in C.FORMATIONS)
    fe, vi, mb = px["feeleat"], px["vitrine-du-perche"], px["mini-batak-pro"]
    pr = entree(t(fe["nom"]) + ", feeleat.pro", t(fe["quand"]), t(fe["cadre"]) + ". Porteur du projet, code écrit avec l'IA.", C.CV_FEELEAT)
    pr += entree(t(vi["nom"]) + ", vitrineduperche.fr", t(vi["quand"]), t(vi["cadre"]) + ". Code écrit avec l'IA Claude.", C.CV_VITRINE)
    pr += entree(t(mb["nom"]), t(mb["quand"]), t(mb["cadre"]) + ".", C.CV_BATAK)
    co = "<ul>" + "".join(f"<li><b>{t(c['nom'])}</b> : {t(x)}</li>" for c, x in zip(C.COMPETENCES, C.CV_COMPETENCES)) + "</ul>"
    ce = "<ul>" + "".join(f"<li>{t(c['nom'])}, {c['org']}, {c['date'][:4]}</li>" for c in C.CERTIFICATS) + "".join(f"<li>{t(k)} : {t(v)[0].lower() + t(v)[1:]}</li>" for k, v in C.AUTRES_CERTIFS) + "</ul>"
    di = "<ul><li><b>Langues</b> : français natif, anglais B1 (section européenne au bac pro)</li><li><b>Qualités</b> : curieux, compréhensif, posé, rigoureux</li>" \
         "<li><b>Loisirs</b> : piano depuis 5 ans, rugby au RCPN (6e saison, poste de centre)</li></ul>"
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>CV d'Enzo Cerejo, BTS CIEL en alternance, réseaux et cybersécurité</title>
<meta name="author" content="Enzo Cerejo"><meta name="description" content="{attr(C.RECHERCHE['phrase'][0])}"><link rel="stylesheet" href="cv.css"></head><body>
<header><div><h1>Enzo Cerejo</h1><p class="t">{t(C.TITRE)}</p>
<p>Sablons-sur-Huisne, Orne (61)<br>Portfolio et formulaire de contact : <a href="{S}/">enzocerejo.fr</a><br>LinkedIn : <a href="{C.LINKEDIN}">linkedin.com/in/enzocerejo</a>, GitHub : <a href="{C.GITHUB}">github.com/enzocerejo</a></p></div>
<img src="../assets/images/portrait-enzo-cerejo.webp" alt="Portrait d'Enzo Cerejo"></header>
<p class="r"><b>Je recherche</b> une alternance en licence, licence professionnelle ou bachelor en cybersécurité et réseaux, pour la rentrée de septembre 2028. {t(C.RECHERCHE['mobilite'])}.</p>
{bloc("Expérience", exp)}{bloc("Formation", fo)}{bloc("Projets", pr)}{bloc("Compétences", co)}{bloc("Certifications", ce)}{bloc("Langues et loisirs", di)}
</body></html>"""


def partage():
    return """<!doctype html><html lang="fr"><head><meta charset="utf-8"><link rel="stylesheet" href="../assets/style/site.css"><link rel="stylesheet" href="partage.css"><script src="../assets/scripts/scene.js" defer></script></head><body>
<div class="monde"><div class="hero" data-forme="portrait"><div class="cadre"><h1><span>Enzo</span> <span>Cerejo</span></h1><img class="portrait" src="../assets/images/portrait-enzo-cerejo.webp" alt="">
<div class="intro"><p>BTS CIEL en alternance.<br>Réseaux, cybersécurité, projets avec l'IA.</p><p><b>enzocerejo.fr</b></p></div></div></div><div data-forme="reseau"></div></div></body></html>"""


if __name__ == "__main__":
    for nom, faire in (("accueil", accueil), ("projets", projets), ("parcours", parcours), ("legal", legal)):
        for langue in ("fr", "en"):
            page = Page(nom, langue)
            ecrire(page.chemin + "index.html", relier(gabarit(page, faire(page))))
    ecrire("llms.txt", re.sub(r"SOPARCO(?: SAS)?", lambda m: f"[{m[0]}]({SOPARCO})", llms()))
    ecrire("sitemap.xml", sitemap())
    ecrire("outils/cv.html", relier(cv()))
    ecrire("outils/partage.html", partage())
