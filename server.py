import os,json,secrets,threading,random,urllib.request,time,re
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from pathlib import Path
rooms={}; lock=threading.RLock(); root=Path(__file__).parent/'public'
THEMES=[["café|cafet|croissant|espresso",["Ton expresso vient de rejoindre le domaine Active Directory.","Le filtre à café a bloqué trois paquets TCP.","La machine à café réclame une licence par tasse.","Le croissant est en RAID 5, mais le beurre manque.","Le déca est interdit en salle serveur."]],["glpi|ticket|helpdesk",["Le ticket est parti en congé sans solde.","Le support a escaladé le problème au troisième étage, sans ascenseur.","Ton ticket a été résolu par une chaise de bureau.","Le SLA est désormais exprimé en années-lumière.","Le formulaire demande le numéro de série du sandwich."]],["sage|x3|excel|tableur",["La cellule B12 vient de démissionner.","Sage exige un devis pour additionner deux croissants.","La formule a été remplacée par une recette de crêpes.","Le tableur a déclaré la guerre aux virgules.","Le stock de souris est négatif depuis 1998."]],["veeam|sauvegard|backup|restaur",["La sauvegarde de demain contient le déjeuner d'hier.","Le jambon a été restauré sur le mauvais serveur.","La corbeille réclame un plan de reprise d'activité.","La disquette a demandé une extension de capacité.","Le snapshot du lundi refuse de devenir vendredi."]],["rgpd|dpo|cnil|consent",["La CNIL exige le consentement de la multiprise.","Le grille-pain exerce son droit à l'oubli.","Le câble USB a demandé une copie de ses données.","Le registre des traitements contient une raclette.","La souris a désigné son propre DPO."]],["vpn|forti|réseau|rj45|wifi|dhcp|dns",["Ton paquet réseau a raté sa correspondance à Dijon.","Le VPN débouche dans le placard à balais.","Le pare-feu est réglé sur chaleur tournante.","Le DHCP a donné une IP au radiateur.","Le câble RJ45 est en RTT jusqu'à jeudi."]],["imprim|papier|toner|scanner",["Le bac à papier est en congé parental.","Le toner est certifié goût chocolat.","L'imprimante exige une réunion avant chaque page.","Le bourrage papier a ouvert un ticket contre toi.","Le scanner refuse les documents sans moustache."]],["windows|mise à jour|serveur|linux|ram",["Le serveur est passé en mode raclette.","Windows a prévu un redémarrage en 2042.","La RAM a été livrée sous forme de purée.","Le noyau Linux a glissé sur une peau de banane.","Le BIOS réclame un mot de passe en alexandrins."]],["kelio|badge|pointage",["Le grille-pain a badgé trois heures supplémentaires.","Ton badge est en télétravail depuis lundi.","La pointeuse a compté le café comme congé payé.","Le portail demande une empreinte de camembert.","Le planning est désormais calculé en secondes de sieste."]],["3cx|téléphone|teams|réunion",["Le standard a transféré ton appel à une pomme de terre.","La réunion Teams a été compressée en un fichier vide.","Le téléphone sonne uniquement en morse.","Le micro a nommé le haut-parleur responsable de service.","La visioconférence est passée en mode aquarium."]],["budget|devis|licence|achat",["Le budget a été validé en monnaie Monopoly.","La licence est valable uniquement les années bissextiles.","Le devis comprend trois kilos de fibre optique.","La comptabilité a amorti un sandwich sur vingt ans.","Le fournisseur livre les serveurs à pédales."]],["ovh|cloud|nuage|datacenter",["Le cloud est annoncé pluvieux avec risque de fichiers ZIP.","Le datacenter a été déplacé dans un cumulonimbus.","Le stockage objet refuse les objets contondants.","La sauvegarde externe est partie en vacances.","Le nuage demande un parapluie homologué."]],["teamviewer|remote|distance|bureau",["Le bureau distant se trouve au fond du jardin.","La souris a pris le contrôle du technicien.","La session est bloquée derrière un rideau.","Le clavier distant a demandé un remboursement kilométrique.","Le poste distant est parti chercher du pain."]],["active directory|annuaire|groupe|compte|mot de passe",["Le groupe des administrateurs du café est complet.","Le mot de passe doit contenir un fromage et deux voyelles.","L'annuaire a classé le directeur dans les périphériques.","Le compte du stagiaire a été promu cafetière.","Le domaine exige un passeport pour chaque souris."]],["vendredi|week.end|lundi|production|panne",["Vendredi à 16h59, même les câbles ont peur.","La production a déposé un préavis de grève.","Le lundi a été désinstallé sans sauvegarde.","Le serveur refuse de travailler après le goûter.","La panne a été reportée à la prochaine réunion."]]]
GENERIC=["Le comité des périphériques valide cette absurdité à l'unanimité.","Le jury attribue trois barrettes de beurre à cette invention.","Cette procédure est homologuée par le ministère du bricolage numérique.","Le stagiaire vient de rédiger une documentation de 400 pages sur le sujet.","Le règlement interdit pourtant les chaussettes en fibre optique.","La DSI déclare cette proposition incompatible avec la logique humaine.","Le responsable du café exige un audit de la situation.","Le système a répondu en langage de grille-pain.","La commission a voté à main levée avec des souris sans fil.","Cette invention mérite un brevet de mauvaise foi informatique."]
EXAMPLES=["Je virtualise la machine à café dans un serveur en carton.","Je sauvegarde un croissant dans Veeam et je restaure le beurre.","Je branche un câble RJ45 dans une raclette.","Je demande au DPO le consentement de mon grille-pain.","Je compresse une réunion Teams dans une boîte à chaussures.","Je synchronise Excel avec le distributeur de boissons.","Je mets Sage X3 en mode tracteur.","Je transforme un ticket GLPI en abonnement au fromage.","Je badge sur Kelio avec une disquette.","Je migre le parking dans le cloud.","Je configure le pare-feu en chaleur tournante.","Je télécharge de la RAM pour mon sandwich.","Je connecte une imprimante au réseau des pigeons.","Je chiffre les données avec des chiffres romains.","Je redémarre le lundi pour arriver vendredi.","Je donne une IP à la chaise du directeur.","Je mets le serveur en télétravail dans le frigo.","Je déploie Windows sur une cafetière.","Je prends le contrôle du grille-pain avec TeamViewer.","Je commande une licence pour mon parapluie."]
THEMES.extend([["chien|chat|hamster|pigeon|canard|poule|licorne|animal|girafe|lama|escargot|pingouin",["Le hamster a obtenu les droits administrateur sans passer le test du fromage.","Le canard refuse le protocole TCP sans une mare homologuée.","Le pigeon a livré le paquet réseau avec trois jours d'avance.","La licorne a saturé le port série avec son arc-en-ciel.","Le lama a craché dans le lecteur de badges.","Le chat a ouvert un ticket pour manque de souris.","Le pingouin exige une licence Linux pour sa banquise.","L'escargot est responsable du très haut débit."]],["pizza|raclette|fromage|sandwich|croissant|patate|pomme|banane|beurre|saucisse|choucroute|tartiflette",["La raclette a obtenu sa certification sans gluten numérique.","Le fromage est chiffré mais la croûte reste accessible.","La pizza réclame une adresse IP par tranche.","Le sandwich est en attente de validation du jambon.","La tartiflette a fait sauter le quota de stockage.","La choucroute est incompatible avec le protocole de la moutarde.","Le croissant a passé son entretien annuel avec le beurre.","La pomme de terre vient de réussir son audit de sécurité."]],["tracteur|voiture|moto|vélo|camion|parking|avion|fusée|train|trottinette",["Le tracteur a demandé une mise à jour de son GPS en marche arrière.","La fusée ne peut pas décoller sans ticket GLPI.","Le train a raté la correspondance avec le serveur DNS.","Le parking est complet depuis sa virtualisation.","La trottinette est en attente d'un permis de connexion.","Le camion a livré un nuage de remplacement.","Le vélo a perdu sa chaîne de certificats.","La moto tourne sur trois cylindres et deux adresses IP."]],["frigo|four|micro.onde|grille.pain|radiateur|aspirateur|lave.linge|balai|cafetière",["Le frigo refuse les connexions à température ambiante.","Le four a installé une mise à jour en chaleur tournante.","Le balai est certifié compatible avec les poussières numériques.","L'aspirateur a supprimé les fichiers temporaires et le tapis.","Le lave-linge a passé les données au programme délicat.","Le grille-pain exige un certificat de bonne cuisson.","Le radiateur a demandé un audit thermique de la salle serveur.","Le micro-ondes a redémarré avant la fin de la réunion."]],["toilette|chaussette|parapluie|chaise|carton|bureau|cravate|pantoufle|slip",["La chaussette gauche est en conflit d'adresse avec la droite.","Le parapluie a bloqué une attaque par pluie distribuée.","Le carton réclame un inventaire de ses quatre coins.","La chaise de bureau a demandé une promotion au grade de fauteuil.","Le rouleau de papier toilette est en lecture seule.","La cravate refuse de travailler sans nœud réseau.","La pantoufle a obtenu une habilitation de niveau canapé.","Le bureau est en maintenance pour cause de tiroir non déclaré."]],["lune|mars|espace|planète|extraterrestre|satellite|dinosaure|dragon|fantôme",["Le satellite a oublié son mot de passe à trois kilomètres de la Lune.","Le dinosaure refuse de migrer depuis Windows 95.","Le dragon a été nommé responsable du pare-feu.","Le fantôme a ouvert une session sans présence physique.","Mars exige un préavis de trois années-lumière.","La Lune est pleine : plus aucun espace de stockage.","L'extraterrestre a demandé un clavier avec quatre mains.","Le télescope a repéré une imprimante en détresse."]]])
SUBJECTS=["Le comité des périphériques","La cafetière de secours","Le stagiaire du futur","Le syndicat des multiprises","Le ministère du câble orange","Le serveur de la cantine","Le jury des imprimantes","Le modem de 1998","Le directeur des croissants","Le contrôleur des chaussettes","Le service des formulaires imaginaires","Le grand conseil du fromage","Le hamster du support","Le grille-pain de production","Le département des pannes imprévues","Le pingouin du datacenter","Le pigeon de la messagerie","Le responsable du parking virtuel","Le fournisseur de nuages","Le bureau des réclamations du lundi"]
ACTIONS=["exige une attestation de conformité","a déclenché une réunion extraordinaire","refuse toute responsabilité","a lancé une restauration du futur","vient de déposer un recours","a commandé un serveur de remplacement","demande un devis en trois exemplaires","a prononcé une interdiction temporaire","a ouvert un ticket prioritaire","a signé une dérogation exceptionnelle","a convoqué une commission d'urgence","réclame un audit contradictoire","a validé une procédure de secours","a suspendu la licence","a demandé une mise à jour"]
REASONS=["pour cause de croissant non homologué","depuis que le fromage est passé en lecture seule","à la suite d'un incident de pantoufle","avant la prochaine marée de café","sans consulter la souris de service","avec effet rétroactif au jeudi précédent","parce que le câble a pris des vacances","en présence d'un pigeon assermenté","sous réserve du consentement du grille-pain","à condition que le jambon soit sauvegardé","à cause d'un conflit de chaussettes","sur présentation d'un ticket de caisse lunaire","en vertu du règlement des racletteurs","pendant la maintenance du calendrier","pour excès de vitesse en salle serveur","après un vote à bulletin de fromage"]
EXAMPLES.extend(["Je défragmente une girafe avec un câble HDMI.","Je mets un pingouin en quarantaine dans Excel.","Je déclare le fromage responsable du pare-feu et je téléporte la raclette dans Veeam.","Je branche un satellite sur une chaussette et je lui attribue une IP.","Je configure Sage X3 pour livrer des licornes au grille-pain.","Je fais signer un contrat RGPD à un dinosaure en trottinette.","Je restaure le mariage du hamster à partir d'une disquette.","Je transforme le serveur DNS en distributeur de tartiflette.","Je programme une réunion Teams entre un fantôme et une imprimante.","Je demande à Kelio de comptabiliser les heures supplémentaires de la Lune.","Je mets un tracteur en RAID 5 avec trois croissants.","Je migre un escargot dans le cloud avec une licence de pêche.","Je chiffre mon parapluie en fromage et je le synchronise avec Excel.","Je connecte le dragon au VPN de la cantine.","Je virtualise une choucroute dans le parking du directeur.","Je compile une banane en code binaire pour réparer la cafetière.","Je partage la connexion du frigo avec le satellite de la Lune.","Je transfère un appel 3CX vers un pigeon en télétravail.","Je sauvegarde mes pantoufles dans un nuage de moutarde.","Je demande un audit ISO à une pomme de terre en costume."])
EXAMPLES.extend(["Je branche un accordéon sur le serveur DNS pour faire danser les adresses IP.","Je demande au DPO de faire signer un consentement à une courgette sous VPN.","Je transforme le ticket GLPI du directeur en permis de conduire pour escargot.","Je déploie une mise à jour Windows sur un aquarium rempli de disquettes.","Je virtualise un rond-point dans une boîte de camembert.","Je sauvegarde un éternuement dans Veeam et je restaure le mouchoir.","Je connecte une brouette à Teams pour transporter les réunions.","Je configure le DHCP pour distribuer des adresses aux chaussettes orphelines.","Je mets un poulpe en RAID 5 avec huit câbles RJ45.","Je demande à Sage X3 de facturer la pluie au kilo.","Je compile une baguette de pain en langage binaire.","Je transfère le standard 3CX sur un réveil à coucou.","Je migre un château gonflable dans le cloud OVH.","Je chiffre un bouquet de poireaux avec le mot de passe du radiateur.","Je badge sur Kelio avec une tranche de jambon et deux trombones.","Je fais auditer le pare-feu par un hérisson en costume trois pièces.","Je synchronise une boule à facettes avec Active Directory.","Je restaure le mercredi dans une photocopieuse en marche arrière.","Je mets une licorne au support technique avec un casque de chantier.","Je compresse la salle serveur dans une valise à roulettes."])
COUNTER_WINS=[
    "Contre accepté ! Le règlement interdit les croissants à double authentification.",
    "Objection recevable ! Le câble orange témoigne en ta faveur.",
    "Le jury confirme : la raclette n'avait pas son permis de réseau.",
    "Contre magistral ! La commission des imprimantes annule ce déplacement.",
    "Coup de théâtre ! Le modem a retrouvé l'article secret du règlement.",
    "Objection validée ! Le pigeon assermenté a produit une preuve en carton."
]
COUNTER_LOSSES=[
    "Contre refusé ! Ton formulaire est signé avec une chaussette gauche.",
    "Ah non ! Le règlement des multiprises interdit cette objection le lundi imaginaire.",
    "Objection rejetée ! Ton avocat est une cafetière en congé.",
    "Le jury refuse : ton contre est incompatible avec le protocole de la moutarde.",
    "Contre irrecevable ! Le tampon officiel est parti en télétravail.",
    "Le hamster du tribunal a mangé le dossier. Objection rejetée !"
]
def normalize(phrase):
    return ' '.join(re.findall(r'\w+',phrase.lower()))
