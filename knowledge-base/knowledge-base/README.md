# 🛡️ CyberKnowledge — Base de Connaissances

Base de connaissances personnelle en **Cybersécurité** et **Langues**, construite avec Astro.

---

## 🚀 Démarrage rapide (3 étapes)

### Étape 1 — Installer Node.js
Télécharger et installer Node.js (version 18 ou supérieure) :
👉 https://nodejs.org/fr/download

Vérifier l'installation :
```bash
node --version   # doit afficher v18.x.x ou supérieur
npm --version    # doit afficher 9.x.x ou supérieur
```

### Étape 2 — Installer les dépendances
Dans le dossier du projet, ouvrir un terminal et exécuter :
```bash
npm install
```
Cette commande télécharge Astro et toutes les dépendances dans le dossier `node_modules/`.

### Étape 3 — Lancer le serveur de développement
```bash
npm run dev
```
Puis ouvrir le navigateur sur : **http://localhost:4321**

---

## 📁 Structure du projet

```
knowledge-base/
│
├── 📄 astro.config.mjs     ← Configuration Astro
├── 📄 package.json          ← Dépendances Node.js
├── 📄 tsconfig.json         ← Configuration TypeScript
├── 📄 .gitignore            ← Fichiers ignorés par Git
│
├── 📂 public/               ← Fichiers statiques (favicon, images globales)
│   └── favicon.svg
│
└── 📂 src/                  ← TOUT LE CODE SOURCE EST ICI
    │
    ├── 📂 styles/
    │   └── global.css       ← Charte graphique complète (couleurs, typo, composants)
    │
    ├── 📂 layouts/          ← Templates de page réutilisables
    │   ├── BaseLayout.astro ← Structure HTML de base (head, meta, body)
    │   └── PageLayout.astro ← Layout avec header + sidebar + footer
    │
    ├── 📂 components/       ← Composants réutilisables
    │   ├── Header.astro     ← Barre de navigation principale
    │   ├── Footer.astro     ← Pied de page
    │   ├── Sidebar.astro    ← Navigation latérale
    │   └── ui/
    │       └── ComponentShowcase.astro  ← Boîte à outils (exemples de code)
    │
    └── 📂 pages/            ← ROUTAGE AUTOMATIQUE (1 fichier = 1 URL)
        │
        ├── index.astro                 → http://localhost:4321/
        │
        ├── 📂 Digital_Operational_Resilience/
        │   ├── index.astro             → /Digital_Operational_Resilience/
        │   ├── vulnerabilites.astro    → /Digital_Operational_Resilience/vulnerabilites/
        │   ├── reseaux.astro           → /Digital_Operational_Resilience/reseaux/
        │   ├── incidents.astro         → /Digital_Operational_Resilience/incidents/
        │   ├── tests.astro             → /Digital_Operational_Resilience/tests/
        │   ├── continuite.astro        → /Digital_Operational_Resilience/continuite/
        │   ├── gestion-risques.astro   → /Digital_Operational_Resilience/gestion-risques/
        │   └── 📂 gouvernance/
        │       ├── index.astro         → /Digital_Operational_Resilience/gouvernance/
        │       ├── iso27001.astro      → /Digital_Operational_Resilience/gouvernance/iso27001/
        │       ├── nist.astro          → /Digital_Operational_Resilience/gouvernance/nist/
        │       ├── cissp.astro         → /Digital_Operational_Resilience/gouvernance/cissp/
        │       ├── dora.astro          → /Digital_Operational_Resilience/gouvernance/dora/
        │       └── ebios.astro         → /Digital_Operational_Resilience/gouvernance/ebios/
        │
        └── 📂 langues/
            ├── index.astro             → /langues/
            ├── francais.astro          → /langues/francais/
            ├── anglais.astro           → /langues/anglais/
            ├── chinois.astro           → /langues/chinois/
            ├── japonais.astro          → /langues/japonais/
            ├── allemand.astro          → /langues/allemand/
            ├── espagnol.astro          → /langues/espagnol/
            └── arabe.astro             → /langues/arabe/
```

---

## ✏️ Comment ajouter du contenu

### Ajouter du texte dans une page existante
Ouvrir le fichier `.astro` correspondant à la page.
Le contenu à rédiger se trouve **entre les balises du layout** :
```astro
<PageLayout title="Ma Page" section="cyber">
  <!-- ✏️ Votre contenu ici -->
  <h2>// Mon titre</h2>
  <p>Mon texte...</p>
</PageLayout>
```

### Utiliser les composants UI (boîte à outils)
Chaque page affiche en haut une **Boîte à Outils** avec des exemples prêts à copier :
- Tableaux, accordéons, grilles de cartes, flip cards, images, encadrés sectoriels

### Ajouter une nouvelle page
Créer un fichier `.astro` dans `src/pages/` :
```astro
---
import PageLayout from '../../layouts/PageLayout.astro';
---
<PageLayout title="Nouveau Sujet" section="cyber" icon="🔐">
  <p>Mon contenu...</p>
</PageLayout>
```
L'URL sera automatiquement créée par Astro.

---

## 🔧 Commandes utiles

| Commande         | Description                              |
|------------------|------------------------------------------|
| `npm install`    | Installer les dépendances                |
| `npm run dev`    | Serveur de développement (localhost:4321)|
| `npm run build`  | Générer le site statique dans `dist/`    |
| `npm run preview`| Prévisualiser le build final             |

---

## 🌐 Déploiement

Le build génère un site statique dans `dist/` déployable sur :
- **Netlify** : glisser-déposer le dossier `dist/` ou connecter le dépôt Git
- **Vercel** : `vercel deploy`
- **GitHub Pages** : via GitHub Actions
- **Tout hébergeur HTTP** : copier `dist/` sur le serveur

