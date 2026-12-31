"""Tout le contenu du portfolio, en un seul endroit.

Chaque texte est une paire ("français", "anglais").
Après une modification : python3 outils/generer.py
"""

SITE = "https://enzocerejo.fr"
MAJ = "2026-12-31"                      # date de dernière mise à jour du contenu
MAJ_TXT = ("31 décembre 2026", "31 December 2026")
LINKEDIN = "https://www.linkedin.com/in/enzocerejo/"
GITHUB = "https://github.com/enzocerejo"
CV = "CV_Enzo_Cerejo.pdf"

TITRE = ("Étudiant en BTS CIEL et technicien informatique en alternance",
         "BTS CIEL student and work-study IT technician")
ACCROCHE = (
    "Étudiant en BTS CIEL option Informatique et Réseaux au Lycée des Métiers Sully, technicien informatique en alternance chez SOPARCO SAS.",
    "BTS CIEL student (two-year higher technical diploma, IT and Networks option) at Lycée des Métiers Sully, and work-study IT technician at SOPARCO SAS.")
OBJECTIF = (
    "J'apprends à construire, administrer et sécuriser des infrastructures informatiques, du câble jusqu'au serveur.",
    "I am learning to build, run and secure IT infrastructure, from the cable to the server.")

RECHERCHE = {
    "quoi": ("Une alternance en licence, licence pro ou bachelor", "A work-study place on a bachelor's or professional bachelor's degree"),
    "domaine": ("Cybersécurité et réseaux", "Cybersecurity and networks"),
    "quand": ("Rentrée de septembre 2028, après le BTS", "Starting September 2028, after the BTS"),
    "phrase": ("Enzo Cerejo recherche une alternance en licence, licence professionnelle ou bachelor en cybersécurité et réseaux, pour la rentrée de septembre 2028.",
               "Enzo Cerejo is looking for a work-study place on a bachelor's or professional bachelor's degree in cybersecurity and networks, starting in September 2028."),
}

ESSENTIEL = [
    (("Situation", "Current position"), ("1re année de BTS CIEL, en alternance chez SOPARCO SAS jusqu'en août 2028", "First year of the BTS CIEL, work-study at SOPARCO SAS until August 2028")),
    (("Diplôme obtenu", "Diploma earned"), ("Bac professionnel CIEL, mention Bien, 2026", "Vocational baccalaureate CIEL, with honours, 2026")),
    (("Certificats", "Certificates"), ("3 certificats Cisco Networking Academy, CCNA module 1 en cours", "3 Cisco Networking Academy certificates, CCNA module 1 in progress")),
    (("Projet principal", "Main project"), ("Cyber, bot Discord en ligne sur cyberbot.fr", "Cyber, a Discord bot live at cyberbot.fr")),
    (("Langues", "Languages"), ("Français natif, anglais B1", "French (native), English B1")),
    (("Localisation", "Location"), ("Sablons-sur-Huisne, Orne (61), à 10 km de Nogent-le-Rotrou", "Sablons-sur-Huisne, Orne, France, 10 km from Nogent-le-Rotrou")),
]