def absurdity_bonus(phrase,history):
    normalized=normalize(phrase)
    if any(normalize(h['phrase'])==normalized for h in history):return False
    if len(normalized.split())<5:return False
    domains=[
        r'\b(?:serveur|glpi|sage|excel|veeam|vpn|windows|linux|réseau|rj45|dhcp|dns|usb|ip|raid|cloud|ram|dpo|rgpd|kelio|teams|3cx|logiciel|informatique|pare.feu|imprimante|disquette|hdmi)\b',
        r'\b(?:croissant|raclette|fromage|pizza|sandwich|banane|patate|beurre|choucroute|tartiflette|jambon|moutarde|saucisse)\w*',
        r'\b(?:chat|chien|hamster|pigeon|canard|licorne|girafe|lama|escargot|pingouin|dinosaure|dragon|fantôme|extraterrestre)\w*',
        r'\b(?:chaussette|pantoufle|parapluie|grille.pain|frigo|cafetière|toilette|balai|radiateur|aspirateur|carton|micro.onde)\w*',
        r'\b(?:tracteur|moto|fusée|satellite|lune|mars|planète|trottinette|avion|camion|vélo)\w*']
    found=sum(bool(re.search(p,normalized,re.I)) for p in domains)
    absurd_action=bool(re.search(r'virtualis|téléport|sauvegard|chiffr|défragment|compil|synchronis|restaur|install|migr|branch|connect|transform|configur|programm|certifi|déclar|audit|sign',normalized))
    return (found>=3 or (found>=2 and absurd_action)) and not any(h.get('event')=='absurd' for h in history[-3:])
