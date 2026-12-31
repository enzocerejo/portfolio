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

ADRESSES = {"accueil": ("", "en/"), "projets": ("projets/", "en/projects/"), "legal": ("mentions-legales/", "en/legal/")}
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
            x = re.sub(r" (?=[:;?!»])|(?<=«) ", "\u00a0", x)
        return escape(x, quote=False)

    def lien(self, nom, ancre=""):
        cible = ADRESSES[nom][self.i]
        if nom == self.nom and ancre:
            return ancre
        return (self.base + cible or "./") + ancre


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
    large = " large" if nom in ("mini-batak-pro", "cyber-architecture") else ""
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
             {"@type": "WebSite", "@id": f"{S}/#site", "url": f"{S}/", "name": "Enzo Cerejo", "inLanguage": ["fr", "en"], "publisher": moi}]
    elif p.nom == "projets":
        items = []
        for n, x in enumerate(C.PROJETS, 1):
            o = {"@type": "SoftwareApplication" if x["id"] == "cyber" else "CreativeWork", "name": b(x["nom"]), "url": f"{url}#{x['id']}",
                 "description": b(x["court"]), "dateCreated": x["date"], "creator": moi, "keywords": outils_txt(p, x["outils"])}
            if x["id"] == "cyber":
                o.update(applicationCategory="CommunicationApplication", operatingSystem="Discord", sameAs="https://cyberbot.fr",
                         offers={"@type": "Offer", "price": "0", "priceCurrency": "EUR"})
            items.append({"@type": "ListItem", "position": n, "item": o})
        g = [{"@type": "CollectionPage", "@id": url, "url": url, "name": titre_page(p), "inLanguage": p.langue, "dateModified": C.MAJ, "author": moi,
              "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}}, personne(p)]
    else:
        return ""
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"


# --- Gabarit commun -------------------------------------------------------------
def titre_page(p):
    return p.brut({"accueil": ("Enzo Cerejo, BTS CIEL en alternance, réseaux et cybersécurité", "Enzo Cerejo, work-study BTS CIEL student, networks and cybersecurity"),
                   "projets": ("Projets d'Enzo Cerejo, réseaux, systèmes et cybersécurité", "Projects by Enzo Cerejo, networks, systems and cybersecurity"),
                   "legal": ("Mentions légales et confidentialité, Enzo Cerejo", "Legal notice and privacy, Enzo Cerejo")}[p.nom])


def description(p):
    return p.brut({"accueil": ("Enzo Cerejo, étudiant en BTS CIEL et technicien informatique en alternance chez SOPARCO. Recherche une alternance en licence ou bachelor cybersécurité et réseaux, septembre 2028.",
                               "Enzo Cerejo, BTS CIEL student and work-study IT technician at SOPARCO, France. Looking for a work-study bachelor's place in cybersecurity and networks, September 2028."),
                   "projets": ("Les projets d'Enzo Cerejo : bot Discord Cyber, infrastructure segmentée Mini Batak Pro, VLAN Cisco, pare-feu IPFire, Active Directory, automatisation de postes.",
                               "Projects by Enzo Cerejo: Cyber Discord bot, Mini Batak Pro segmented infrastructure, Cisco VLANs, IPFire firewall, Active Directory, workstation automation."),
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
<meta name="theme-color" content="#1747c9">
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
<meta property="og:image" content="{S}/assets/partage/apercu-reseaux-sociaux.png?v=5">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{p.t('Enzo Cerejo, BTS CIEL en alternance, réseaux et cybersécurité', 'Enzo Cerejo, work-study BTS CIEL student, networks and cybersecurity')}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{b}assets/images/favicon.png">
<link rel="apple-touch-icon" href="{b}assets/images/apple-touch-icon.png">
<link rel="stylesheet" href="{b}assets/style/site.css">
{donnees(p)}<script src="{b}assets/scripts/site.js" defer></script>
</head>
<body>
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
    corps = f"""<div class="ouverture"><div class="cadre">
<div class="identite">
<h1>Enzo Cerejo</h1>
<p class="accroche">{t(C.ACCROCHE)}</p>
<p>{t(C.OBJECTIF)}</p>
<p class="actions"><a class="bouton plein" href="{b}{C.CV}">{t('Télécharger mon CV', 'Download my CV (in French)')}</a> <a class="bouton" href="#contact">{t('Me contacter', 'Contact me')}</a></p>
</div>
<img class="portrait" src="{b}assets/images/portrait-enzo-cerejo.webp" width="640" height="640" alt="{t("Portrait d'Enzo Cerejo", 'Portrait of Enzo Cerejo')}" fetchpriority="high">
</div></div>
<section class="recherche" aria-labelledby="t-recherche"><div class="cadre">
<h2 id="t-recherche">{t('Ce que je recherche', 'What I am looking for')}</h2>
<dl>
<div><dt>{t('Contrat et diplôme', 'Contract and degree')}</dt><dd>{t(r['quoi'])}</dd></div>
<div><dt>{t('Domaine', 'Field')}</dt><dd>{t(r['domaine'])}</dd></div>
<div><dt>{t('Date', 'Date')}</dt><dd>{t(r['quand'])}</dd></div>
</dl>
</div></section>
"""
    ess = '<dl class="fiche">' + "".join(f"<div><dt>{t(k)}</dt><dd>{t(v)}</dd></div>" for k, v in C.ESSENTIEL) + "</dl>"
    corps += section("histoire", t("En bref", "At a glance"), ess)

    exp = ""
    for e in C.EXPERIENCES:
        org = f'<a href="{e["url"]}" rel="noopener">{e["org"]}</a>' if e["url"] else e["org"]
        exp += (f'<article class="ligne"><p class="quand">{t(e["quand"])}<span>{t(e["type"])}</span></p><div>'
                f'<h3>{t(e["poste"])}</h3><p class="org">{org}, {t(e["detail"])}</p>{liste(p, e["points"])}</div></article>\n')
    corps += section("parcours", t("Expérience", "Experience"), exp)

    px = {x["id"]: x for x in C.PROJETS}
    quand = lambda x: t(x["quand"]).lower() if p.langue == "fr" else t(x["quand"])
    cy, mb = px["cyber"], px["mini-batak-pro"]
    pj = f"""<article class="phare" id="cyberbot">
<div><p class="cadre-projet">{t(cy['cadre'])}, {quand(cy)}</p><h3>{t(cy['nom'])}</h3><p>{t(cy['court'])}</p>
{liste(p, [C.CYBER['place'][0][1], (C.CYBER['chiffres'][1][0][0] + ' ' + C.CYBER['chiffres'][1][1][0], C.CYBER['chiffres'][1][0][1].replace('audits', '') + C.CYBER['chiffres'][1][1][1])])}
<p class="outils">{escape(outils_txt(p, cy['outils']))}</p>
<p class="actions"><a class="bouton plein" href="{p.lien('projets', '#cyber')}">{t('Lire le projet Cyber', 'Read about Cyber')}</a> <a class="bouton" href="https://cyberbot.fr" rel="noopener">{t('Voir cyberbot.fr', 'Visit cyberbot.fr')}</a></p></div>
<div class="captures"><img src="{b}assets/images/cyberbot-site-accueil.webp" width="1000" height="625" loading="lazy" alt="{t("Page d'accueil du site cyberbot.fr", 'Home page of cyberbot.fr')}">
<img src="{b}assets/images/cyberbot-panel-apercu.webp" width="1000" height="625" loading="lazy" alt="{t("Panel d'administration de Cyber", 'Cyber admin panel')}"></div>
</article>
<article class="phare vertical">
<div><p class="cadre-projet">{t(mb['cadre'])}, {quand(mb)}</p><h3>{t(mb['nom'])}</h3><p>{t(mb['court'])}</p><p>{t(mb['probleme'])}</p>
<p class="outils">{escape(outils_txt(p, mb['outils']))}</p>
<p class="actions"><a class="bouton" href="{p.lien('projets', '#mini-batak-pro')}">{t('Lire le projet Mini Batak Pro', 'Read about Mini Batak Pro')}</a></p></div>
{schema(p, 'mini-batak-pro', mb['schema'])}
</article>
<h3 class="autres">{t('Autres travaux', 'Other work')}</h3>
<ul class="index">"""
    for x in C.PROJETS:
        if x["id"] not in ("cyber", "mini-batak-pro"):
            pj += f'<li><a href="{p.lien("projets", "#" + x["id"])}">{t(x["nom"])}</a><span>{t(x["cadre"])}</span></li>'
    corps += section("projets", t("Projets", "Projects"), pj + "</ul>", "teinte")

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
    corps += section("contact", t("Contact", "Contact"), formulaire(p))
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
<p class="accroche">{t("Un projet personnel en ligne, un projet de terminale mené jusqu'au bout, des TP et un stage. Pour chacun : le cadre, ce que j'ai fait et les outils utilisés.", "One live personal project, one completed final-year project, labs and a placement. For each: the context, what I did and the tools used.")}</p>
<ol class="index">"""
    corps += "".join(f'<li><a href="#{x["id"]}">{t(x["nom"])}</a><span>{t(x["cadre"])}</span></li>' for x in C.PROJETS) + "</ol></div></div>\n"
    for n, x in enumerate(C.PROJETS):
        tete = (f'<article class="projet{" teinte" if n % 2 == 0 else ""}" id="{x["id"]}"><div class="cadre colonnes"><header><h2>{t(x["nom"])}</h2>'
                f'<dl><div><dt>{t("Cadre", "Context")}</dt><dd>{t(x["cadre"])}</dd></div><div><dt>{t("Période", "Period")}</dt><dd>{t(x["quand"])}</dd></div>'
                f'<div><dt>{t("Outils", "Tools")}</dt><dd>{escape(outils_txt(p, x["outils"]))}</dd></div></dl></header><div class="corps">')
        if x["id"] == "cyber":
            y = C.CYBER
            m = f'<p class="accroche">{t(y["intro"])}</p>'
            m += (f'<p class="actions"><a class="bouton plein" href="https://cyberbot.fr" rel="noopener">{t("Voir cyberbot.fr", "Visit cyberbot.fr")}</a> '
                  f'<a class="bouton" href="{b}{p.brut(("cyberbot/", "cyberbot/en/"))}">{t("Lire la documentation", "Read the documentation")}</a> '
                  f'<a class="bouton" href="https://github.com/enzocerejo/Cyberbot" rel="noopener">GitHub</a></p>')
            m += f'<h3>{t("Mon rôle", "My role")}</h3><p>{t(y["role"])}</p>{liste(p, y["faits"])}'
            m += '<dl class="chiffres">' + "".join(f"<div><dt>{t(k)}</dt><dd>{t(v)}</dd></div>" for k, v in y["chiffres"]) + "</dl>"
            m += f'<h3>{t("Ce que j\'ai mis en place", "What I set up")}</h3><dl class="fiche">' + "".join(f"<div><dt>{t(k)}</dt><dd>{t(v)}</dd></div>" for k, v in y["place"]) + "</dl>"
            m += f'<h3>Architecture</h3>{schema(p, "cyber-architecture", y["schema"])}'
            m += (f'<div class="deux"><figure><img src="{b}assets/images/cyberbot-panel-apercu.webp" width="1000" height="625" loading="lazy" alt="{t("Panel d\'administration de Cyber", "Cyber admin panel")}"><figcaption>{t("Le panel, en mode démonstration, sans donnée réelle.", "The panel, in demo mode, with no real data.")}</figcaption></figure>'
                  f'<figure><img src="{b}assets/images/cyberbot-panel-modules.webp" width="1000" height="625" loading="lazy" alt="{t("Onglet des modules dans le panel", "Modules tab in the panel")}"><figcaption>{t("Chaque serveur active seulement les modules utiles.", "Each server only turns on the modules it needs.")}</figcaption></figure></div>')
            m += f'<h3>{t("Ce que j\'ai appris", "What I learned")}</h3><p>{t(y["appris"])}</p>'
        else:
            m = f'<p class="accroche">{t(x["court"])}</p>'
            m += f'<h3>{t(x.get("titre_faits", ("Ce que j\'ai fait", "What I did")))}</h3>{liste(p, x["faits"])}'
            if "probleme" in x:
                m += f'<h3>{t("Problème résolu", "Problem solved")}</h3><p>{t(x["probleme"])}</p>'
            if "bilan" in x:
                m += f'<h3>{t("Résultat", "Result")}</h3><p>{t(x["bilan"])}</p>'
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
    L += [f"- Recherche : {b(C.RECHERCHE['quoi'])}, {bas(C.RECHERCHE['domaine'])}, {bas(C.RECHERCHE['quand'])}", "", "## Expérience", ""]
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
        faits = C.CYBER["faits"] if x["id"] == "cyber" else x["faits"]
        L += [f"- {b(f)}" for f in faits]
        if x["id"] == "cyber":
            L += [f"- {b(k)} {b(v)}" for k, v in C.CYBER["chiffres"]]
        L += [f"- Problème résolu : {b(x['probleme'])}"] if "probleme" in x else []
        L += [f"- Résultat : {b(x['bilan'])}"] if "bilan" in x else []
        L += ["- Outils : " + ", ".join(b(o) for o in x["outils"]), ""]
    L += ["## À propos", ""] + [b(x) for x in C.PROPOS] + [f"{b(k)} : {b(v)}" for k, v in C.LOISIRS]
    L += ["", "## Liens", "", f"- [CV en PDF]({S}/{C.CV})", f"- [Projets détaillés]({S}/projets/)", f"- [Documentation du projet Cyber]({S}/cyberbot/)",
          "- [Site du bot Cyber](https://cyberbot.fr)", f"- [LinkedIn]({C.LINKEDIN})", f"- [GitHub]({C.GITHUB})", f"- [Formulaire de contact]({S}/#contact)", ""]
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
    cy, mb = px["cyber"], px["mini-batak-pro"]
    pr = entree(t(cy["nom"]) + ", cyberbot.fr", t(cy["quand"]), t(cy["cadre"]) + ". Porteur du projet et responsable de l'infrastructure, code écrit avec l'IA Claude.", C.CV_CYBER)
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
<p class="r"><b>Je recherche</b> une alternance en licence, licence professionnelle ou bachelor en cybersécurité et réseaux, pour la rentrée de septembre 2028.</p>
{bloc("Expérience", exp)}{bloc("Formation", fo)}{bloc("Projets", pr)}{bloc("Compétences", co)}{bloc("Certifications", ce)}{bloc("Langues et loisirs", di)}
</body></html>"""


def partage():
    return """<!doctype html><html lang="fr"><head><meta charset="utf-8"><link rel="stylesheet" href="../assets/style/site.css"><link rel="stylesheet" href="partage.css"></head><body>
<div class="haut"><div><h1>Enzo<br>Cerejo</h1><p>BTS CIEL en alternance, informatique et réseaux</p></div><img src="../assets/images/portrait-enzo-cerejo.webp" alt=""></div>
<div class="bas"><b>Réseaux, systèmes et cybersécurité</b><span>enzocerejo.fr</span></div></body></html>"""


if __name__ == "__main__":
    for nom, faire in (("accueil", accueil), ("projets", projets), ("legal", legal)):
        for langue in ("fr", "en"):
            page = Page(nom, langue)
            ecrire(page.chemin + "index.html", gabarit(page, faire(page)))
    ecrire("llms.txt", llms())
    ecrire("sitemap.xml", sitemap())
    ecrire("outils/cv.html", cv())
    ecrire("outils/partage.html", partage())