# --- Expérience professionnelle -------------------------------------------------
EXPERIENCES = [
    dict(quand=("Sept. 2026 – août 2028", "Sept. 2026 – Aug. 2028"), debut="2026-09", fin="2028-08", type=("Alternance", "Work-study"),
         poste=("Technicien informatique en alternance", "IT technician (work-study)"),
         org="SOPARCO SAS", detail=("service informatique, deux sites", "IT department, two sites"), url="https://www.soparco.com/",
         points=[
             ("Assistance aux utilisateurs des bureaux et des ateliers : résolution de problèmes et besoins matériels courants", "Support for office and workshop users: problem solving and everyday hardware needs"),
             ("Interventions liées au réseau", "Network-related interventions"),
             ("Dépannage des terminaux de machines et des imprimantes d'étiquettes connectés au réseau", "Troubleshooting of network-connected machine terminals and label printers"),
             ("À venir : connexion Wi-Fi de terminaux et d'imprimantes, puis baie informatique et équipements d'un nouveau bâtiment", "Coming up: Wi-Fi connection of terminals and printers, then the network rack and equipment of a new building"),
         ]),
    dict(quand=("Nov. 2024 – avr. 2025", "Nov. 2024 – Apr. 2025"), debut="2024-11", fin="2025-04", type=("Stage, 2 × 1 mois", "Placement, 2 × 1 month"),
         poste=("Technicien informatique", "IT technician"), org="SVFI Informatique", detail=("Bretoncelles", "Bretoncelles"), url="",
         points=[
             ("Installations de logiciels automatisées avec PowerShell et Winget", "Automated software installations with PowerShell and Winget"),
             ("Préparation de postes Windows 10 pour les clients", "Preparation of Windows 10 computers for customers"),
             ("Sensibilisation à la cybersécurité", "Cybersecurity awareness"),
         ]),
    dict(quand=("2023", "2023"), debut="2023", fin="2023", type=("Stages, 2 × 3 semaines, et intérim, 5 semaines", "Placements, 2 × 3 weeks, and temp work, 5 weeks"),
         poste=("Sous-traitance électronique", "Electronics manufacturing"), org="Optymum Electronic", detail=("Berd'huis", "Berd'huis"), url="",
         points=[
             ("Brasage et manipulation de composants en milieu industriel", "Soldering and component handling in an industrial setting"),
             ("Respect des procédures de production, travail en équipe", "Following production procedures, teamwork"),
         ]),
    dict(quand=("Avr. 2023", "Apr. 2023"), debut="2023-04", fin="2023-04", type=("Stage, 1 semaine", "Placement, 1 week"),
         poste=("Technicien vendeur informatique", "IT sales technician"), org="WI Informatique", detail=("Bellême", "Bellême"), url="",
         points=[
             ("Accueil et conseil des clients, réparation d'ordinateurs, interventions sur site", "Customer service and advice, computer repair, on-site support"),
         ]),
]

# --- Formation ------------------------------------------------------------------
LYCEE = "Lycée des Métiers Sully"
FORMATIONS = [
    dict(quand=("2026 – 2028", "2026 – 2028"), etat=("En cours", "In progress"),
         nom=("BTS CIEL, option A : Informatique et Réseaux", "BTS CIEL, option A: IT and Networks"),
         org=(LYCEE + ", Nogent-le-Rotrou, en alternance", LYCEE + ", Nogent-le-Rotrou, work-study"),
         txt=("Réseaux, systèmes, virtualisation, cybersécurité et développement, avec des TP sur équipements Cisco.",
              "Networks, systems, virtualisation, cybersecurity and development, with lab work on Cisco equipment.")),
    dict(quand=("2023 – 2026", "2023 – 2026"), etat=("Obtenu, mention Bien", "Earned, with honours"),
         nom=("Bac professionnel CIEL", "Vocational baccalaureate CIEL"),
         org=(LYCEE + ", Nogent-le-Rotrou, section européenne anglais", LYCEE + ", Nogent-le-Rotrou, European section (English)"),
         txt=("Cybersécurité, informatique et réseaux, électronique. 14,5/20 de moyenne au dernier semestre. Projet de terminale : Mini Batak Pro.",
              "Cybersecurity, IT and networks, electronics. 14.5/20 average in the final semester. Final-year project: Mini Batak Pro.")),
]

CERTIFICATS = [
    dict(nom=("Networking Basics", "Networking Basics"), org="Cisco Networking Academy", date="2026-09-24", quand=("24 septembre 2026", "24 September 2026"),
         img="certificat-networking-basics.jpg", taille=(1680, 1138),
         txt=("Équipements et protocoles, adressage IPv4 et IPv6, sous-réseaux, DHCP, ARP, routage, TCP et UDP, sans-fil.",
              "Devices and protocols, IPv4 and IPv6 addressing, subnetting, DHCP, ARP, routing, TCP and UDP, wireless.")),
    dict(nom=("Getting Started with Cisco Packet Tracer", "Getting Started with Cisco Packet Tracer"), org="Cisco Networking Academy", date="2026-01-12", quand=("12 janvier 2026", "12 January 2026"),
         img="certificat-packet-tracer.jpg", taille=(1680, 1138),
         txt=("Création et simulation d'un réseau, laboratoires virtuels, dépannage.", "Building and simulating a network, virtual labs, troubleshooting.")),
    dict(nom=("Introduction à la cybersécurité", "Introduction to Cybersecurity"), org="Cisco Networking Academy", date="2025-03-06", quand=("6 mars 2025", "6 March 2025"),
         img="certificat-intro-cybersecurite.jpg", taille=(1680, 1138),
         txt=("Principales attaques, protection des données, protection d'une organisation, métiers de la cybersécurité.",
              "Common attacks, data protection, protecting an organisation, careers in cybersecurity.")),
]
AUTRES_CERTIFS = [
    (("CCNA, module 1", "CCNA, module 1"), ("Formation Cisco en cours sur Netacad", "Cisco course in progress on Netacad")),
    (("PIX, 425 points", "PIX, 425 points"), ("Certification numérique, niveau Indépendant 2, 2026", "French digital skills certificate, level Independent 2, 2026")),
]