def choose_move(phrase,history):
    # Tirage pondéré sans cycle fixe. Évite de répéter le même événement trois fois.
    events=[(-4,3),(-3,4),(-2,7),(-1,7),(0,4),(1,13),(2,13),(3,12),(4,7),(5,4),('swap',5),('skip',5),('again',5),('zigzag',6),('jump',5)]
    if absurdity_bonus(phrase,history) and random.random()<0.65:return 'absurd',''
    recent=[h.get('event') for h in history[-3:]]
    return random.choices([e for e,w in events],weights=[w*(0.15 if e in recent[-2:] else 0.6 if e in recent else 1) for e,w in events],k=1)[0],''
PRESENTER_OPENINGS=["Stop ! Le règlement vient de se retourner tout seul.","Ah non, non, non ! Ça, c’est le protocole du mardi à l’envers.","Attendez ! La DSI vient de recevoir un fax du futur.","Oh là là ! Le jury a consulté une disquette en état de choc.","Minute papillon ! Le comité des câbles a voté avec les pieds.","Alors là, le règlement part en orbite !","Mais enfin ! Le serveur a avalé son propre organigramme.","Incroyable ! La cafetière vient de déclarer l’état d’urgence informatique.","Silence en régie ! Le modem de secours demande la parole.","Attention, jurisprudence du grille-pain intergalactique !","Oh ! Le tribunal des périphériques vient de perdre son marteau USB.","Attendez, le DPO consulte un pigeon diplômé en comptabilité."]
PRESENTER_SUBJECTS=["Le jury des imprimantes sous-marines","Le directeur des chaussettes connectées","Le hamster en astreinte sur Mars","La cafetière du service juridique","Le fantôme du contrôleur de gestion","Le poulpe du support de niveau huit","Le chariot élévateur de la comptabilité","Le syndicat des câbles qui parlent en dormant","Le dinosaure responsable des mises à jour","La girafe de la salle serveur","Le pigeon délégué à la protection des croissants","Le ministère des mots de passe en pâte feuilletée","Le grille-pain promu administrateur de domaine","Le stagiaire né après sa propre sauvegarde","La licorne du service achats","Le robot de production qui facture ses rêves","Le tribunal des disquettes à roulettes","Le serveur de la cantine en apesanteur","Le modem qui a épousé une imprimante","La commission des parapluies en télétravail","Le réfrigérateur qui dirige les ressources humaines","Le spécialiste du Wi-Fi en milieu fromager","Le pingouin contrôleur de licences","La brigade des multiprises à moustache"]
PRESENTER_ACTIONS=["a envoyé le calendrier au broyeur de fichiers ZIP","a installé trois lundis dans une seule prise USB","a transformé la réunion Teams en élevage de trombones","a facturé une année-lumière de fibre optique à un escargot","a recruté une raclette pour remplacer le serveur DNS","a restauré le beurre à une date antérieure à la naissance de la vache","a donné les droits administrateur à un courant d’air","a branché la Lune sur une prise réseau en forme de merguez","a compressé la direction générale dans une boîte de petits pois","a chiffonné le RGPD pour en faire un avion en papier numérique","a installé un pare-feu dans un aquarium rempli de moutarde","a virtualisé le vendredi dans une chaussette qui ne veut plus rentrer","a remplacé la fibre optique par des spaghettis homologués","a fait pointer un éternuement sur Kelio pendant la pause du mardi","a migré le parking dans le tableau Excel d’une mouche","a sauvegardé le bruit du silence sur une disquette en chocolat","a demandé à Sage X3 de gérer le stock de secondes perdues","a connecté huit grille-pain à un VPN en forme de banane","a déclaré une panne générale sur le bouton qui sert à déclarer les pannes","a remplacé le mot de passe par un orchestre de canards","a déployé Windows sur une brouette qui roule dans le futur","a fait signer un bon de livraison à une ombre en RTT","a classé la gravité terrestre parmi les périphériques non reconnus","a ouvert un ticket GLPI contre la couleur du jeudi"]
PRESENTER_ENDINGS=["mais uniquement si le fromage présente son passeport biométrique.","et le ticket GLPI a été attribué au mercredi qui manque dans le calendrier.","avec interdiction formelle de respirer en haute définition.","parce que le protocole de sécurité exige deux genoux et une licence de pêche.","ce qui a provoqué une fuite de données en forme de choucroute.","et la CNIL demande une signature du soleil avant demain hier.","sous réserve que la souris soit mariée au clavier depuis trois mises à jour.","alors que le service achats refuse de payer en unités de croissants.","et depuis, tous les écrans affichent la température du jambon.","car le règlement interdit les réunions avec un nombre impair de moustaches.","pendant que le prestataire attend un colis livré par le passé.","et le serveur a demandé un congé parental pour ses deux barrettes de RAM.","en vertu de l’article zéro virgule raclette du code informatique.","ce qui a déclenché une alarme au ministère de la soupe numérique.","et la maintenance doit maintenant graisser les voyelles du mot de passe.","à condition que le vendredi fournisse un justificatif de domicile.","mais le responsable qualité a mesuré le débit en chaussettes par minute.","et la comptabilité a amorti le bruit du ventilateur sur mille ans.","parce que le câble orange refuse de travailler sans une cravate en fibre.","et le jury a dû redémarrer sa propre mémoire avec une cuillère."]
PRESENTER_BRIDGES=["À propos de « {mot} », le dossier est encore plus grave :","Et concernant « {mot} », voilà le vrai problème :","Pour « {mot} », application immédiate du règlement extraterrestre :","Avec « {mot} », on déclenche le plan de secours du n’importe quoi :","« {mot} » ? Mais tu ignores la circulaire du grand bazar :","« {mot} » ? Le comité a découvert une anomalie supplémentaire :"]
PRESENTER_TOPICS=[["café|cafet|croissant|espresso","café"],["glpi|ticket|helpdesk","ticket GLPI"],["sage|x3|excel|tableur","tableur"],["veeam|sauvegard|backup|restaur","sauvegarde"],["rgpd|dpo|cnil|consent","RGPD"],["vpn|forti|réseau|rj45|wifi|dhcp|dns|vlan|proxy","réseau"],["imprim|papier|toner|scanner","imprimante"],["windows|mise à jour|serveur|linux|ram|bitlocker","serveur"],["kelio|badge|pointage","badge"],["3cx|téléphone|teams|réunion","réunion"],["budget|devis|licence|achat|comptab","budget"],["ovh|cloud|nuage|datacenter","cloud"],["teamviewer|remote|distance|bureau","bureau distant"],["active directory|annuaire|groupe|compte|mot de passe","annuaire"],["production|maintenance|usine|logistique|qualité","production"],["rh|ressources humaines|cse|juridique","ressources humaines"],["chien|chat|hamster|pigeon|canard|licorne|girafe|lama|escargot|pingouin|poulpe","animal"],["pizza|raclette|fromage|sandwich|patate|banane|beurre|saucisse|tartiflette","gastronomie"]]
def load_voice_bank():
    try:
        manifest=json.loads((root/'voice'/'manifest.json').read_text(encoding='utf-8'))
        clips=manifest.get('clips',{})
        return {topic:[line for line in lines if line in clips and isinstance(clips[line],str) and re.fullmatch(r'[a-z0-9_-]+\.(mp3|wav|ogg)',clips[line]) and (root/'voice'/clips[line]).is_file()] for topic,lines in manifest.get('replies',{}).items() if isinstance(lines,list)}
    except (OSError,ValueError,TypeError,AttributeError):
        return {}
