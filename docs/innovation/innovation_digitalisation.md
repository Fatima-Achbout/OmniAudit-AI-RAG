# OmniAudit AI — Innovation & Digitalisation

## 1. Proposition de valeur

**Audit fournisseur souverain, explicable et vérifiable, à 0 € de licence.**

Le montant est **estimé** pour une offre sans redevance logicielle. C’est un choix de modèle économique proposé, sous réserve de vérifier les licences de distribution. Le matériel, l’installation et le support restent à financer. La [note sur les licences du moteur OCR](../../doc_service/docs/decisions/ocr_engine.md) documente une partie des composants. Le coût total reste **NON MESURÉ**.

## 2. Problème et utilisateurs

Une facture peut être arithmétiquement juste et porter sur des articles jamais reçus. Pour le savoir, le comptable doit relier chaque ligne à la commande et au bon de réception, puis retrouver les conditions du contrat. Une référence mal lue sur un scan ou une clause sortie de son contexte peut changer la conclusion. Quand le dossier revient en contrôle, il faut souvent refaire le raisonnement.

| Utilisateur | Travail à accomplir | Question à laquelle le dossier doit répondre |
|---|---|---|
| Comptable fournisseurs ou analyste fournisseurs | Rassembler les pièces, vérifier les champs, examiner les écarts, corriger et proposer une décision | Où lit-on la quantité reçue et quelle ligne de facture faut-il contester ? |
| Responsable finance | Fixer les tolérances, valider les règles et arbitrer les dossiers sensibles | Quelle règle a été appliquée, sur quelle preuve et qui a validé l’exception ? |

Source métier — [Cahier des charges](../../Cahier_des_charges_OmniAudit_AI.pdf), sections 1.1 à 1.4 et 2.1 à 2.4. Le paiement et le blocage autonome restent hors périmètre.

## 3. Ce qui est innovant

L’apport tient à la possibilité de refaire le contrôle à partir des pièces. Sur le [dossier de démonstration](../../doc_service/data/demo/scenario.json), l’analyste peut comparer la quantité facturée de joints à celle du bon de réception, puis se demander si la clause retrouvée couvre réellement cet écart. La détection et la justification sont deux vérifications distinctes.

| Principe | Mise en œuvre vérifiable | Limite à conserver dans la démonstration |
|---|---|---|
| IA hybride | [Calcul des écarts](../../reconciliation_service/app/reconciliation/price_qty.py) en `Decimal`, [statut métier](../../reconciliation_service/app/reconciliation/engine.py) déterminé par le code, [synthèse](../../reconciliation_service/app/agents/a4_synthesis.py) assistée par modèle de langage | Le modèle explique et prépare un brouillon. Seule une personne habilitée décide de la suite financière. |
| Souveraineté locale sur CPU | [RapidOCR embarqué](../../doc_service/app/extraction/engines.py), [modèles vectoriels en cache local](../../rag_service/app/embeddings/fastembed_adapter.py), [hôtes Ollama autorisés](../../rag_service/app/config.py). Le [banc d’essai OCR](../../doc_service/docs/ocr_benchmark_latest.md) documente le mode CPU. | Cible **estimée** à 100 % local selon le [cahier des charges](../../Cahier_des_charges_OmniAudit_AI.pdf), sections 6 et 8.2. Couverture hors ligne **NON MESURÉE** de bout en bout. [La page](../../frontend_html/index.html) et [son script](../../frontend_html/app.js) appellent encore des ressources externes. |
| Aucune alerte sans preuve | Le [collecteur de preuves](../../reconciliation_service/app/reporting/evidence.py) regroupe document, page, zone si disponible, numéro de clause et extrait. Le [contrôle des citations](../../rag_service/app/rag/citations.py) participe à la vérification. | Sans pièce probante, signaler « À vérifier ». Une citation pertinente peut contredire la facture. La couverture exhaustive reste à tester. |
| Masquage avant tout modèle destinataire du texte | Le [filtre de données personnelles](../../doc_service/app/privacy/masking.py) précède la construction de la requête au modèle d’[assistance documentaire](../../doc_service/app/assist/fallback.py). Si le masquage échoue, cette assistance s’interrompt. | La détection laisse passer certaines valeurs. Vérifier séparément les flux vers l’indexation des contrats, les modèles vectoriels et la synthèse avant tout usage réel. |
| Humain dans la boucle | Le [journal de revue](../../reconciliation_service/app/reporting/review_store.py) représente corrections et décisions humaines. | Il reste à relier la revue à une identité vérifiée et à un historique persistant. |
| Évaluation sur jeux gelés | [Évaluateur documentaire](../../doc_service/tools/evaluate_eval_set.py) et [contrôle du manifeste FATURA](../../doc_service/tools/evaluate_fatura.py). Les sorties brutes du tableau de bord ci-dessous conservent aussi les erreurs. | Le chevauchement signalé entre développement et test FATURA impose un nouvel échantillon indépendant pour évaluer les règles actuelles. |
| Sobriété numérique | L’[OCR sélectif](../../doc_service/app/extraction/ocr.py) évite de retraiter les pages déjà lisibles. Le [moteur](../../doc_service/app/extraction/engines.py) est réutilisé et l’[assistance](../../doc_service/app/pipeline.py) reste facultative. | Économie d’énergie **NON MESURÉE**. Comparer à qualité égale la consommation avec et sans assistance. |

