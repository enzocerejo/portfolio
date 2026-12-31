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
    "mobilite": ("Permis voiture, prêt à déménager pour l'école et l'entreprise", "Driving licence, ready to relocate for the school and the company"),
    "phrase": ("Enzo Cerejo recherche une alternance en licence, licence professionnelle ou bachelor en cybersécurité et réseaux, pour la rentrée de septembre 2028. Il a le permis voiture et peut déménager.",
               "Enzo Cerejo is looking for a work-study place on a bachelor's or professional bachelor's degree in cybersecurity and networks, starting in September 2028. He has a driving licence and can relocate."),
}

ESSENTIEL = [
    (("Situation", "Current position"), ("1re année de BTS CIEL, en alternance chez SOPARCO SAS jusqu'en août 2028", "First year of the BTS CIEL, work-study at SOPARCO SAS until August 2028")),
    (("Diplôme obtenu", "Diploma earned"), ("Bac professionnel CIEL, mention Bien, 2026", "Vocational baccalaureate CIEL, with honours, 2026")),
    (("Certificats", "Certificates"), ("3 certificats Cisco Networking Academy, CCNA module 1 en cours", "3 Cisco Networking Academy certificates, CCNA module 1 in progress")),
    (("Projets en ligne", "Live projects"), ("FeelEat, application de musculation et nutrition (feeleat.pro), Vitrine du Perche, sites pour les professionnels (vitrineduperche.fr). Aussi : Cyber, bot Discord", "FeelEat, a strength training and nutrition app (feeleat.pro), Vitrine du Perche, websites for local businesses (vitrineduperche.fr). Also: Cyber, a Discord bot")),
    (("Langues", "Languages"), ("Français natif, anglais B1", "French (native), English B1")),
    (("Mobilité", "Mobility"), RECHERCHE["mobilite"]),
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
         outils=["IPFire", "DMZ", ("Filtrage", "Filtering"), ("RGPD", "GDPR")], preuves=["mini-batak-pro", "ipfire"]),
    dict(nom=("Systèmes", "Systems"), niveau=("Pratiqué en TP", "Practised in labs"),
         txt=("Windows Server : domaine Active Directory, utilisateurs, GPO, DHCP. Linux Debian : DHCP, administration en SSH, Node-RED et broker MQTT Mosquitto.",
              "Windows Server: Active Directory domain, users, GPOs, DHCP. Debian Linux: DHCP, administration over SSH, Node-RED and the Mosquitto MQTT broker."),
         outils=["Windows Server", "Active Directory", "Debian", "DHCP", "MQTT"], preuves=["sully26", "active-directory-dhcp", "mini-batak-pro"]),
    dict(nom=("Virtualisation", "Virtualisation"), niveau=("Pratiqué en TP", "Practised in labs"),
         txt=("Machines virtuelles sous Proxmox : pare-feu, serveur et postes de test, raccordés aux bons VLAN.",
              "Virtual machines on Proxmox: firewall, server and test machines, connected to the right VLANs."),
         outils=["Proxmox"], preuves=["sully26", "mini-batak-pro", "homelab"]),
    dict(nom=("Support informatique", "IT support"), niveau=("Pratiqué en entreprise", "Practised in the workplace"),
         txt=("Assistance aux utilisateurs, installation et configuration de postes Windows, automatisation avec PowerShell et Winget, réparation de PC.",
              "User support, installing and configuring Windows computers, automation with PowerShell and Winget, PC repair."),
         outils=["Windows", "PowerShell", "Winget"], preuves=["postes-svfi"]),
    dict(nom=("Électronique et programmation", "Electronics and programming"), niveau=("Bases", "Basics"),
         txt=("Lecture de schémas, brasage en milieu industriel, algorithmique, C/C++ sur Arduino.",
              "Reading schematics, industrial soldering, algorithms, C/C++ on Arduino."),
         outils=["C/C++", "Arduino", ("Brasage", "Soldering")], preuves=[]),
    dict(nom=("Conduite de projet avec l'IA", "Leading projects with AI"), niveau=("Pratiqué en projets personnels", "Practised in personal projects"),
         txt=("Définir le besoin, prioriser, tester chaque version, faire auditer la sécurité et décider quoi corriger. L'IA écrit le code de mes applications ; l'infrastructure, les choix et les vérifications sont de mon ressort.",
              "Defining the need, prioritising, testing every version, having security audited and deciding what to fix. AI writes the code of my apps; the infrastructure, the choices and the checks are mine."),
         outils=["Claude", "Gemini", "GitHub"], preuves=["feeleat", "vitrine-du-perche"]),
]