VOICE_BANK=load_voice_bank()
def original_voice_keys():
    try:
        clips=json.loads((root/'voice'/'manifest.json').read_text(encoding='utf-8')).get('clips',{})
        return {key for key,filename in clips.items() if isinstance(filename,str) and re.fullmatch(r'real_[a-z0-9_-]+\.mp3',filename) and (root/'voice'/filename).is_file()}
    except (OSError,ValueError,TypeError,AttributeError):
        return set()
ORIGINAL_VOICE_KEYS=original_voice_keys()

# Short punchlines use intact, existing Phil voice recordings.
SHORT_PRESENTERS=["Contravention pour excès de débit de café !","Interdit de brancher un croissant en USB !","Le jury confirme : la raclette n'avait pas son permis de réseau.","Le serveur a perdu son permis de télétravailler !","Ton dossier est signé par une imprimante absente !","Le jury a détecté du fromage dans le pare-feu !","Le câble a obtenu son permis de conduire !","Ton modem a remporté le concours de raclette !","La cafetière te délivre un laissez-passer !","Le comité des périphériques applaudit !","Le comité des périphériques valide cette absurdité à l'unanimité.","Coup de théâtre ! Le modem a retrouvé l'article secret du règlement."]
SHORT_TOPICS={"café":["Contravention pour excès de débit de café !","Interdit de brancher un croissant en USB !","Ton modem a remporté le concours de raclette !","La cafetière te délivre un laissez-passer !"],"réseau":["Interdit de brancher un croissant en USB !","Le jury confirme : la raclette n'avait pas son permis de réseau.","Le jury a détecté du fromage dans le pare-feu !","Le câble a obtenu son permis de conduire !"],"serveur":["Le serveur a perdu son permis de télétravailler !","Le jury a détecté du fromage dans le pare-feu !"],"imprimante":["Ton dossier est signé par une imprimante absente !"],"gastronomie":["Interdit de brancher un croissant en USB !","Le jury confirme : la raclette n'avait pas son permis de réseau.","Le jury a détecté du fromage dans le pare-feu !","Ton modem a remporté le concours de raclette !"],"ticket GLPI":["Ton dossier est signé par une imprimante absente !"],"RGPD":["Le jury a détecté du fromage dans le pare-feu !","Ton dossier est signé par une imprimante absente !"],"budget":["Ton dossier est signé par une imprimante absente !","La cafetière te délivre un laissez-passer !"],"réunion":["Le comité des périphériques applaudit !"],"production":["Le câble a obtenu son permis de conduire !"],"cloud":["Le serveur a perdu son permis de télétravailler !"]}
# Counter punchlines escalate the challenged player's topic, without another network call.
COUNTER_SUBJECTS={
    "café":"la cafetière","ticket GLPI":"le ticket GLPI","tableur":"le tableau Excel",
    "sauvegarde":"la sauvegarde Veeam","RGPD":"le formulaire RGPD","réseau":"le câble réseau",
    "imprimante":"l'imprimante","serveur":"le serveur","badge":"la badgeuse Kelio",
    "réunion":"la réunion Teams","budget":"le budget informatique","cloud":"le nuage OVH",
    "bureau distant":"le bureau distant","annuaire":"le compte Active Directory",
    "production":"le chariot de production","ressources humaines":"le dossier RH",
    "animal":"le hamster du support","gastronomie":"le sandwich de la cantine"
}
COUNTER_ESCALATIONS=[
    "Le jury exige que {subject} passe son permis de trottinette sur Mars, sous la surveillance de trois pingouins en cravate.",
    "Il faut d'abord envoyer {subject} en formation de claquettes quantiques avec un croissant syndiqué.",
    "Le règlement impose de téléporter {subject} dans une raclette intergalactique et de faire signer le procès-verbal par un poulpe en CDI.",
    "On doit désormais faire homologuer {subject} par le tribunal des chaussettes, après un contrôle technique à dos de licorne.",
    "La commission ordonne de défragmenter {subject} dans un aquarium à roulettes, puis de facturer le Wi-Fi à une girafe.",
    "Il faut faire pointer {subject} sur la Lune avant de remettre un diplôme de comptabilité à un canard sous Windows.",
    "Le jury demande de marier {subject} avec une imprimante à vapeur devant un maire en pâte feuilletée.",
    "On ne valide {subject} qu'après un concours de karaoké binaire arbitré par douze escargots en gilet fluorescent."
]
def counter_punchline(phrase,history):
    topics=list(dict.fromkeys(label for pattern,label in PRESENTER_TOPICS if re.search(pattern,phrase,re.I)))
    subjects=[COUNTER_SUBJECTS[t] for t in topics if t in COUNTER_SUBJECTS] or ["cette invention du joueur"]
    recent=[h['reply'] for h in history[-12:]]
    options=[template.format(subject=subject) for subject in subjects for template in COUNTER_ESCALATIONS]
    if len(subjects)>1:
        options.extend([
            f"Le jury ordonne de fusionner {subjects[0]} avec {subjects[1]} dans une centrifugeuse à raclette, pilotée par un pingouin diplômé.",
            f"Obligation de faire passer {subjects[0]} et {subjects[1]} devant un tribunal de licornes en télétravail depuis Saturne."
        ])
    fresh=[line for line in options if not any(line in old for old in recent)]
    return random.choice(fresh or options)