## 4. Types d’innovation

| Type | Changement proposé | Comment en vérifier l’utilité |
|---|---|---|
| Produit | Un rapport rapproche l’écart, la règle et la clause. | Faire retrouver la source à un autre analyste. |
| Procédé | Le moteur recalcule les écarts avant la rédaction de l’explication. | Rejouer un cas synthétique avec le modèle désactivé et comparer les montants. |
| Usage | L’analyste examine les exceptions et peut contester le résultat. | Observer une correction de lecture suivie d’un nouveau contrôle. |
| Modèle économique | Proposer le logiciel sans redevance et facturer l’accompagnement local. | Faire chiffrer un pilote et vérifier l’intérêt des directions financières. |

## 5. Digitalisation du contrôle

### Avant — parcours manuel reconstitué

Modélisation issue du [cahier des charges](../../Cahier_des_charges_OmniAudit_AI.pdf), sections 1.1 et 2.3. Les délais réels restent **NON MESURÉS**.

```mermaid
flowchart TD
    A["Le comptable reçoit la facture"] --> B["Chercher commande, réception et contrat"]
    B --> C{"Pièces complètes et lisibles ?"}
    C -->|Non| D["Demander les justificatifs"]
    D --> B
    C -->|Oui| E["Ressaisir les lignes et recalculer les taxes"]
    E --> F["Comparer les prix et les quantités"]
    F --> G{"Écart constaté ?"}
    G -->|Oui| H["Lire le contrat et documenter la clause"]
    G -->|Non| I["Formuler un avis"]
    H --> I
    I --> J{"Dossier sensible ?"}
    J -->|Oui| K["Le responsable finance arbitre"]
    J -->|Non| L["Consigner la décision humaine"]
    K --> L
```

### Après — parcours OmniAudit

**VISION — non implémenté** pour le parcours intégré. Les moteurs existent séparément. L’enchaînement depuis l’interface, la connexion réelle et l’historique durable relèvent de la v1.

```mermaid
flowchart TD
    A["Analyste — ouvrir le dossier et joindre les pièces"] --> B["À traiter — extraction et OCR si nécessaire"]
    B --> C{"Traitement réussi ?"}
    C -->|Non| D["Erreur de traitement"]
    D --> E["Intervention technique et relance"]
    E --> B
    C -->|Oui| F{"Champs complets et comparables ?"}
    F -->|Non| G["À vérifier"]
    G --> H["Analyste — corriger ou compléter le dossier"]
    H --> F
    F -->|Oui| I["Moteur — recalculer et rapprocher les lignes"]
    I --> J{"Écart à expliquer ?"}
    J -->|Non| K["Conforme — à approuver"]
    J -->|Oui| L["Rechercher les clauses et présenter les preuves"]
    L --> M{"Conclusion documentée ?"}
    M -->|Incertaine| G
    M -->|Clause applicable| N["Écart contractuellement justifié"]
    M -->|Écart établi sans justification| O["Écart non justifié détecté"]
    K --> S["Générer la synthèse avec preuves et réserves"]
    N --> S
    O --> S
    S --> P["Analyste — relire les pièces et la synthèse"]
    P -->|Correction| H
    P -->|Dossier sensible| Q["Responsable finance — arbitrer"]
    P -->|Dossier courant| R["Consigner la décision humaine et son motif"]
    Q --> R
```