# --- Compétences : chaque ligne renvoie à une preuve ----------------------------
COMPETENCES = [
    dict(nom=("Réseaux", "Networks"), niveau=("Pratiqué en TP", "Practised in labs"),
         txt=("Switchs et routeurs Cisco en ligne de commande (console, puis SSH) : VLAN, trunk, routage inter-VLAN, adressage IPv4 et sous-réseaux, diagnostic de connectivité. DNS, tunnel Cloudflare.",
              "Cisco switches and routers from the command line (console, then SSH): VLANs, trunking, inter-VLAN routing, IPv4 addressing and subnetting, connectivity troubleshooting. DNS, Cloudflare tunnel."),
         outils=["Cisco IOS", "Packet Tracer", "VLAN", "SSH", "DNS"], preuves=["inter-vlan", "mini-batak-pro", "deux-reseaux"]),
    dict(nom=("Cybersécurité", "Cybersecurity"), niveau=("Bases en TP", "Basics, in labs"),
         txt=("Pare-feu IPFire à plusieurs zones (LAN, Wi-Fi, DMZ, WAN), règles limitées aux flux nécessaires, analyse des blocages dans les journaux. Le domaine dans lequel je veux me spécialiser.",
              "Multi-zone IPFire firewall (LAN, Wi-Fi, DMZ, WAN), rules limited to the required traffic, analysis of blocked traffic in the logs. The field I want to specialise in."),
         outils=["IPFire", "DMZ", ("Filtrage", "Filtering"), ("RGPD", "GDPR")], preuves=["mini-batak-pro", "ipfire", "cyber"]),
    dict(nom=("Systèmes", "Systems"), niveau=("Pratiqué en TP", "Practised in labs"),
         txt=("Windows Server : domaine Active Directory, utilisateurs, GPO, DHCP. Linux Debian : DHCP, administration en SSH, Node-RED et broker MQTT Mosquitto.",
              "Windows Server: Active Directory domain, users, GPOs, DHCP. Debian Linux: DHCP, administration over SSH, Node-RED and the Mosquitto MQTT broker."),
         outils=["Windows Server", "Active Directory", "Debian", "DHCP", "MQTT"], preuves=["active-directory-dhcp", "mini-batak-pro"]),
    dict(nom=("Virtualisation", "Virtualisation"), niveau=("Pratiqué en TP", "Practised in labs"),
         txt=("Machines virtuelles sous Proxmox : pare-feu, serveur et postes de test, raccordés aux bons VLAN.",
              "Virtual machines on Proxmox: firewall, server and test machines, connected to the right VLANs."),
         outils=["Proxmox"], preuves=["mini-batak-pro", "homelab"]),
    dict(nom=("Support informatique", "IT support"), niveau=("Pratiqué en entreprise", "Practised in the workplace"),
         txt=("Assistance aux utilisateurs, installation et configuration de postes Windows, automatisation avec PowerShell et Winget, réparation de PC.",
              "User support, installing and configuring Windows computers, automation with PowerShell and Winget, PC repair."),
         outils=["Windows", "PowerShell", "Winget"], preuves=["postes-svfi"]),
    dict(nom=("Électronique et programmation", "Electronics and programming"), niveau=("Bases", "Basics"),
         txt=("Lecture de schémas, brasage en milieu industriel, algorithmique, C/C++ sur Arduino.",
              "Reading schematics, industrial soldering, algorithms, C/C++ on Arduino."),
         outils=["C/C++", "Arduino", ("Brasage", "Soldering")], preuves=[]),
]