# Deliberately unrelated nonsense; keep the game verdict separate and authoritative.
NONSENSE_SUBJECTS=[
  "Le ministre des chaussettes",
  "Une huître en costume trois pièces",
  "Le syndicat des cornichons",
  "Un contrôleur SNCF en pâte à crêpes",
  "La duchesse des radiateurs",
  "Un dinosaure expert-comptable",
  "Le maire de la planète des poireaux",
  "Un escargot commissaire de course",
  "Le fantôme d'un accordéon",
  "Une girafe diplômée en plomberie",
  "Le tribunal des canards en plastique",
  "Le roi des sardines à roulettes",
  "Un kangourou notaire",
  "La brigade des parapluies",
  "Le champion du monde de sieste verticale",
  "Un volcan sous tutelle",
  "Le conseil municipal des raviolis",
  "Une mouette en période d'essai",
  "Le président des photocopieuses à pédales",
  "Un poulpe inspecteur des impôts",
  "La reine des baskets gauches",
  "Un mammouth chef d'orchestre",
  "Le comité des moustaches bénévoles",
  "Un cactus en congé parental"
]
NONSENSE_ACTIONS=[
  "a confisqué le jeudi pour le revendre au marché aux puces",
  "exige un permis de conduire pour les yaourts à réaction",
  "vient de faire breveter le silence en trois exemplaires",
  "a déclaré la guerre aux angles droits avec une cuillère en bois",
  "organise un championnat de saut en longueur pour les lasagnes",
  "a déposé une plainte contre la gravité auprès d'un pot de moutarde",
  "vient de nommer une serpillière ambassadrice de Neptune",
  "a remplacé le code de la route par une recette de flan",
  "refuse de payer la taxe sur les clignements d'yeux",
  "a interdit les escaliers qui montent le dimanche",
  "fait passer un entretien d'embauche à une tranche de jambon",
  "a vendu le dernier rayon de soleil contre un abonnement au tricot",
  "a perdu son procès contre un tabouret qui parlait latin",
  "vient de découvrir une frontière douanière au milieu d'une omelette",
  "réclame la nationalité suisse pour une brouette à voile",
  "a inscrit les nuages au concours de pétanque sous-marine",
  "a voté une loi obligeant les aubergines à porter un casque",
  "a fait construire un rond-point dans une boîte de camembert",
  "vient de divorcer de son calendrier pour incompatibilité de saisons",
  "a convoqué une commission d'enquête sur la disparition du mercredi",
  "a fait livrer un mètre cube de patience par pigeon recommandé",
  "a suspendu la rotation de la Terre pour finir sa soupe",
  "a licencié son ombre pour abandon de poste à midi",
  "vient d'ouvrir une auto-école pour les patins à roulettes invisibles"
]
NONSENSE_ENDINGS=[
  "",
  " Le tout sous contrôle d'un arbitre en pyjama.",
  " Et le règlement est écrit sur une crêpe.",
  " La caution doit être réglée en boutons de manchette.",
  " Le procès-verbal sera livré par une marmotte à pédales.",
  " Personne ne bouge, le jury est en train de cuire.",
  " C'est obligatoire depuis le 42 novembre.",
  " Le témoin principal est une passoire assermentée."
]
NONSENSE_FIXED=[
  "Silence ! On ne déclare pas une courgette majeure sans l'autorisation du tribunal des soupes.",
  "Objection ! Le poney du fisc a avalé le formulaire de déclaration des moustaches.",
  "Le règlement est formel : trois loutres en smoking valent un demi-rond-point de mayonnaise.",
  "Attention, le jury a remplacé le sens de la vie par un ticket de parking périmé.",
  "Erreur monumentale ! Tu as oublié de faire vacciner le bruit du grille-pain contre les chutes de neige.",
  "Le comité refuse de délibérer tant que la lune n'a pas rendu son tablier de cuisine.",
  "La commission a retrouvé le lundi matin coincé entre deux tranches de pastèque.",
  "Une chèvre vient de gagner les élections du canton des rideaux de douche.",
  "Incroyable ! Le championnat de France de camouflage des raviolis est reporté pour cause de visibilité.",
  "Le tribunal confirme : les spaghetti ne peuvent pas hériter d'un château sans permis de nage.",
  "Le jury vient de recevoir un télégramme de la part d'une chaussure qui n'existe pas.",
  "La règle numéro douze interdit de faire du ski nautique sur une table de multiplication.",
  "C'est la faute du homard qui a mis le soleil en location saisonnière.",
  "Le jury a perdu son diplôme de logique dans un concours de grimaces pour tables basses.",
  "La loi des bocaux stipule qu'un cornichon ne peut jamais présider un orchestre de carottes.",
  "Alerte générale : un bouchon de liège a déposé le bilan de la constellation du Grand Ours."
]
def unrelated_punchline(phrase,history):
    recent=[h['reply'] for h in history[-30:]]
    # Avoid recycling the player's salient words and recently used core jokes.
    words={w for w in re.findall(r'\w+',phrase.lower()) if len(w)>=5}
    options=[]
    for subject in NONSENSE_SUBJECTS:
        for action in NONSENSE_ACTIONS:
            core=subject+" "+action+"."
            if any(core in old for old in recent):continue
            if words.intersection(re.findall(r'\w+',core.lower())):continue
            options.append(core)
    fixed=[line for line in NONSENSE_FIXED if not any(line in old for old in recent) and not words.intersection(re.findall(r'\w+',line.lower()))]
    if fixed and random.random()<0.18:return random.choice(fixed)
    if options:return random.choice(options)+random.choice(NONSENSE_ENDINGS)
    return random.choice(fixed or NONSENSE_FIXED)

# Exact manifest keys: preserve the real recordings and the existing generated jokes.
EXPRESSIVE_REACTIONS=["Mais qu'est-ce que tu racontes ?! Le ministre des chaussettes vient de démissionner !","Silence ! Le règlement interdit formellement de faire du ski nautique sur une table de multiplication.","Ah ah ah ! Même le hamster de la comptabilité n'aurait pas osé celle-là !","Attends… Si je comprends bien, le jambon doit passer son permis de conduire sur Saturne ?","Extraordinaire ! Magnifique ! Le jury n'avait encore jamais entendu une absurdité pareille !","Évidemment… Tout le monde sait qu'un cornichon ne peut pas présider un conseil d'administration.","Contre accepté ! Objection magistrale ! Le tribunal des pingouins valide cette décision !","Ah non, non, non ! Contre refusé ! Ton avocat est une salade de pommes de terre !","Attention… Le jury délibère… La décision est irrévocable…","KAMOULOX ! Mesdames et messieurs, nous avons un grand champion du n'importe quoi !"]
def recorded_reaction(index,fallback):
    line=EXPRESSIVE_REACTIONS[index]
    return line if line in ORIGINAL_VOICE_KEYS else fallback

