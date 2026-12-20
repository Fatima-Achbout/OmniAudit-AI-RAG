# Revue de l’interface · phase 3

## Critique du parcours

L’entrée « Vision » est accessible depuis l’accueil et la barre latérale. Le bandeau orange et les onglets restent identiques sur les huit pages. L’atelier de démo conserve ses preuves et son rapport. La revue Vision présente une copie éditable des valeurs. La validation prépare des suggestions et laisse le rapport intact.

La densité de la revue rendait difficile le repérage du champ sélectionné dans la colonne défilante. Le libellé actif prend maintenant la couleur du focus. Sur écran étroit, la page du PDF occupe moins de hauteur et les champs défilent avec la page. Voir les captures [ordinateur](captures/p3-revue.png) et [mobile](captures/p3-revue-mobile.png).

## Audit et corrections

| Observation | Correction et contrôle |
| --- | --- |
| Le lien « Aller au contenu » associait le bleu clair du thème sombre à un fond blanc. | Le fond suit désormais le thème. Chrome vérifie le focus et le contraste sur les fonds unis pris en charge. |
| La fermeture native du dialogue par Échap ne se déclenchait pas systématiquement dans le test clavier. | La palette traite explicitement Échap. Le parcours teste également Ctrl+K, la recherche, la sélection par flèche et l’ouverture avec Entrée. |
| Les bordures des filtres de statut et de période surchargeaient le tableau de bord sombre. | Les filtres conservent leurs états de sélection et de focus sans les bordures ajoutées aux autres contrôles. Voir la [vue sombre](captures/p3-sombre.png). |
| Les titres de page Vision étaient identiques dans les onglets du navigateur. | Le titre inclut le nom de la maquette active. |
| Le passage au rôle Admin risquait d’interrompre la revue. | Changer de rôle conserve la route Vision et les propositions en mémoire. Le test crée une correction et un libellé, puis vérifie leur traitement dans la même session. |

## Portée du contrôle

Le [relevé Chrome](verification.json) contient les routes visitées, les interactions contrôlées, les ressources du tableau de bord, le nombre de requêtes observées, les erreurs et les origines externes détectées. Le relevé de contraste décrit uniquement les textes examinés sur fonds opaques unis. Les captures du [simulateur](captures/p3-roi.png) illustrent des hypothèses de test.

Les simulations ne valident ni le traitement de PDF importés, ni l’entraînement d’un modèle, ni la conformité réglementaire, ni les échanges avec un ERP. Le contrôle ne couvre pas un lecteur d’écran réel, les autres moteurs de navigateur, toutes les situations de zoom ou les performances sur ordinateur sans carte graphique dédiée. Le module 3D reste volumineux et chargé à la demande.