# --- Projets --------------------------------------------------------------------
# faits : ce qui a été fait ; bilan : résultat ou état du projet
PROJETS = [
    dict(id="cyber", nom=("Cyber, bot Discord avec panel web", "Cyber, a Discord bot with a web panel"),
         cadre=("Projet personnel, en ligne", "Personal project, live"), quand=("Octobre 2026", "October 2026"), date="2026-10",
         court=("Bot Discord gratuit, avec son panel et son site. J'ai mené le projet et mis en place toute l'infrastructure ; le code a été écrit avec l'IA Claude.",
                "A free Discord bot with its own panel and website. I led the project and set up the whole infrastructure; the code was written with the AI Claude."),
         outils=["Node.js", "discord.js", "Express", "SQLite", "Cloudflare", "OVH", "GitHub Pages", "Git"]),
    dict(id="mini-batak-pro", nom=("Mini Batak Pro, infrastructure réseau segmentée", "Mini Batak Pro, a segmented network infrastructure"),
         cadre=("Projet de terminale, bac pro CIEL", "Final-year project, vocational bac CIEL"), quand=("Mars – juin 2026", "March – June 2026"), date="2026-06",
         court=("Transmettre les données d'un objet connecté ESP32-S3 vers un serveur Node-RED, à travers un réseau segmenté et un pare-feu à quatre zones.",
                "Sending data from an ESP32-S3 connected device to a Node-RED server, through a segmented network and a four-zone firewall."),
         faits=[
             ("Plan d'adressage et réseau de base sur Packet Tracer : deux switchs, quatre PC", "Addressing plan and basic network in Packet Tracer: two switches, four PCs"),
             ("Switchs Cisco administrés en SSH, VLAN 10 et 20, liaison trunk", "Cisco switches managed over SSH, VLANs 10 and 20, trunk link"),
             ("Machines virtuelles sous Proxmox et pare-feu IPFire à quatre zones", "Proxmox virtual machines and a four-zone IPFire firewall"),
             ("Serveur Node-RED et broker MQTT Mosquitto placés en DMZ", "Node-RED server and Mosquitto MQTT broker placed in the DMZ"),
             ("Règles limitées aux flux nécessaires : SSH, Node-RED, MQTT, HTTPS, NTP", "Rules limited to the required traffic: SSH, Node-RED, MQTT, HTTPS, NTP"),
         ],
         probleme=("Une publication MQTT depuis la zone Wi-Fi échouait. J'ai repéré le flux TCP 1883 bloqué dans les journaux IPFire, puis étudié une règle qui n'autorise que ce flux vers le serveur, au lieu d'ouvrir toute la DMZ.",
                   "An MQTT publish from the Wi-Fi zone was failing. I found the blocked TCP 1883 traffic in the IPFire logs, then worked on a rule that allows only this traffic to the server instead of opening the whole DMZ."),
         bilan=("Projet mené jusqu'au bout, avec un véritable ESP32-S3 raccordé à l'infrastructure.", "Project completed, with a real ESP32-S3 connected to the infrastructure."),
         outils=["Cisco", "VLAN", "Proxmox", "IPFire", "Node-RED", "MQTT", "Linux"],
         schema=("Schéma : IPFire relie le réseau d'administration (GREEN), la borne Wi-Fi et l'ESP32-S3 (BLUE), la DMZ avec Node-RED et MQTT (ORANGE) et le réseau amont (RED).",
                 "Diagram: IPFire connects the admin network (GREEN), the Wi-Fi access point and ESP32-S3 (BLUE), the DMZ with Node-RED and MQTT (ORANGE) and the upstream network (RED).")),
    dict(id="inter-vlan", nom=("Routage inter-VLAN sur équipements Cisco", "Inter-VLAN routing on Cisco equipment"),
         cadre=("TP de BTS CIEL", "BTS CIEL lab"), quand=("2026", "2026"), date="2026",
         court=("Un réseau segmenté en deux VLAN sur un switch Cisco 2960 relié à un routeur 2901, configuré en ligne de commande.",
                "A network split into two VLANs on a Cisco 2960 switch connected to a 2901 router, configured from the command line."),
         faits=[
             ("Quatre postes sur les ports Fa0/1 à Fa0/4, répartis entre les VLAN 10 et 20", "Four hosts on ports Fa0/1 to Fa0/4, split between VLANs 10 and 20"),
             ("Trunk vers le routeur, sous-interfaces G0/0.10 et G0/0.20", "Trunk to the router, subinterfaces G0/0.10 and G0/0.20"),
             ("Vérification avec show vlan brief, show interfaces trunk et show interfaces", "Checks with show vlan brief, show interfaces trunk and show interfaces"),
         ],
         outils=["Cisco 2960", "Cisco 2901", "VLAN", "Trunk"],
         schema=("Schéma simplifié à un poste par VLAN : le switch 2960 rejoint le routeur 2901 par un lien trunk.",
                 "Diagram simplified to one host per VLAN: the 2960 switch reaches the 2901 router over a trunk link.")),
    dict(id="homelab", nom=("Homelab personnel sous Proxmox", "Personal Proxmox homelab"),
         cadre=("Projet personnel, en préparation", "Personal project, in preparation"), quand=("2026", "2026"), date="2026",
         court=("Un mini PC à la maison pour reprendre les TP dans un environnement de test et héberger mon bot Cyber.",
                "A mini PC at home to redo my labs in a test environment and host my Cyber bot."),
         faits=[
             ("Machines Linux, Windows et Kali Linux pour reprendre les TP réseau", "Linux, Windows and Kali Linux machines to redo network labs"),
             ("Approfondir DHCP, DNS, les pare-feu et la sécurisation d'un serveur", "Going further with DHCP, DNS, firewalls and server hardening"),
             ("Héberger Cyber dans un conteneur Docker, sans port exposé, derrière le tunnel Cloudflare", "Hosting Cyber in a Docker container, with no exposed port, behind the Cloudflare tunnel"),
         ],
         titre_faits=("Objectifs", "Goals"),
         outils=["Proxmox", "Linux", "Kali", "Docker"],
         schema=("Schéma : l'hôte Proxmox prévu, avec trois machines virtuelles sur un réseau de test isolé.", "Diagram: the planned Proxmox host, with three virtual machines on an isolated test network.")),
    dict(id="ipfire", nom=("Pare-feu IPFire : WAN, LAN et DMZ", "IPFire firewall: WAN, LAN and DMZ"),
         cadre=("TP de bac pro CIEL", "Vocational bac CIEL lab"), quand=("2023 – 2026", "2023 – 2026"), date="2026",
         court=("Un pare-feu qui sépare trois zones : le WAN (RED), le réseau local (GREEN) et une DMZ (ORANGE).",
                "A firewall that separates three zones: the WAN (RED), the local network (GREEN) and a DMZ (ORANGE)."),
         faits=[
             ("Serveur FTP placé en DMZ, isolé du réseau local", "FTP server placed in the DMZ, isolated from the local network"),
             ("Règles de filtrage des ports entre les zones", "Port filtering rules between the zones"),
         ],
         outils=["IPFire", "DMZ", "FTP"],
         schema=("Schéma : IPFire entre Internet, le réseau local et un serveur FTP en DMZ.", "Diagram: IPFire between the Internet, the local network and an FTP server in the DMZ.")),
    dict(id="active-directory-dhcp", nom=("Serveurs Windows et Linux : Active Directory et DHCP", "Windows and Linux servers: Active Directory and DHCP"),
         cadre=("TP de bac pro CIEL", "Vocational bac CIEL lab"), quand=("2023 – 2026", "2023 – 2026"), date="2026",
         court=("Des serveurs pour gérer un petit réseau d'entreprise : domaine, comptes et adresses IP automatiques.",
                "Servers to manage a small business network: domain, accounts and automatic IP addressing."),
         faits=[
             ("Domaine Active Directory sous Windows Server, utilisateurs et GPO", "Active Directory domain on Windows Server, users and GPOs"),
             ("Service DHCP sous Windows Server et sous Debian", "DHCP service on Windows Server and on Debian"),
             ("Vérification de l'adressage reçu par les postes clients", "Checking the addresses received by client machines"),
         ],
         outils=["Windows Server", "Active Directory", "DHCP", "Debian"],
         schema=("Schéma : un serveur Windows et un serveur Debian distribuent les adresses à trois postes clients.", "Diagram: a Windows server and a Debian server hand out addresses to three client machines.")),
    dict(id="deux-reseaux", nom=("Communication entre deux réseaux IP", "Communication between two IP networks"),
         cadre=("TP de bac pro CIEL", "Vocational bac CIEL lab"), quand=("2023 – 2026", "2023 – 2026"), date="2026",
         court=("Faire communiquer deux réseaux à travers un routeur et trouver les erreurs de configuration.",
                "Making two networks communicate through a router and tracking down configuration errors."),
         faits=[
             ("Un routeur, deux switchs Cisco Catalyst 2960, des PC en 192.168.1.x et 192.168.2.x", "One router, two Cisco Catalyst 2960 switches, PCs in 192.168.1.x and 192.168.2.x"),
             ("Tests au ping et recherche de la cause des « Request timed out »", "Ping tests and tracking down the cause of \u201cRequest timed out\u201d errors"),
         ],
         outils=[("Routage", "Routing"), ("Adressage IP", "IP addressing"), "Cisco 2960"],
         schema=("Schéma : un routeur entre deux switchs, un réseau de chaque côté.", "Diagram: one router between two switches, one network on each side.")),
    dict(id="postes-svfi", nom=("Préparation et automatisation de postes Windows", "Windows workstation setup and automation"),
         cadre=("Stage chez SVFI Informatique", "Placement at SVFI Informatique"), quand=("Nov. 2024 – avr. 2025", "Nov. 2024 – Apr. 2025"), date="2025-04",
         court=("Préparer des postes pour les clients, avec des installations de logiciels automatisées.",
                "Preparing computers for customers, with automated software installations."),
         faits=[
             ("Installations automatisées avec PowerShell et Winget", "Automated installations with PowerShell and Winget"),
             ("Installation de Windows 10 par clé USB et configuration des postes", "Installing Windows 10 from a USB drive and configuring computers"),
             ("Suppression d'applications inutiles et configuration professionnelle", "Removing unnecessary apps and applying a professional configuration"),
         ],
         outils=["PowerShell", "Winget", "Windows 10"],
         schema=("Illustration : installation de logiciels en ligne de commande avec Winget.", "Illustration: installing software from the command line with Winget.")),
]