# Brief presenter punchlines; the previous voice bank and long reactions remain archived.
QUICK_SUBJECTS=["Le hamster","La raclette","Le cornichon","La girafe","Le ministre des chaussettes","Le poulpe","La marmotte","Le tribunal des canards","La brouette","Le dinosaure","La moutarde","Le ravioli","La licorne","Le cactus","La sardine","Le pingouin","Le grille-pain","Le fantôme","La passoire","Le maire des poireaux","Le kangourou","Le parapluie","Le mammouth","Le homard"]
QUICK_ACTIONS=["a vendu le jeudi","est interdit de pétanque","a épousé Saturne","a perdu son permis de sieste","réclame un divorce fiscal","a débranché la gravité","a mangé le règlement","est parti skier en chaussettes","a confisqué la Lune","a breveté le silence","a licencié son ombre","a raté son contrôle technique","est recherché pour excès de mayonnaise","a adopté un rond-point","a mis le soleil en RTT","a démissionné du calendrier","a fait faillite en claquettes","a triché au concours de flan","a gagné trois kilos de mercredi","a syndiqué les trombones","a privatisé les nuages","a voté contre la soupe","a repeint le temps","a été condamné à tricoter"]
def quick_punchline(phrase,history):
    recent=[h['reply'] for h in history[-30:]]
    words={w for w in re.findall(r'\w+',phrase.lower()) if len(w)>=5}
    options=[subject+" "+action+" !" for subject in QUICK_SUBJECTS for action in QUICK_ACTIONS]
    fresh=[line for line in options if not any(line in old for old in recent) and not words.intersection(re.findall(r'\w+',line.lower()))]
    return random.choice(fresh or options)

def reply(phrase,move,history):
    return quick_punchline(phrase,history),'voix synthétique personnalisée'
EXAMPLES.extend(["Je demande au support GLPI de remplacer le câble HDMI de mon sandwich.","Je configure le VLAN de la cantine pour isoler les desserts.","Je déploie un certificat SSL sur la porte des toilettes.","Je mets le chariot de production sous BitLocker pour protéger les roulettes.","Je demande aux RH de recruter une multiprise avec cinq ans d'expérience.","Je synchronise la badgeuse Kelio avec le réveil de la salle serveur.","Je crée une boîte mail pour le fantôme du bureau des méthodes.","Je facture une licence Sage X3 à chaque grain de café.","Je transforme la baie informatique en casier à baguettes de pain.","Je lance un inventaire GLPI des stylos qui ont disparu en réunion.","Je branche le vidéoprojecteur sur la machine à soupe du réfectoire.","Je crée un compte Active Directory pour le sapin de Noël.","Je demande au service achats un devis pour trois kilomètres de Wi-Fi.","Je mets les fichiers Excel de la comptabilité en quarantaine dans un aquarium.","Je programme la sauvegarde Veeam du bruit de la photocopieuse.","Je fais signer la charte informatique au distributeur de boissons.","Je demande au DPO d'anonymiser les frites de la cantine.","Je connecte le portail de l'usine au VPN avec une télécommande de télévision.","Je remplace le toner de l'imprimante par de la poudre de cacao numérique.","Je configure le serveur DHCP pour distribuer des adresses aux chaussures de sécurité.","Je déclare un incident réseau parce que le café ne passe plus dans le filtre.","Je restaure le budget informatique de 1998 sur une calculatrice solaire.","Je demande à la maintenance de graisser les paquets TCP.","Je migre les réunions du CSE vers un serveur en papier mâché.","Je mets le téléphone 3CX du standard en mode klaxon de camion.","Je demande à la logistique de livrer un nuage OVH sur une palette.","Je branche un lecteur de codes-barres sur la liste des menus de la cantine.","Je fais pointer le chariot élévateur sur Kelio avant sa pause déjeuner.","Je réserve une salle Teams pour les câbles qui refusent de communiquer.","Je chiffre les mots de passe avec la recette du gâteau de la comptabilité.","Je demande au responsable qualité de certifier la vitesse du curseur de la souris.","Je mets la photocopieuse en télétravail depuis la salle de pause.","Je transfère le ticket de l'imprimante au service des espaces verts.","Je configure un pare-feu Fortinet pour empêcher les courants d'air.","Je branche le réseau de production sur un moulin à poivre.","Je virtualise le bureau des achats dans un classeur à anneaux.","Je transforme un bon de commande en clé de récupération BitLocker.","Je fais une sauvegarde immuable du dernier croissant avant la réunion.","Je demande au service sécurité de délivrer un badge visiteur à un paquet DNS.","Je mets le scanner du magasin en mode lecture des pensées.","Je programme le redémarrage du serveur pendant la pause du grille-pain.","Je lance une réunion de crise pour retrouver le bouton Entrée du clavier.","Je demande à Sage X3 de gérer le stock des excuses du support.","Je déploie une politique de sécurité pour les chaussettes sans paire.","Je fais un test de restauration du planning des vacances sur une disquette.","Je branche un câble fibre optique sur la boule à facettes du service RH.","Je demande au chef de production de valider la recette du firmware.","Je mets le tableau de bord de la DSI en mode essuie-glace automatique.","Je crée un ticket GLPI pour un écran qui refuse de regarder le lundi.","Je configure le proxy pour filtrer les rumeurs de la machine à café.","Je fais passer le contrôle technique à un ordinateur en télétravail.","Je demande au prestataire de mesurer le débit de la soupe en mégabits.","Je connecte le système d'alarme GSM à un réveil de cuisine.","Je fais un audit des licences du distributeur de chewing-gums.","Je transforme la baie de brassage en orchestre de câbles RJ45.","Je synchronise les horloges de l'usine avec le micro-ondes du réfectoire.","Je mets la souris du directeur en mode inventaire automatique.","Je demande au service juridique de négocier le préavis du câble USB.","Je fais une mise à jour du logiciel de la porte du placard à balais.","Je configure le Wi-Fi invité pour les pigeons du parking."])
IDEA_KEYS={normalize(x) for x in EXAMPLES}
MIN_ROUNDS=20
MAX_ROUNDS=30
def finish_game(r):
    # La victoire reste en attente du mot magique, même à la limite des manches.
    if not r['started'] or r['busy'] or time.time()<r['counter_until'] or r['finished'] or r['claimant'] is not None:return
    if r['round']<=MAX_ROUNDS and r['winner'] is None:return
    candidate=r['winner']
    if candidate is None:
        best=max(r['positions'][:len(r['players'])])
        candidate=random.choice([i for i in range(len(r['players'])) if r['positions'][i]==best])
    r['winner']=None;r['claimant']=candidate;r['counter_until']=0
    r['seq']+=1
    pos=r['positions'][candidate]
    text=f"{r['players'][candidate]['name']}, le jury t'accorde la finale ! Écris KAMOULOX dans la case prévue pour valider ta victoire."
    r['history'].append({'id':r['seq'],'player':candidate,'phrase':'FINALE','reply':text,'from':pos,'to':pos,'mode':'local','event':'claim'})
    r['history']=r['history'][-60:]