**Automatisation.** Le système lit les pièces, valide les champs, compare facture, commande et réception, récupère les extraits contractuels et propose une synthèse. Si la réception manque, la quantité admissible reste inconnue.

**Contrôle humain.** L’analyste vérifie la page et la zone, corrige une lecture ou demande un justificatif. La finance valide les tolérances et tranche les exceptions sensibles. Même le statut « Conforme — à approuver » exige une décision humaine. Les statuts et les conditions de recette suivent les sections 3.1 à 3.3, 04 et 8.2 du [cahier des charges](../../Cahier_des_charges_OmniAudit_AI.pdf).

**De la dématérialisation à la transformation digitale.** Numériser le bon de réception rend la pièce consultable. En extraire la quantité et la rapprocher de la facture digitalise le contrôle. Exploiter ensuite l’historique des corrections pour réviser les règles avec la finance transformerait l’organisation du travail. Cette dernière étape reste à expérimenter.

## 6. Indicateurs de performance (KPI)

**Mesuré** désigne un résultat accompagné de sa sortie brute. **Estimé** désigne une hypothèse, une cible ou un ordre de grandeur. **NON MESURÉ** indique une mesure à faire ou une preuve brute absente du dépôt. Aucun jeu gelé n’a été relancé pour ce dossier.

### Tests des services et démonstration locale

| Indicateur | Résultat | Source et portée |
|---|---|---|
| Tests documentaires | **Mesuré le 20/12/2026** — 2 194 exécutés, dont 2 193 réussis et 1 échoué. 14 désélectionnés, 1 avertissement. | [Sortie pytest de doc_service](preuves/doc_service_pytest_2026-12-20.txt). Le [test de synchronisation](../../doc_service/tests/test_schema_export.py) détecte une différence entre le schéma publié et le schéma généré. |
| Tests de rapprochement | **Mesuré le 20/12/2026** — 55 réussis, 1 avertissement. | [Sortie pytest de reconciliation_service](preuves/reconciliation_service_pytest_2026-12-20.txt). |
| Tests de recherche contractuelle | **Mesuré le 20/12/2026** — 509 réussis, 1 ignoré, 15 désélectionnés, 1 avertissement. | [Sortie pytest de rag_service](preuves/rag_service_pytest_2026-12-20.txt). Ces tests ne mesurent pas la pertinence des réponses du modèle. |
| Démonstration locale | **Mesuré le 20/12/2026** — 3 écarts sur 3 attendus retrouvés. Prix supérieur de 5,04 %, quantité supérieure de 10 % et retard de 5 jours. | [Rapport JSON brut](preuves/reconcile_local_2026-12-20.json) comparé au [scénario attendu](../../doc_service/data/demo/scenario.json). Le rapport exige une validation humaine. |

Le client de test FastAPI a reçu une réponse HTTP 200 au `POST /reconcile` en profil `local` pour la [commande](../../doc_service/data/demo/demo_purchase_order.result.json), la [réception](../../doc_service/data/demo/demo_goods_received_note.result.json) et la [facture](../../doc_service/data/demo/demo_invoice.result.json). Ce [profil de rapprochement](../../reconciliation_service/app/api/routes.py) simule la recherche contractuelle et le modèle de langage. Le résultat mesure la détection des écarts sur ces entrées JSON. Il ne valide ni l’extraction des PDF ni la recherche dans le contrat réel. Le rapport ne détaille pas de calcul de tolérance pour la quantité dans `contract_penalties`.