# Noms courts, pour les renvois depuis les compétences
NOMS_COURTS = {
    "cyber": ("Cyber", "Cyber"), "mini-batak-pro": ("Mini Batak Pro", "Mini Batak Pro"), "inter-vlan": ("Routage inter-VLAN", "Inter-VLAN routing"),
    "homelab": ("Homelab", "Homelab"), "ipfire": ("Pare-feu IPFire", "IPFire firewall"), "active-directory-dhcp": ("Active Directory et DHCP", "Active Directory and DHCP"),
    "deux-reseaux": ("Deux réseaux IP", "Two IP networks"), "postes-svfi": ("Postes chez SVFI", "Workstations at SVFI"),
}

# Versions courtes pour le CV (français, une page)
CV_CYBER = ["DNS, tunnel Cloudflare sans port ouvert, conformité RGPD, sauvegardes", "Six audits de sécurité menés avec l'IA, plus de 50 points corrigés"]
CV_BATAK = ["VLAN et trunk Cisco, Proxmox, pare-feu IPFire à quatre zones, serveur Node-RED et MQTT en DMZ", "Flux MQTT bloqué diagnostiqué dans les journaux du pare-feu"]
CV_COMPETENCES = [   # même ordre que COMPETENCES
    "Cisco IOS (console, SSH), VLAN, trunk, routage inter-VLAN, adressage IPv4, sous-réseaux, DNS (TP)",
    "pare-feu IPFire, DMZ, filtrage, segmentation, lecture de journaux, notions de RGPD (TP et projet)",
    "Windows Server (Active Directory, GPO, DHCP), Linux Debian (DHCP, SSH), Bash (TP)",
    "Proxmox, machines virtuelles raccordées aux VLAN (TP)",
    "assistance aux utilisateurs, postes Windows, PowerShell, Winget, dépannage matériel (entreprise)",
    "C/C++ sur Arduino, lecture de schémas, brasage (bases)",
]

