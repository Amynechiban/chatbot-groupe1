# <Nom de la squad> : Chatbot de support client (A2S Projects, Projet 01)

Chatbot de support client propulsé par l'IA : il répond aux questions des utilisateurs
en s'appuyant uniquement sur des documents PDF (approche RAG), et cite ses sources
(nom du document et page).

## Membres

| Prénom Nom | Rôle |
|------------|------|
| Ahmed Amine Chiban | Chef d'équipe |
| Reda Sahabi | Ingestion PDF |
| Wiam Khalfi | Moteur RAG |
| Imrane Salfi | Backend et données |
| Doha Ait Tillase | Frontend et déploiement |

Détails et pseudos GitHub : voir [TEAM.md](TEAM.md).

## Organisation du dépôt

```
.
├── docs/
│   ├── stack.md            # Choix techniques (Sprint 0, étape 3)
│   └── specification.md    # Cahier des charges (Sprint 0, étape 5)
├── TEAM.md
├── README.md
└── .gitignore
```

## Règles de l'équipe

- Une branche par tâche, nommée clairement (ex. `ajout-upload-pdf`).
- **Aucun push direct sur `main`** : tout passe par une Pull Request relue et approuvée.
- Des messages de commit clairs (ex. `Ajout de l'extraction du texte des PDF`).
- **Jamais de clé d'API ni de mot de passe dans le dépôt** : ils vont dans un fichier `.env`, déjà ignoré par Git.
- Bloqué depuis plus d'une journée ? Prévenez le chef d'équipe.

## Installation

> Section à compléter après le choix du stack (étape 4). Si une étape vous bloque,
> ajoutez la solution ici pour le suivant.

1. Installer Git et configurer son identité :
   ```bash
   git config --global user.name "Prénom Nom"
   git config --global user.email "email@exemple.com"
   ```
2. Cloner le dépôt :
   ```bash
   git clone https://github.com/Amynechiban/chatbot-groupe1.git
   cd chatbot-groupe1
   ```
3. Installer l'environnement du langage : *à compléter*
4. Créer le fichier `.env` (clé d'API du LLM) : *à compléter*
5. Lancer le « hello world » : *à compléter*