# --- Projets --------------------------------------------------------------------
# faits : ce qui a été fait ; bilan : résultat ou état du projet
PROJETS = [
    dict(id="feeleat", nom=("FeelEat, musculation et nutrition assistées par IA", "FeelEat, AI-assisted strength training and nutrition"),
         cadre=("Projet personnel, en ligne", "Personal project, live"), quand=("Depuis décembre 2026", "Since December 2026"), date="2026-12", lien=("https://feeleat.pro", "feeleat.pro"),
         image=("feeleat-accueil.webp", 1000, 625, ("Page de connexion de FeelEat, sur ordinateur.", "FeelEat sign-in page, on a computer.")),
         court=("Une application web gratuite pour suivre ses séances et ses repas. L'IA estime les macros d'un plat à partir d'une photo et compose des séances sur mesure.",
                "A free web app to track workouts and meals. The AI estimates the macros of a dish from a photo and builds custom workouts."),
         titre_faits=("Ce que fait l'application", "What the app does"),
         faits=[
             ("Analyse d'un repas par photo ou par description, avec l'IA Gemini", "Meal analysis from a photo or a description, with the Gemini AI"),
             ("Séances guidées avec surcharge progressive, temps de repos conseillé et suivi des charges", "Guided workouts with progressive overload, suggested rest times and load tracking"),
             ("Scan de codes-barres relié à la base Open Food Facts", "Barcode scanning connected to the Open Food Facts database"),
             ("Classement de force selon la formule DOTS et duels en direct entre amis", "Strength ranking based on the DOTS formula and live duels between friends"),
             ("Fonctionnement hors ligne, puis synchronisation avec Supabase", "Works offline, then syncs with Supabase"),
             ("Mise en ligne automatique, bloquée si un test ou un contrôle de sécurité échoue", "Automatic deployment, blocked if a test or a security check fails"),
         ],
         probleme=("Les fonctions IA étaient indisponibles. Quatre causes se cachaient l'une derrière l'autre : session expirée, droits manquants dans la base, mauvais routage vers le modèle, puis crédits de l'API épuisés.",
                   "The AI features were unavailable. Four causes were hiding behind one another: an expired session, missing database permissions, wrong routing to the model, then exhausted API credits."),
         bilan=("Application en ligne, réservée aux 18 ans et plus. Le code est écrit avec l'IA.", "Live app, for people aged 18 and over. The code is written with AI."),
         outils=["JavaScript", "Supabase", "PostgreSQL", "Gemini", "GitHub Actions", "Playwright"]),
    dict(id="vitrine-du-perche", nom=("Vitrine du Perche, sites internet pour les professionnels", "Vitrine du Perche, websites for local businesses"),
         cadre=("Ma micro-entreprise", "My sole-trader business"), quand=("Depuis novembre 2026", "Since November 2026"), date="2026-11", lien=("https://vitrineduperche.fr", "vitrineduperche.fr"),
         image=("vitrine-du-perche-accueil.webp", 1000, 612, ("Page d'accueil de Vitrine du Perche. Les entreprises montrées en exemple sont imaginaires.", "Home page of Vitrine du Perche. The businesses shown as examples are fictitious.")),
         court=("Je crée des sites internet et des fiches Google pour les artisans, commerces, restaurants et gîtes, depuis le Perche.",
                "I create websites and Google business profiles for tradespeople, shops, restaurants and holiday lets, from the Perche region."),
         faits=[
             ("Site de l'activité, avec quatre exemples à essayer : artisan, commerce, restaurant et gîte", "The business website, with four examples to try: tradesperson, shop, restaurant and holiday let"),
             ("Offres, conditions de vente, mentions légales et politique de confidentialité", "Services, terms of sale, legal notice and privacy policy"),
             ("Espace client relié à Supabase", "Client area connected to Supabase"),
             ("Mise en ligne automatique après des tests de sécurité", "Automatic deployment after security tests"),
         ],
         bilan=("Site en ligne. Le code est écrit avec l'IA Claude ; je m'occupe de l'offre, des échanges et des choix.", "Website live. The code is written with the AI Claude; I take care of the services, the conversations and the choices."),
         outils=["HTML", "CSS", "JavaScript", "Supabase", "GitHub Actions"]),
    dict(id="sully26", nom=("Sully26, mon carnet technique sur deux ans", "Sully26, my two-year technical logbook"),
         cadre=("Projet personnel, en cours", "Personal project, in progress"), quand=("2026 – 2028", "2026 – 2028"), date="2026-11",
         court=("Garder une trace précise de ce que j'apprends à faire en deux ans : chaque manipulation est notée étape par étape, avec ses captures et la raison de chaque réglage.",
                "Keeping a precise record of what I learn to do over two years: every task is written up step by step, with screenshots and the reason for each setting."),
         titre_faits=("Compétences documentées et prochaines étapes", "Skills documented and next steps"),
         faits=[
             ("Créer une machine virtuelle serveur sous Proxmox : contrôleur VirtIO SCSI, agent QEMU, 2 cœurs, 4 Go de mémoire, disque de 50 Go", "Creating a server virtual machine on Proxmox: VirtIO SCSI controller, QEMU agent, 2 cores, 4 GB of memory, 50 GB disk"),
             ("Installer Windows Server 2022 et charger un pilote de stockage pendant l'installation", "Installing Windows Server 2022 and loading a storage driver during setup"),
             ("Préparer un poste client Windows 10 sur le même réseau, avec du matériel émulé (disque IDE, carte Intel E1000) reconnu sans pilote", "Preparing a Windows 10 client on the same network, with emulated hardware (IDE disk, Intel E1000 card) recognised without extra drivers"),
             ("Prochaine étape : adresse IP fixe, puis domaine Active Directory et DNS", "Next step: static IP address, then the Active Directory domain and DNS"),
             ("Ensuite : stockage TrueNAS, serveur FTP et web sécurisé, pare-feu IPFire, téléphonie FreePBX", "After that: TrueNAS storage, secure FTP and web server, IPFire firewall, FreePBX telephony"),
             ("Je fais les manipulations et les captures ; l'IA m'aide à les classer et à rédiger les explications", "I do the work and take the screenshots; AI helps me sort them and write the explanations"),
         ],
         probleme=("L'installation de Windows Server ne voyait aucun disque : le contrôleur VirtIO SCSI n'est pas pris en charge d'origine. J'ai chargé son pilote depuis l'image VirtIO.",
                   "The Windows Server setup could not see any disk: the VirtIO SCSI controller is not supported out of the box. I loaded its driver from the VirtIO image."),
         outils=["Proxmox", "VirtIO", "Windows Server 2022", "Windows 10"]),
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
         court=("Un mini PC à la maison pour reprendre les TP dans un environnement de test et héberger mes projets.",
                "A mini PC at home to redo my labs in a test environment and host my projects."),
         faits=[
             ("Machines Linux, Windows et Kali Linux pour reprendre les TP réseau", "Linux, Windows and Kali Linux machines to redo network labs"),
             ("Approfondir DHCP, DNS, les pare-feu et la sécurisation d'un serveur", "Going further with DHCP, DNS, firewalls and server hardening"),
             ("Héberger mes projets dans des conteneurs Docker, sans port exposé, derrière un tunnel Cloudflare", "Hosting my projects in Docker containers, with no exposed port, behind a Cloudflare tunnel"),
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
    dict(id="cyber", nom=("Cyber, bot Discord", "Cyber, a Discord bot"),
         cadre=("Projet personnel, en ligne", "Personal project, live"), quand=("Depuis octobre 2026", "Since October 2026"), date="2026-10", lien=("https://cyberbot.fr", "cyberbot.fr"),
         court=("Un bot Discord gratuit : modération, tickets, niveaux et sondages. J'ai mené le projet et mis en place l'infrastructure ; le code est écrit avec l'IA Claude.",
                "A free Discord bot: moderation, tickets, levels and polls. I led the project and set up the infrastructure; the code is written with the AI Claude."),
         faits=[],
         outils=["Discord", "Cloudflare", "SQLite"]),
]

# Noms courts, pour les renvois depuis les compétences
NOMS_COURTS = {
    "cyber": ("Cyber", "Cyber"), "feeleat": ("FeelEat", "FeelEat"), "vitrine-du-perche": ("Vitrine du Perche", "Vitrine du Perche"), "sully26": ("Sully26", "Sully26"), "mini-batak-pro": ("Mini Batak Pro", "Mini Batak Pro"), "inter-vlan": ("Routage inter-VLAN", "Inter-VLAN routing"),
    "homelab": ("Homelab", "Homelab"), "ipfire": ("Pare-feu IPFire", "IPFire firewall"), "active-directory-dhcp": ("Active Directory et DHCP", "Active Directory and DHCP"),
    "deux-reseaux": ("Deux réseaux IP", "Two IP networks"), "postes-svfi": ("Postes chez SVFI", "Workstations at SVFI"),
}

# Versions courtes pour le CV (français, une page)
CV_FEELEAT = ["Séances guidées, analyse des repas par photo avec l'IA Gemini, mode hors ligne ; mise en ligne bloquée si un test échoue"]
CV_VITRINE = ["Création de sites internet et de fiches Google pour les professionnels ; offre, échanges avec les clients et mise en ligne"]
CV_BATAK = ["VLAN et trunk Cisco, Proxmox, pare-feu IPFire à quatre zones, serveur Node-RED et MQTT en DMZ", "Flux MQTT bloqué diagnostiqué dans les journaux du pare-feu"]
CV_COMPETENCES = [   # même ordre que COMPETENCES (la dernière, propre au site, n'y est pas)
    "Cisco IOS (console, SSH), VLAN, trunk, routage inter-VLAN, adressage IPv4, sous-réseaux, DNS (TP)",
    "pare-feu IPFire, DMZ, filtrage, segmentation, lecture de journaux, notions de RGPD (TP et projet)",
    "Windows Server (Active Directory, GPO, DHCP), Linux Debian (DHCP, SSH), Bash (TP)",
    "Proxmox, machines virtuelles raccordées aux VLAN (TP)",
    "assistance aux utilisateurs, postes Windows, PowerShell, Winget, dépannage matériel (entreprise)",
    "C/C++ sur Arduino, lecture de schémas, brasage (bases)",
]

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

# --- Accueil : une forme de la scène animée par étape ----------------------------
# (projet, titre court) ; la forme porte le même nom que le projet dans assets/scripts/scene.js
VITRINES = [
    ("mini-batak-pro", ("Mini Batak Pro", "Mini Batak Pro"), ("Quatre zones, un pare‑feu, seulement les flux utiles.", "Four zones, one firewall, only the traffic that is needed.")),
    ("sully26", ("Sully26", "Sully26"), ("Deux ans de pratique, notés étape par étape.", "Two years of practice, written up step by step.")),
    ("feeleat", ("FeelEat", "FeelEat"), ("L'IA regarde l'assiette et prépare la séance.", "The AI looks at the plate and plans the workout.")),
    ("vitrine-du-perche", ("Vitrine du Perche", "Vitrine du Perche"), ("Mettre les métiers du Perche en vitrine.", "A shop window for the trades of the Perche.")),
]

# L'essentiel : les critères que les recruteurs et les écoles regardent en premier, dans leur ordre
# (étude Apec 2025 sur l'alternance, Parcoursup, France Travail ; voir README)
CRITERES = [
    (("Mon projet", "My goal"), ("Me spécialiser en cybersécurité, toujours en alternance : dans ce domaine, l'expérience en entreprise est essentielle.", "To specialise in cybersecurity, still as a work-study student: in this field, company experience is essential.")),
    (("En entreprise", "At work"), ("Technicien informatique en alternance chez SOPARCO SAS jusqu'en août 2028, après des stages chez SVFI et WI Informatique.", "Work-study IT technician at SOPARCO SAS until August 2028, after placements at SVFI and WI Informatique.")),
    (("Avec les autres", "With others"), ("J'aide les utilisateurs des bureaux et des ateliers. Au rugby, je joue ma sixième saison dans le même club.", "I support office and workshop users. In rugby, I am playing my sixth season with the same club.")),
    (("Diplômes", "Diplomas"), ("Bac pro CIEL mention Bien, BTS CIEL en cours, trois certificats Cisco.", "Vocational baccalaureate CIEL with honours, BTS CIEL in progress, three Cisco certificates.")),
    (("Technique", "Technical skills"), ("VLAN, pare-feu, Active Directory, Proxmox, pratiqués en TP et dans un projet complet.", "VLANs, firewalls, Active Directory, Proxmox, practised in labs and in one complete project.")),
]

# Son goût pour la création avec l'IA (formulé par Enzo le 31/12/2026 : « cet outil magique »)
IDEES = dict(
    titre=("Créer avec l'IA", "Creating with AI"),
    phrase=("J'ai une idée, et elle prend vie.", "I have an idea, and it comes to life."),
    txt=[("Ce que j'aime avec l'IA, c'est créer. Je pars d'une idée, je la décris en français, et elle devient une application que tout le monde peut ouvrir. Pour moi, c'est un outil magique.",
          "What I love about AI is creating. I start from an idea, describe it in plain words, and it becomes an app anyone can open. To me, it is a magical tool."),
         ("La magie ne fait pas tout. C'est moi qui choisis ce qui mérite d'exister, qui teste chaque version et qui décide quoi corriger.",
          "Magic does not do everything. I choose what deserves to exist, I test every version and I decide what to fix.")],
)

# --- Ce qu'une IA lit : questions, réponses et nœud des données structurées montré à côté
# (question, réponse, "Type clé clé…" dans le JSON-LD de l'accueil)
QUESTIONS = [
    (("Que recherche Enzo ?", "What is Enzo looking for?"),
     ("Une alternance en licence, licence professionnelle ou bachelor en cybersécurité et réseaux, à partir de septembre 2028, après son BTS CIEL.",
      "A work-study place on a bachelor's or professional bachelor's degree in cybersecurity and networks, from September 2028, after his BTS CIEL."),
     "Person name seeks"),
    (("A-t-il une expérience en entreprise ?", "Does he have company experience?"),
     ("Oui. Il est technicien informatique en alternance chez SOPARCO SAS jusqu'en août 2028. Avant cela, il a fait des stages chez SVFI Informatique, WI Informatique et Optymum Electronic.",
      "Yes. He is a work-study IT technician at SOPARCO SAS until August 2028. Before that, he did placements at SVFI Informatique, WI Informatique and Optymum Electronic."),
     "Person name jobTitle worksFor affiliation"),
    (("Quels diplômes et certificats a-t-il ?", "What diplomas and certificates does he have?"),
     ("Un bac professionnel CIEL, mention Bien, obtenu en 2026, et trois certificats Cisco Networking Academy. Le premier module du CCNA est en cours.",
      "A vocational baccalaureate CIEL, with honours, earned in 2026, and three Cisco Networking Academy certificates. The first CCNA module is in progress."),
     "Person name hasCredential"),
    (("Quels projets a-t-il menés ?", "What projects has he led?"),
     ("Deux projets créés avec l'IA sont en ligne : l'application FeelEat et le site Vitrine du Perche. Avec Sully26, un projet personnel, il documente étape par étape ses compétences techniques pendant deux ans. Au lycée, il a mené Mini Batak Pro, un réseau segmenté avec un pare-feu à quatre zones.",
      "Two projects created with AI are live: the FeelEat app and the Vitrine du Perche website. With Sully26, a personal project, he documents his technical skills step by step over two years. At school he completed Mini Batak Pro, a segmented network with a four-zone firewall."),
     "ItemList name itemListElement"),
    (("Écrit-il le code lui-même ?", "Does he write the code himself?"),
     ("Pas celui de ses applications : il est écrit avec l'IA, et c'est dit sur chaque projet. Enzo définit le besoin, met en place l'infrastructure, teste et décide. Les configurations réseau, elles, sont faites en TP, en ligne de commande.",
      "Not for his apps: that code is written with AI, and each project says so. Enzo defines the need, sets up the infrastructure, tests and decides. The network configurations are done in labs, from the command line."),
     "Person name knowsAbout"),
]
CONSIGNE = ("Lis https://enzocerejo.fr/llms.txt et dis-moi en quoi le profil d'Enzo Cerejo correspond, ou non, à mon offre : ",
            "Read https://enzocerejo.fr/llms.txt and tell me how Enzo Cerejo's profile does, or does not, match my offer: ")