# --- Cyber : détail -------------------------------------------------------------
CYBER = dict(
    intro=("Un serveur Discord empile souvent cinq ou six bots différents. J'ai voulu un seul bot, gratuit et modulable, qui remplace les autres : modération, automod, tickets, niveaux, giveaways et vérification, avec en plus un module pour réviser les réseaux au niveau CCNA.",
           "A Discord server often stacks five or six different bots. I wanted a single free and modular bot to replace them: moderation, automod, tickets, levels, giveaways and verification, plus a module to revise networking at CCNA level."),
    role=("Porteur du projet et responsable de l'infrastructure. Le code a été écrit avec l'IA Claude, utilisée comme développeur et formateur. De mon côté :",
          "Project owner, in charge of the infrastructure. The code was written with the AI Claude, used as developer and tutor. My part:"),
    faits=[
        ("Définir les besoins, prioriser les versions et tester chaque livraison sur mes serveurs", "Defining the requirements, prioritising versions and testing every release on my servers"),
        ("Configurer l'infrastructure : nom de domaine (OVH), DNS et sécurité (Cloudflare), GitHub, portail développeur Discord, hébergeur", "Setting up the infrastructure: domain name (OVH), DNS and security (Cloudflare), GitHub, Discord developer portal, hosting provider"),
        ("Faire réaliser avec l'IA six audits de sécurité, dont un test d'intrusion de mes propres services, et décider quoi corriger", "Having the AI run six security audits, including a penetration test of my own services, and deciding what to fix"),
        ("Documenter tout le projet, étape par étape", "Documenting the whole project, step by step"),
    ],
    chiffres=[
        (("20 à 61", "20 to 61"), ("commandes, en français et en anglais, du 25 au 30 octobre 2026", "commands, in French and English, from 25 to 30 October 2026")),
        (("6 audits", "6 audits"), ("de sécurité menés avec l'IA, plus de 50 points corrigés", "security audits run with AI, over 50 issues fixed")),
        (("0 faille", "0 flaws"), ("critique ou élevée au dernier audit", "of critical or high severity in the last audit")),
        (("0 port", "0 ports"), ("ouvert sur ma box : le panel passe par un tunnel Cloudflare", "open on my router: the panel goes through a Cloudflare tunnel")),
    ],
    place=[
        (("Réseau", "Network"), ("DNS (A, CNAME, TXT, SPF, DMARC), domaine cyberbot.fr en HTTPS, tunnel Cloudflare, problème IPv4/IPv6 résolu.", "DNS (A, CNAME, TXT, SPF, DMARC), cyberbot.fr over HTTPS, Cloudflare tunnel, IPv4/IPv6 issue solved.")),
        (("Sécurité", "Security"), ("Secrets jamais publiés, moindre privilège, protections contre le XSS, le CSRF et le SSRF, sauvegardes automatiques. Panel d'abord fermé par Cloudflare Access, puis ouvert à tous après un audit dédié.", "Secrets never published, least privilege, protection against XSS, CSRF and SSRF, automatic backups. The panel was first locked behind Cloudflare Access, then opened to everyone after a dedicated audit.")),
        (("RGPD", "GDPR"), ("Commande /mesdonnees (accès et effacement), suppression automatique des données, politique de confidentialité et mentions légales.", "A /mesdonnees command (access and erasure), automatic data deletion, privacy policy and legal notice.")),
        (("Données", "Data"), ("Passage de fichiers JSON à une base SQLite, avec import automatique et repli de secours.", "Move from JSON files to an SQLite database, with automatic import and a fallback.")),
        (("Incident", "Incident"), ("Serveur supprimé par l'hébergeur : retour en local, régénération de tous les secrets, mise en place de sauvegardes.", "Server deleted by the hosting provider: back to running locally, all secrets regenerated, backups set up.")),
        (("Module CCNA", "CCNA module"), ("47 fiches de cours, 498 questions de quiz, un glossaire et un défi du jour.", "47 lessons, 498 quiz questions, a glossary and a daily challenge.")),
    ],
    appris=("Lire un message d'erreur avant de paniquer, toujours avoir une sauvegarde, ne pas confier l'essentiel à un hébergement gratuit, et piloter un projet avec des règles claires, des tests systématiques et une bonne documentation.",
            "Read an error message before panicking, always keep a backup, never trust free hosting with what matters, and run a project with clear rules, systematic testing and good documentation."),
    schema=("Le visiteur arrive chez Cloudflare, puis le connecteur du tunnel, installé sur ma machine, transmet la demande au panel en local. Aucun port n'est ouvert sur ma box.",
            "Visitors reach Cloudflare, then the tunnel connector installed on my machine passes the request to the panel locally. No port is open on my router."),
)

