# OmniAudit · API locale, point 1

Cette première étape fournit la base, les comptes et les contrôles d’accès.
Toutes les commandes PowerShell se lancent depuis la racine du dépôt.

## Installation

```powershell
$env:PYTHONIOENCODING = "utf-8"
py -3.11 -m venv platform_api\.venv
$python = "platform_api\.venv\Scripts\python.exe"
& $python -m pip install -r platform_api\requirements.txt
```

Les versions sont figées pour Python 3.11 sous Windows. Le téléchargement est limité à la préparation de l’environnement.

## Configuration et lancement

Injecter les valeurs dans l’environnement du processus sans les inscrire dans le dépôt ni les afficher.

| Variable | Usage |
| --- | --- |
| `PLATFORM_DATABASE_URL` | URL PostgreSQL au format `postgresql` ou `postgresql+psycopg`, base `omniaudit` sur `127.0.0.1:5433`. Le pilote est psycopg 3. |
| `PLATFORM_JWT_SECRET` | Secret aléatoire indépendant de 32 octets au minimum. L’API refuse de démarrer sans ce secret. |
| `PLATFORM_SEED_PASSWORD` | Mot de passe des comptes de démonstration, requis uniquement par le seed. Maximum de 1 024 caractères. |

Une fois PostgreSQL démarré et les variables fournies, exécuter chaque commande après réussite de la précédente.

```powershell
& $python -m alembic -c platform_api\alembic.ini upgrade head
& $python -m platform_api.seed
& $python -m uvicorn platform_api.main:create_app --factory --host 127.0.0.1 --port 8003 --no-access-log
```

Le seed crée uniquement les comptes absents. Les adresses sont
`analyste@omniaudit.local`, `approbateur@omniaudit.local` et `admin@omniaudit.local`.
Chaque compte reçoit un hachage Argon2id avec son propre sel. Relancer le seed ne réinitialise aucun compte.
Réserver ces identifiants partagés à la démonstration et retirer la variable de seed avant le lancement de l’API.

## Authentification et droits

| Route | Accès |
| --- | --- |
| `POST /auth/login` ou `POST /api/v1/auth/login` | Corps JSON avec `email` et `password`. Retour de `access_token`, `token_type` et `expires_in` en secondes. |
| `GET /api/v1/utilisateurs/me` | Compte actif, identité et permissions. |
| `GET /api/v1/utilisateurs?page=1&page_size=20` | Administration, maximum 100 comptes par page. |
| `PATCH /api/v1/utilisateurs/{id}/roles` | Administration, corps JSON avec un champ `role`. Changement de son propre rôle interdit. |

Transmettre le JWT HS256 dans l’en-tête `Authorization` avec le préfixe `Bearer`. Il expire après 15 minutes.
L’API relit le compte à chaque requête. Le jeton contient uniquement l’identifiant et les dates d’émission et d’expiration.
Les erreurs renvoient `code` et `message`.

La politique retenue pour les futures routes métier donne accès aux dossiers créés ou affectés à l’utilisateur.
L’analyste crée et traite les dossiers, l’approbateur prend les décisions. L’admin voit tous les dossiers,
peut les traiter et gère les utilisateurs. Seul le rôle approbateur dispose de la permission de décision.

## Données et limites

SQLAlchemy et Alembic utilisent le schéma PostgreSQL `platform`, y compris pour `alembic_version`.
La migration requiert le droit de créer ce schéma ou un schéma préalablement créé avec les droits nécessaires.
Les tables `users` et `dossiers` portent les comptes, auteurs, affectations et six statuts du cahier.
Les tables `documents`, `reports` et `decisions` référencent le dossier. Une décision référence aussi une version
de rapport du même dossier et impose un motif et une clé d’idempotence unique par dossier.
Les changements de rôle et leur trace dans `audit_log` partagent une transaction.
Un déclencheur PostgreSQL interdit UPDATE, DELETE et TRUNCATE sur le journal.
Séparer les droits de migration et d’exécution en déploiement pour empêcher le compte applicatif de retirer le déclencheur.

L’écoute HTTP est limitée à la boucle locale. TLS, chiffrement disque, sauvegardes et conservation relèvent du déploiement.
Le point 2 couvrira les routes métier, l’accès protégé au PDF original, la consultation du journal, les exports et le scénario complet.

## Vérification

```powershell
& $python -m pytest platform_api -q -p no:cacheprovider -rs
& $python -m ruff check --no-cache platform_api
```

Les tests locaux appliquent la migration sur SQLite en mémoire et compilent séparément le SQL PostgreSQL.
Le test marqué `integration` est ignoré si `PLATFORM_DATABASE_URL` est absente. Si elle est définie,
il exécute la migration et les écritures de test dans une transaction PostgreSQL annulée à la sortie.
Utiliser une base de développement disponible pour éviter les conflits de verrouillage.