### Évaluations historiques sur jeux gelés

| Indicateur | Résultat | Source et portée |
|---|---|---|
| Extraction des champs obligatoires | **Mesuré** — 84,2 % sur le set 6 gelé avec règles modifiées, soit 1 201 sur 1 426. Objectif **estimé** de 95 % **non atteint**. | [Sortie des règles modifiées](../../doc_service/docs/evaluation_run_set6_changed.txt), [tableau comparatif](../../doc_service/docs/evaluation.md), [objectif §1.4](../../Cahier_des_charges_OmniAudit_AI.pdf). Les règles du gel avaient donné **70,9 % mesurés** dans la [sortie initiale](../../doc_service/docs/evaluation_run_set6_freeze.txt). |
| FATURA gelé | **Mesuré** — 77,0 % des valeurs d’en-tête évaluées, soit 449 sur 583 | [Sortie brute](../../doc_service/docs/fatura_run.txt) et [protocole](../../doc_service/docs/fatura.md). Des identifiants de factures figurent aussi dans le [journal de développement](../../doc_service/docs/fatura_dev_latest.md). Ce score historique ne démontre donc pas la généralisation des règles actuelles. |
| Masquage des données personnelles | **Mesuré** — rappel de 92,2 %, soit 402 valeurs masquées sur 436 | [Sortie de pii_test2](../../doc_service/docs/privacy_run_test2.txt). Le dénominateur inclut toutes les valeurs annotées. Des noms et coordonnées bancaires échappent encore au filtre. |

### Durée indicative de l’OCR

| Indicateur | Information disponible | Vérification nécessaire |
|---|---|---|
| OCR par page scannée | **Estimé** — 2 à 4 s par page d’après la [comparaison CPU](../../doc_service/docs/decisions/ocr_engine.md) et les [exemples d’extraction](../../doc_service/docs/extraction.md). | Durée par page **NON MESURÉE** avec trace brute publiée. Le [banc OCR](../../doc_service/docs/ocr_benchmark_latest.md) exprime les médianes par document. |

### Mesures à organiser

| Indicateur | Protocole proposé | Usage |
|---|---|---|
| Temps par dossier — **NON MESURÉ** | Sur des dossiers synthétiques comparables, chronométrer du premier accès à la décision motivée, avec et sans outil. Séparer travail humain, calcul et attente de pièces. Distinguer scans et PDF natifs. | Comparer les médianes et les corrections nécessaires avant de promettre un gain. |
| Latence du modèle de langage — **NON MESURÉE** | Horodater l’envoi de la requête, le premier fragment et la réponse complète. Distinguer démarrage à froid et modèle chargé. Consigner matériel, modèle, taille du contexte et échecs. | Déterminer si la synthèse peut rester interactive. Le [rapport RAG](../../rag_service/docs/evaluation_report.md) et les [benchmarks](../../rag_service/docs/06_evaluation_benchmarks.md) doivent être réconciliés avant publication. |

## 7. Business Model Canvas

Hypothèses commerciales à tester auprès d’une direction financière et de son équipe informatique.

| Bloc | Proposition |
|---|---|
| Segments de clientèle | Directions financières qui contrôlent les réceptions et les contrats et souhaitent héberger les pièces sur leur infrastructure. |
| Proposition de valeur | Retrouver la ligne, le calcul et la clause qui motivent une contestation, en conservant la décision en interne. |
| Canaux | Démonstration sur dossier synthétique, pilote sur site, intégrateurs de gestion comptable. |
| Relations clients | Définition commune des règles, formation des analystes et assistance lors des changements de formats. |
| Revenus | Prestations d’installation, intégration, formation et maintenance optionnelle. Consentement à payer **NON MESURÉ**. |
| Ressources clés | Moteurs locaux, jeux annotés, compétences comptables, environnement de test et documentation des règles. |
| Activités clés | Adapter les formats, tester les règles, contrôler les citations, maintenir les modèles et accompagner les utilisateurs. |
| Partenaires clés | Intégrateurs ERP, référents finance, spécialistes de la protection des données. Partenariats à établir. |
| Structure de coûts | Matériel, énergie, annotation, maintenance des dépendances, support et vérification des licences. Montants **NON MESURÉS**. |