# --- À propos -------------------------------------------------------------------
PROPOS = [
    ("Je m'appelle Enzo et j'habite à Sablons-sur-Huisne, dans le Perche. Je suis curieux, compréhensif et posé : je cherche à comprendre avant d'agir.",
     "My name is Enzo and I live in Sablons-sur-Huisne, in the Perche region of France. I am curious, understanding and composed: I try to understand before I act."),
    ("Ce qui me passionne, ce sont les réseaux et la curiosité de comprendre les systèmes. Après mon BTS, je veux me spécialiser en cybersécurité, toujours en alternance : dans ce domaine, l'expérience en entreprise est essentielle.",
     "What drives me is networking and the curiosity to understand how systems work. After my BTS I want to specialise in cybersecurity, still as a work-study student: in this field, company experience is essential."),
]
LOISIRS = [
    (("Piano", "Piano"), ("Cinq ans de pratique, d'abord en autodidacte, et une deuxième année à l'école de musique Lucien Blin de Nogent-le-Rotrou.",
                          "Five years of practice, self-taught at first, and a second year at the Lucien Blin music school in Nogent-le-Rotrou.")),
    (("Rugby", "Rugby"), ("Sixième saison au RCPN, le club de Nogent-le-Rotrou, au poste de centre, surtout en U19 avec quelques matchs en senior.",
                          "Sixth season at RCPN, the Nogent-le-Rotrou club, playing centre, mostly in the U19 team with a few senior games.")),
]

