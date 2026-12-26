# Comparer les fins accessibles de l’aventure Python

Base de comparaison sur `main` au commit `bf66e7b821819f811f9b7b6dbbfb56ab273f8415`. Le 26 décembre 2026, capacité `branching-story-audit` vérifiée sur Agent Toolkit 0.11.1 au commit `523e0e49f1f8b31658f267d4bbf9733318e4a02c`. Contrôle local facultatif avec Git et un clone privé autorisé. Aucun accès privé requis dans la CI publique.

## Reproduire depuis la racine

```powershell
$env:AGENT_TOOLKIT_DIR = 'D:\chemin\agent-toolkit'
python -B python/branching-adventure-qt/play_cli.py --audit
python -B -m unittest discover -s tests -q
python -B tools/check_toolkit.py
```

Le contrôle extrait uniquement le moteur et l’audit du commit vérifié dans un répertoire temporaire supprimé à la fin. L’histoire d’origine reste dans son dossier. Les sorties standard sont comparées octet par octet et les codes 0, 1 et 2 vérifiés sur le récit, une fin inaccessible ajoutée à une copie temporaire et un JSON invalide. Les libellés d’erreur sur stderr ne font pas partie du contrat.

Windows, Python 3.11.1. Sept tests historiques réussis avant et après. Les sept fins sont accessibles. Vérification complémentaire sur la fenêtre PyQt5 5.15.13 rendue hors écran avec une sauvegarde temporaire, sélection de la première option, sauvegarde, reprise et redémarrage. Pas de validation visuelle humaine. Aucun changement de récit, moteur ou GUI. Pour le retour immédiat, lancer seulement la première commande.

## Maintenance

Le profil reste dans ce dépôt. Aucun changement de l’outil générique. Conserver les deux commandes, vérifier le catalogue, les tests et les écarts avant un changement de SHA. Aucune synchronisation automatique. La réversion de la PR retire uniquement le contrôle optionnel et sa documentation.