## 8. Value Proposition Canvas — analyste fournisseurs

| Profil de l’analyste | Réponse proposée | Vérification en entretien ou en pilote |
|---|---|---|
| **Tâche** — rapprocher une ligne facturée de la livraison | **Produit** — vue des valeurs extraites et des pièces associées | Demander à l’analyste de retrouver la quantité reçue sans lui indiquer la page. |
| **Difficulté** — un scan ambigu entraîne une ressaisie | **Réduction de la difficulté** — montrer la zone source, permettre une correction puis recalculer | Observer si l’analyste repère et corrige une lecture erronée avant approbation. |
| **Difficulté** — une clause de prix semble justifier tout dépassement | **Réduction du risque** — rapprocher le plafond, le calcul et l’extrait exact | Faire expliquer pourquoi la clause autorise ou exclut la hausse. |
| **Gain attendu** — défendre l’avis devant la finance | **Création de valeur** — transmettre un rapport motivé et l’historique des corrections | Faire reprendre le dossier par un collègue sans explication orale. |

Ces bénéfices sont des hypothèses d’usage. La revue intégrée et l’historique durable restent à livrer.

## 9. SWOT

| | Favorable | Défavorable |
|---|---|---|
| **Interne** | **Forces** — calculs décimaux inspectables, sources localisables, publication des erreurs et moteurs exécutables localement. | **Faiblesses** — extraction sous la cible, masquage incomplet, revue et persistance encore séparées du parcours utilisateur. |
| **Externe** | **Opportunités** — tester la demande d’hébergement interne et exploiter les factures structurées pour limiter la ressaisie. | **Menaces** — diversité des contrats, coût de maintenance sur site et exigences d’intégration propres à chaque ERP. |

Les constats internes sont étayés aux sections 3 et 6. Les facteurs externes sont des hypothèses à confronter au terrain.

## 10. Positionnement face aux offres SaaS cloud

Le positionnement proposé privilégie le contrôle local et la justification contractuelle. La grille suivante sert à comparer des offres sur un dossier identique. Elle ne présume ni les fonctions ni les tarifs d’un éditeur.

| Catégorie à examiner | Question à poser au fournisseur SaaS | Démonstration ou limite d’OmniAudit |
|---|---|---|
| Capture et extraction de factures | Peut-on retrouver la zone exacte d’un montant et corriger sa lecture ? | Montrer la référence de page et de zone dans les données extraites. La revue graphique reste à intégrer. |
| Automatisation des comptes fournisseurs | Comment sont traitées une livraison partielle et une réception absente ? | Montrer le rapprochement déterministe et tester la mise en attente des entrées incomplètes. |
| Analyse contractuelle | Une clause retrouvée est-elle confrontée à la valeur calculée ? | Présenter la clause et le calcul, puis faire vérifier la tolérance de quantité. |
| Plateforme financière intégrée | Où transitent les pièces, qui peut approuver et comment exporter la trace ? | Démontrer les moteurs locaux. Vérifier ensuite les flux réseau, l’identité et la persistance sur la plateforme intégrée. |

Pour comparer les coûts, demander un devis sur le même périmètre d’exploitation, de maintenance et d’assistance. Avantage économique comparatif **NON MESURÉ**.

## 11. Maturité technologique

**TRL estimé à 4–5, avec le niveau 4 comme position défendable.** Les composants ont été validés en laboratoire sur données synthétiques. Les [sorties documentaires de démonstration](../../doc_service/data/demo/), le [scénario attendu](../../doc_service/data/demo/scenario.json) et les [évaluations](../../doc_service/docs/evaluation.md) étayent cette appréciation. Le niveau supérieur reste à confirmer dans un environnement représentatif avec des utilisateurs métier.

Pour franchir ce seuil, faire traiter un dossier complet par un analyste habilité, vérifier les citations sur les originaux, corriger un champ puis retrouver la décision après redémarrage. Contrôler également le fonctionnement hors ligne et la mémoire sur la machine cible selon la [recette du cahier des charges](../../Cahier_des_charges_OmniAudit_AI.pdf), sections 8.2 et 8.3.