# Traduction des mots écrits dans les schémas (outils/schemas/*.svg)
SCHEMAS_EN = {
    "Routeur 2901": "Router 2901", "Routeur": "Router", "Réseau amont": "Upstream", "Poste d'admin": "Admin PC", "Borne Wi-Fi": "Wi-Fi AP",
    "Serveur FTP": "FTP server", "IP attribuées par DHCP": "IPs assigned by DHCP", "réseau de test isolé": "isolated test network",
    "Installation réussie": "Installation successful", "Poste prêt": "Computer ready",
    "Ma machine · PC, puis homelab": "My machine · PC, then homelab", "Membres Discord": "Discord members", "sur leurs serveurs": "on their servers",
    "Administrateurs": "Administrators", "ouvrent panel.cyberbot.fr": "open panel.cyberbot.fr", "en HTTPS": "over HTTPS", "Visiteurs": "Visitors",
    "découvrent le bot": "discover the bot", "sur cyberbot.fr": "on cyberbot.fr", "API Discord": "Discord API", "+ OAuth2 pour le panel": "+ OAuth2 for the panel",
    "DNS de cyberbot.fr": "DNS for cyberbot.fr", "Tunnel sortant · HTTPS": "Outbound tunnel · HTTPS", "site vitrine, guide,": "showcase site, guide,",
    "pages légales": "legal pages", "Bot Cyber": "Cyber bot", "61 commandes · FR / EN": "61 commands · FR / EN", "SQLite + sauvegardes": "SQLite + backups",
    "Panel web (Express)": "Web panel (Express)", "ouvert à tous via le tunnel": "open to all through the tunnel", "écoute sur 127.0.0.1 (local)": "listens on 127.0.0.1 (local)",
    "Dépôt GitHub privé": "Private GitHub repository", "code du bot, jamais": "bot code, never", "les secrets (.env)": "the secrets (.env)",
    "tunnel chiffré": "encrypted tunnel", "commandes slash": "slash commands", "tunnel chiffré (aucun port ouvert)": "encrypted tunnel (no open port)",
    "déploiement du code": "code deployment", "site public": "public website",
}
