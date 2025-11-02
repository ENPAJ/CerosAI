# 🌐 Ceros AI — Cahier des Charges Technique (MVP)

## 1. 🎯 Présentation du projet
**Ceros AI** est une plateforme SaaS d’intelligence artificielle conçue pour les **professionnels de la restauration** (restaurants, boulangeries, hôtels, bistrots, kebabs).  
Elle permet d’**anticiper les ventes, optimiser les stocks et comprendre les clients** grâce à des algorithmes de Machine Learning.

### Objectif global
> Aider les professionnels à prendre de meilleures décisions opérationnelles et écologiques grâce à la donnée et à l’IA.

### Contexte
- 1 restaurant sur 3 jette encore **plus de 15 %** de sa production quotidienne.  
- Le gaspillage alimentaire représente **10 millions de tonnes par an en France**, soit un **coût de 16 milliards d’euros**.  
- En parallèle, les marges des restaurateurs se réduisent à cause de l’inflation et du coût de l’énergie.  

**Ceros AI** répond à ce double défi : rentabilité & durabilité.  

---

## 2. 👥 Public cible
| Segment | Besoin principal | Solution apportée |
|----------|------------------|-------------------|
| Restaurants / Bistros | Prévoir la demande, ajuster les achats | IA de prévision des ventes |
| Boulangeries / Pâtisseries | Gérer la production, éviter les invendus | Recommandations IA + tableau de bord |
| Hôtels & Snacks | Analyser les avis clients et fidéliser | Analyse de sentiment automatisée |

---

## 3. 🎯 Objectifs du MVP
- Démontrer la **valeur opérationnelle** de la solution sur 3 fonctionnalités clés.
- Tester la **précision des modèles IA** sur des données réelles.  
- Offrir une interface simple, intuitive et connectée.

### Indicateurs de succès (KPI)
| KPI | Objectif |
|-----|-----------|
| Précision prévision des ventes | ≥ 85 % |
| Réduction du gaspillage estimée | -20 % en 1 mois |
| Satisfaction des utilisateurs testeurs | ≥ 80 % |
| Temps de réponse API | < 300 ms |

---

## 4. ⚙️ Fonctionnalités principales du MVP

### 🔹 1. Prévision des ventes et des stocks
- Entrées : historique des ventes, météo, jour de la semaine, événements.  
- Sorties : prévision des ventes et alerte de stock.  
- IA : modèle **Linear Regression** ou **Prophet** (pour MVP).

### 🔹 2. Analyse de sentiment des avis clients
- Entrées : texte des avis Google / TripAdvisor.  
- Sortie : score (positif, neutre, négatif).  
- IA : modèle **DistilBERT** (Hugging Face).

### 🔹 3. Tableau de bord IA
- Visualisation des ventes prévues et réelles.  
- Répartition des sentiments.  
- Recommandations automatiques.  

---

## 5. 🧩 Architecture technique

```
frontend (Next.js / Tailwind)
   ↕
backend (FastAPI)
   ↕
PostgreSQL (Base de données)
   ↕
Modules IA (Prévision / NLP)
```

### Détails :
- **Frontend** : Next.js (React), Tailwind CSS, Chart.js  
- **Backend** : FastAPI (Python), SQLAlchemy, Pydantic  
- **BDD** : PostgreSQL  
- **IA** : TensorFlow / Scikit-learn / Hugging Face  
- **Déploiement** : Docker + Render / Railway

---

## 6. 🧠 Stack technique

| Couche | Outil | Rôle |
|--------|--------|------|
| Frontend | Next.js, TailwindCSS | Interface web réactive |
| Backend | FastAPI | API REST rapide et modulaire |
| BDD | PostgreSQL | Données relationnelles |
| ORM | SQLAlchemy | Mapping objet-relationnel |
| IA | Scikit-learn, Hugging Face | Prévision & NLP |
| Visualisation | Chart.js / Plotly | Graphiques dynamiques |

---

## 7. 🗄️ Base de données

### Schéma SQL
```sql
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    category VARCHAR(50),
    stock INT
);

CREATE TABLE sales (
    id SERIAL PRIMARY KEY,
    product_id INT REFERENCES products(id),
    date DATE,
    quantity INT,
    temperature FLOAT,
    holiday BOOLEAN
);

CREATE TABLE reviews (
    id SERIAL PRIMARY KEY,
    text TEXT,
    sentiment VARCHAR(20),
    score FLOAT,
    created_at TIMESTAMP DEFAULT NOW()
);
```

---

## 8. 🔌 API REST

| Endpoint | Méthode | Description |
|-----------|----------|-------------|
| `/predict-sales` | POST | Prédit les ventes du jour suivant |
| `/analyze-reviews` | POST | Analyse le sentiment d’un texte |
| `/dashboard` | GET | Retourne les statistiques globales |
| `/sales` | GET/POST | Gestion des ventes |
| `/products` | GET/POST | Gestion des produits |

### Exemple : `/predict-sales`
**Request**
```json
{ "day_of_week": 5, "temperature": 22, "holiday": false }
```
**Response**
```json
{ "predicted_sales": 234 }
```

---

## 9. 🤖 Modèles IA

### 🧮 Prévision des ventes
```python
from sklearn.linear_model import LinearRegression

def predict_sales(data):
    X = data[["day_of_week", "temperature", "holiday"]]
    y = data["sales"]
    model = LinearRegression()
    model.fit(X, y)
    return model.predict(X.tail(1))
```

### 💬 Analyse de sentiment
```python
from transformers import pipeline
analyzer = pipeline("sentiment-analysis")

def analyze_review(text):
    return analyzer(text)[0]
```

---

## 10. 🔐 Sécurité & Authentification
- Authentification JWT (FastAPI Users)  
- Gestion des rôles (admin, gérant, employé)  
- Sécurité HTTPS via proxy Nginx ou service cloud

---

## 11. 🗓️ Roadmap de développement

| Phase | Durée | Objectif |
|-------|--------|-----------|
| Semaine 1–2 | Setup FastAPI + DB + modèles de données |
| Semaine 3–4 | Implémentation IA (prévision + NLP) |
| Semaine 5 | Création du dashboard frontend |
| Semaine 6 | Tests utilisateurs + déploiement cloud MVP |

---

## 12. 📊 Indicateurs de performance

- **Précision des prédictions** : comparer ventes réelles vs prédites  
- **Utilisation de l’app** : nombre de connexions / jour  
- **Taux d’adoption** : nombre d’établissements actifs  
- **Satisfaction utilisateur** : feedback qualitatif  

---

## 13. 🌍 Impact environnemental, social et économique

| Dimension | Impact | Indicateur |
|------------|---------|------------|
| Environnemental | Réduction du gaspillage alimentaire | -20 % en moyenne |
| Social | Soutien aux petits commerçants | + Gain de productivité |
| Économique | Optimisation des achats et marges | +5–15 % de bénéfice net |

---

## 📦 Livrables MVP
- Backend FastAPI complet  
- Schéma SQL PostgreSQL  
- Frontend Next.js avec dashboard  
- Modèles IA (prévision + sentiment)  
- Documentation et API docs auto (`/docs`)

---

**Date :** 20/10/2025  
**Projet :** Ceros AI  
**Version :** MVP v1.0