## 12. Feuille de route

| Étape | Périmètre | Critère de passage proposé |
|---|---|---|
| MVP actuel | Extraction, rapprochement et recherche contractuelle en services séparés. Démonstration sur sorties JSON et interface statique. | Conserver les preuves et vérifier les cas de document inconnu, d’anomalies structurées et de quantité hors tolérance. |
| v1 | Backend d’orchestration, PostgreSQL, connexion réelle, rôles, revue PDF et ressources web locales. | Du dépôt des pièces à l’historique, un utilisateur autorisé peut corriger et justifier une décision qui survit au redémarrage. |
| v2 | Boucle d’apprentissage à partir de corrections validées, Factur-X/UBL et capture mobile. | Tester chaque évolution sur des données indépendantes, sans réutiliser les jeux gelés pour ajuster les règles. Contrôler les divergences entre PDF et données structurées. |
| v3 | Connecteurs ERP, portail fournisseur et prise en charge de l’arabe. | Vérifier les droits entre fournisseurs, le sens de lecture et la concordance des montants après échange avec l’ERP. |

**VISION — non implémenté** pour les versions futures. Les corrections proposées par le système devront être relues avant toute modification des règles métier.

## 13. Risques et éthique

| Risque | Réponse et contrôle à prévoir |
|---|---|
| Hallucination ou clause mal comprise | Comparer la citation au passage d’origine. Si la clause est absente ou ambiguë, exposer l’incertitude. Tester une clause pertinente dont le plafond est dépassé. |
| Injection d’instructions dans un PDF | Traiter le texte comme une donnée non fiable. Isoler les extraits des consignes, valider la sortie et interdire toute action déclenchée par le texte. Tester un PDF synthétique demandant d’ignorer les contrôles. |
| Divulgation de données personnelles | Limiter les champs transmis, contrôler les accès, expurger les journaux et définir des durées de conservation. Tester les résidus de masquage dans chaque flux. Suspendre le passage aux pièces réelles tant que les risques ne sont pas examinés. |
| RGPD et loi marocaine 09-08 | Déterminer les textes applicables, la finalité, la base du traitement et les modalités d’exercice des droits. Vérifier avec le responsable du traitement les formalités CNDP, notamment déclaration ou autorisation selon le cas. Aucune conformité acquise n’est revendiquée. Voir les [principes du RGPD publiés par la CNIL](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2) et les [formalités de la CNDP](https://www.cndp.ma/notifier-un-traitement/). |
| Saturation mémoire | Budget matériel **estimé** de 4 Go de VRAM selon le [cahier des charges, §6.1](../../Cahier_des_charges_OmniAudit_AI.pdf). Limiter le contexte, utiliser un modèle quantifié, sérialiser les générations et prévoir le repli CPU. Pic réel **NON MESURÉ**. |
| Confiance excessive dans un statut | Exiger un motif humain pour chaque décision sensible. Vérifier en particulier le cas où une clause est citée à l’appui d’une quantité excessive. Conserver la possibilité de contester et de corriger. |

## 14. Pitch oral

*Durée estimée à 60 secondes, à chronométrer en répétition.*

« Vous recevez une facture pour des joints. Le prix paraît correct, mais le fournisseur facture davantage de pièces que votre magasin n’en a reçues. Pour le prouver, il faut retrouver la commande, le bon de réception et la clause de tolérance.

Avec OmniAudit AI, le moteur compare les lignes et calcule l’écart. L’intelligence artificielle aide à retrouver la clause et à expliquer le résultat. Le comptable peut alors revenir à la pièce d’origine et décider s’il faut demander une correction.

Notre prototype fonctionne en laboratoire sur des dossiers synthétiques. Nous publions aussi ses erreurs. L’extraction reste sous notre objectif et le masquage doit progresser.

La prochaine étape est de réunir ces contrôles dans une plateforme locale où chaque décision sera attribuée à son auteur et pourra être vérifiée par la finance. »
