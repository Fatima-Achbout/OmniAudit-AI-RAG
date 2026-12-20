# Interface attendue de platform_api

Proposition pour l’intégration future. Aucune de ces routes n’est appelée en phase 1.
La racine proposée est `/api/v1`, servie sur la même origine locale. Le serveur détermine les droits pour chaque requête. Le sélecteur de démonstration ne donne aucun droit.

| Méthode et chemin | Usage et résultat attendu |
| --- | --- |
| GET /dossiers | Liste paginée avec filtres de dates, statut, fournisseur, risque et origine. Champs de synthèse de `Row`, devise et affectation. |
| POST /dossiers | Création d’un dossier et retour de son identifiant. |
| GET /dossiers/{id} | Références des pièces, fournisseur, contrat, affectation, état et version. |
| POST /dossiers/{id}/documents | Import multipart des PDF de facture, commande, réception et contrat avec type déclaré. Retour de l’identifiant de traitement. |
| GET /dossiers/{id}/statut | Avancement, statut fonctionnel, avertissements et erreurs de traitement. |
| GET /documents/{id}/extraction | Objet `ExtractionResult`, y compris les problèmes structurés et les documents inconnus. |
| GET /documents/{id}/pages/{numero} | Image locale de la page, orientée comme la page extraite. Numérotation à partir de 1. |
| POST /dossiers/{id}/rapprochements | Lance le contrôle et retourne son identifiant. |
| GET /dossiers/{id}/rapport | `AuditReport` complet, citations, limites, calculs, preuves et projet de courrier. |
| POST /dossiers/{id}/decisions | Choix, motif obligatoire, version du rapport et clé d’idempotence. Le serveur contrôle le rôle, horodate et journalise la décision. |
| GET /journal | Événements paginés filtrables par dossier, catégorie, période et acteur selon les droits. |
| GET /utilisateurs/me | Identité et permissions courantes. |
| GET /utilisateurs | Liste paginée des utilisateurs et de leurs rôles, réservée à l’administration. |
| PATCH /utilisateurs/{id}/roles | Modification contrôlée et journalisée des rôles. |
| GET /fournisseurs | Référentiel des fournisseurs et références contractuelles. |
| GET /contrats/{id} | Version, clauses avec citation et page, règles et tolérances applicables. |

Les montants métier transitent en chaînes décimales exactes avec leur devise. L’adaptateur convertit les synthèses en centimes entiers et les taux en points de base. Les coordonnées des preuves sont exprimées en points depuis le coin supérieur gauche. Les dates civiles restent au format AAAA-MM-JJ et les événements sont horodatés en UTC.

Conserver séparément le constat métier et la décision humaine. Une décision ne déclenche ni paiement ni envoi de courrier. Rejeter une décision sans motif, une version obsolète ou un rôle insuffisant. Renvoyer une erreur avec `code`, `message` et, si pertinent, `field_path`, sans contenu documentaire sensible.