def state(r):return {k:r[k] for k in ('code','players','positions','turn','round','winner','history','started','busy','seq','skips','counter_until','counter_used','finished','claimant','idea_counts','phrase_counts')}
DSI_PAWNS=["serveur","switch","telephone","ecran","clavier","souris","rj45","badge","cloud","usb"]
def validate_pawn(value,players):
    assert isinstance(value,str) and value in DSI_PAWNS,'Choisis un pion DSI valide.'
    assert not any(player.get('pawn')==value for player in players),'Ce pion est déjà réservé. Choisis-en un autre.'
    return value

def snapshot(r):
    finish_game(r);s=state(r);s['counter_until']=max(0,r['counter_until']-time.time());s['players']=[{'name':p['name'],'pawn':p.get('pawn')} for p in r['players']];return s
class Handler(BaseHTTPRequestHandler):
    def sendj(self,obj,status=200):
        b=json.dumps(obj,ensure_ascii=False).encode();self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(b)
    def do_GET(self):
        path=self.path.split('?')[0]
        if path=='/':
            b=(root/'index.html').read_bytes();self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(b);return
        if path=='/board.webp':
            b=(root/'board.webp').read_bytes();self.send_response(200);self.send_header('Content-Type','image/webp');self.send_header('Content-Length',str(len(b)));self.send_header('Cache-Control','public, max-age=3600');self.end_headers();self.wfile.write(b);return
        if re.fullmatch(r'/pawns/(?:orange|jaune|vert|turquoise|bleu|violet|rouge|dsi/(?:serveur|switch|telephone|ecran|clavier|souris|rj45|badge|cloud|usb))\.png',path):
            file=root/path.lstrip('/')
            if file.is_file():
                data=file.read_bytes()
                self.send_response(200);self.send_header('Content-Type','image/png');self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','public, max-age=3600');self.end_headers();self.wfile.write(data);return
        if re.fullmatch(r'/voice/[a-z0-9_-]+\.(mp3|wav|ogg|json)',path):
            file=root/path.lstrip('/')
            if file.is_file():
                data=file.read_bytes()
                mime={'.mp3':'audio/mpeg','.wav':'audio/wav','.ogg':'audio/ogg','.json':'application/json'}[file.suffix]
                self.send_response(200);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','no-cache');self.end_headers();self.wfile.write(data);return
        self.sendj({'error':'Introuvable'},404)
    def do_POST(self):
        try:
            n=int(self.headers.get('Content-Length','0')); assert 0<n<=10000
            d=json.loads(self.rfile.read(n)); action=self.path.split('/')[-1]
            with lock:
                if action=='create':
                    validate_pawn(d.get('pawn'),[])
                    assert str(d.get('name','')).strip(),'Prénom obligatoire.'
                    code=secrets.token_urlsafe(12);r={'code':code,'players':[],'positions':[0]*7,'turn':0,'round':1,'winner':None,'history':[],'started':False,'busy':False,'seq':0,'skips':[0]*7,'created':time.time(),'counter_until':0,'counter_used':[0]*7,'counter_before':None,'finished':False,'claimant':None,'idea_counts':{},'phrase_counts':{}};rooms[code]=r
                else:
                    r=rooms.get(d.get('code')); assert r is not None,'Salon introuvable ou serveur redémarré.'
                if action=='room_status':
                    self.sendj({'started':r['started'],'count':len(r['players']),'capacity':7,'taken':{p['pawn']:p['name'] for p in r['players'] if p.get('pawn')}});return
                if action in ('create','join'):
                    # A token issued to an existing player permits reconnection, never a new seat.
                    provided=d.get('token')
                    existing=next((i for i,p in enumerate(r['players']) if provided and p['token']==provided),-1)
                    if existing>=0:
                        self.sendj({'token':r['players'][existing]['token'],'me':existing,'state':snapshot(r)});return
                    assert not r['started'],'Partie déjà lancée : les inscriptions sont fermées.'
                    assert len(r['players'])<7,'Salon complet : 7 joueurs maximum.'
                    name=str(d.get('name','')).strip()[:30];assert name,'Prénom obligatoire.'
                    # Same request ID is safe to retry before the game starts.
                    request_id=str(d.get('join_id') or '')[:128]
                    if request_id:
                        existing=next((i for i,p in enumerate(r['players']) if p.get('join_id')==request_id),-1)
                        if existing>=0:
                            self.sendj({'token':r['players'][existing]['token'],'me':existing,'state':snapshot(r)});return
                    pawn=validate_pawn(d.get('pawn'),r['players'])
                    token=secrets.token_urlsafe(24);i=len(r['players'])
                    r['players'].append({'name':name,'token':token,'join_id':request_id,'pawn':pawn})
                    r['seq']+=1
                    self.sendj({'token':token,'me':i,'state':snapshot(r)});return
                i=next((i for i,p in enumerate(r['players']) if p['token']==d.get('token')),-1);assert i>=0,'Accès refusé.'
                if action=='state':self.sendj({'me':i,'state':snapshot(r)});return
                if action=='start':
                    assert i==0 and 1<=len(r['players'])<=7 and not r['started'],'Le créateur peut lancer la partie avec un à sept joueurs.';r['started']=True;r['seq']+=1
                elif action=='reset':
                    assert i==0 and not r['busy'],'Action réservée au créateur hors tour en cours.';r.update(positions=[0]*7,turn=0,round=1,winner=None,history=[],skips=[0]*7,counter_until=0,counter_used=[0]*7,counter_before=None,finished=False,claimant=None,idea_counts={},phrase_counts={});r['seq']+=1
                elif action=='idea':
                    assert r['started'] and not r['finished'] and r['claimant'] is None and r['winner'] is None and not r['busy'] and r['turn']==i and time.time()>=r['counter_until'],'Attends ton tour.'
                    options=[x for x in EXAMPLES if r['idea_counts'].get(normalize(x),0)<2 and r['phrase_counts'].get(normalize(x),0)<2 and x!=d.get('previous')]
                    assert options,'Toutes les idées ont été proposées deux fois. À toi d’inventer !'
                    idea=random.choice(options);key=normalize(idea);r['idea_counts'][key]=r['idea_counts'].get(key,0)+1;r['seq']+=1
                    self.sendj({'idea':idea,'state':snapshot(r)});return
                elif action=='claim':
                    finish_game(r)
                    assert not r['finished'] and r['claimant']==i,'Seul le finaliste peut valider sa victoire.'
                    assert str(d.get('phrase','')).strip().casefold()=='kamoulox','Écris exactement KAMOULOX pour terminer.'
                    r['winner']=i;r['claimant']=None;r['finished']=True;r['seq']+=1
                    pos=r['positions'][i]
                    r['history'].append({'id':r['seq'],'player':i,'phrase':'KAMOULOX','reply':f"Kamoulox ! {r['players'][i]['name']} a gagné !",'from':pos,'to':pos,'mode':'local','event':'final'})
                    r['history']=r['history'][-60:]
                elif action=='counter':
                    last=r['history'][-1] if r['history'] else None
                    assert r['started'] and len(r['players'])>1 and not r['busy'] and last and last['event']!='counter' and last['player']!=i and time.time()<r['counter_until'] and d.get('event_id')==last['id'],'Le contre est trop tardif ou indisponible.'
                    assert r['counter_used'][i]<3,'Tu as déjà utilisé tes trois contres.'
                    before=r['counter_before'];assert before is not None,'Aucune action à contrer.'
                    r['counter_used'][i]+=1;r['counter_until']=0
                    old=r['positions'][i];target=last['player']
                    if random.random()<0.55:
                        r['positions']=before['positions'][:];r['skips']=before['skips'][:]
                        r['turn']=before['next_turn'];r['round']=before['next_round']
                        r['positions'][i]=min(24 if r['round']>=MIN_ROUNDS else 23,r['positions'][i]+1)
                        text="Contre accepté ! "+quick_punchline(last['phrase'],r['history'])+(" Avance d'une case !" if r['positions'][i]>before['positions'][i] else " Reste sur place !")
                    else:
                        r['positions'][i]=max(0,old-1)
                        text="Contre refusé !"+(" Recule d'une case !" if old>0 else " Reste sur ta case !")
                    r['winner']=r['positions'].index(24) if 24 in r['positions'] else None
                    r['seq']+=1;r['history'].append({'id':r['seq'],'player':i,'phrase':'CONTRE !','reply':text,'from':old,'to':r['positions'][i],'mode':'local','event':'counter','counter_of':last['id']});r['history']=r['history'][-60:]
                    r['counter_before']=None
                elif action=='play':
                    finish_game(r)
                    assert r['started'] and not r['finished'] and r['claimant'] is None and r['winner'] is None and r['turn']==i and not r['busy'],'Ce n’est pas ton tour.'
                    assert time.time()>=r['counter_until'],'Le droit de contre est encore ouvert.'
                    phrase=str(d.get('phrase','')).strip()[:350];assert phrase,'Dis quelque chose !'
                    key=normalize(phrase)
                    if key in IDEA_KEYS:
                        assert r['phrase_counts'].get(key,0)<2,'Cette idée a déjà été jouée deux fois. Invente une nouvelle phrase !'
                        r['phrase_counts'][key]=r['phrase_counts'].get(key,0)+1
                    r['busy']=True;move,verdict=choose_move(phrase,r['history'])
                else:raise AssertionError('Action inconnue.')
                if action!='play':self.sendj({'state':snapshot(r)});return
            text,mode=reply(phrase,move,r['history'])
            with lock:
                old=r['positions'][i];p=r['positions'];j=(i+1)%len(r['players']);cap=24 if r['round']>=MIN_ROUNDS else 23
                before={'positions':p[:],'skips':r['skips'][:]}
                # Rotation normale si l'action est annulée, en respectant les sanctions antérieures.
                normal=j;normal_round=r['round']+(1 if normal==0 else 0);normal_skips=before['skips'][:]
                while normal_skips[normal]:
                    normal_skips[normal]-=1;normal=(normal+1)%len(r['players'])
                    if normal==0:normal_round+=1
                before.update(next_turn=normal,next_round=normal_round,skips=normal_skips)
                if r['round']>=25 and isinstance(move,int) and move<0 and random.random()<0.6:move=random.choice([1,2,3])
                if r['round']>=MAX_ROUNDS and move=='again':move=2
                event=move
                if move in ('swap','skip') and len(r['players'])==1:
                    move=random.choice(['zigzag',-2,3] if r['round']>=MAX_ROUNDS else ['again','zigzag',-2,3])
                    event=move
                if move=='swap':
                    candidates=[k for k in range(len(r['players'])) if k!=i and p[k]!=old]
                    if candidates:
                        target=random.choice(candidates);p[i],p[target]=p[target],p[i]
                        rule=f"Échange ta case avec {r['players'][target]['name']} !"
                    else:
                        p[i]=min(cap,old+2);rule=f"Avance de {p[i]-old} {'case' if p[i]-old==1 else 'cases'} !" if p[i]>old else "Reste sur ta case !"
                elif move=='skip':
                    r['skips'][i]+=1;rule="Passe ton prochain tour !"
                elif move=='absurd':
                    p[i]=min(24,old+random.choice([3,4,5]))
                    delta=p[i]-old
                    rule=f"Joker de l’absurde ! Avance de {delta} {'case' if delta==1 else 'cases'} !"
                    if p[i]==24 and cap==23:rule+=' Finale anticipée !'
                elif move=='again':
                    p[i]=min(cap,old+1);rule="Joker ! "+("Avance d'une case et rejoue !" if p[i]>old else "Rejoue !")
                elif move=='zigzag':
                    forward=random.randint(2,5);back=random.randint(1,3)
                    mid=min(23,old+forward) if old<23 else old
                    p[i]=max(0,mid-back)
                    rule=f"Case {mid}, puis recule de {mid-p[i]} {'case' if mid-p[i]==1 else 'cases'} !"
                elif move=='jump':
                    targets=[k for k in [2,6,9,13,16,19,22] if k!=old and (r['round']<20 or k>=old-4)]
                    target=random.choice(targets or [22])
                    p[i]=target
                    labels={2:'Café',6:'Imprimante',9:'Windows',13:'Budget',16:'TeamViewer',19:'Panne réseau',22:'Vendredi 17 heures'}
                    rule=f"Carte mystère ! Case {target} !"
                else:
                    p[i]=max(0,min(cap,old+move))
                    delta=p[i]-old
                    if delta>0:
                        transition=random.choice(['Le câble a obtenu son permis de conduire !','Le comité des périphériques applaudit !','Ton modem a remporté le concours de raclette !','Le règlement a été imprimé à l’envers !','La cafetière te délivre un laissez-passer !'])
                        rule=f"Avance de {delta} {'case' if delta==1 else 'cases'} !"
                    elif delta<0:
                        transition=random.choice(['Interdit de brancher un croissant en USB !','Le jury a détecté du fromage dans le pare-feu !','Ton dossier est signé par une imprimante absente !','Le serveur a perdu son permis de télétravailler !','Contravention pour excès de débit de café !'])
                        rule=f"Recule de {-delta} {'case' if delta==-1 else 'cases'} !"
                    elif move>0 and old==23 and cap==23:
                        rule="Attends la manche vingt !"
                    elif move<0:
                        rule="Reste sur place !"
                    else:
                        rule="Reste sur place !"
                r['seq']+=1;r['history'].append({'id':r['seq'],'player':i,'phrase':phrase,'reply':text+' '+rule,'from':old,'to':p[i],'mode':mode,'event':event});r['history']=r['history'][-60:]
                if 24 in p:r['winner']=p.index(24)
                nxt=i if move=='again' else j
                if nxt==0 and move!='again':r['round']+=1
                while r['skips'][nxt]:
                    r['skips'][nxt]-=1;nxt=(nxt+1)%len(r['players'])
                    if nxt==0:r['round']+=1
                r['turn']=nxt;r['busy']=False;r['counter_before']=before;r['counter_until']=time.time()+15 if any(k!=i and r['counter_used'][k]<3 for k in range(len(r['players']))) else 0;self.sendj({'state':snapshot(r)})
        except (AssertionError,ValueError,TypeError) as e:self.sendj({'error':str(e) or 'Requête invalide'},400)
        except Exception as e:self.sendj({'error':'Erreur serveur'},500)
if __name__=='__main__':ThreadingHTTPServer(('0.0.0.0',int(os.getenv('PORT','8080'))),Handler).serve_forever()
