# Conception — vocabulaire et règles du Bullet Journal

Ce document fixe le vocabulaire et les règles que la bibliothèque `bujo`
implémente. Les noms de classes, d'attributs et de méthodes du code en
découlent directement.

## 1. Glossaire

| Terme | Définition | Dans le code |
|---|---|---|
| Entrée | Ligne courte écrite dans le journal (*rapid logging*) : une tâche, un événement ou une note. | `Entree` (abstraite) |
| Tâche | Chose à faire. Elle a un état qui évolue : à faire, terminée, migrée, planifiée ou abandonnée. | `Tache`, `EtatTache` |
| Événement | Chose qui a lieu à une date donnée, éventuellement à une heure précise. | `Evenement` |
| Note | Information à retenir, sans action à mener. | `Note` |
| Daily Log | Journal du jour, rempli au fil de la journée par des entrées courtes. | semaine 2 |
| Monthly Log | Vue d'un mois : le calendrier et la liste des tâches du mois. | semaine 2 |
| Future Log | Vue sur les mois à venir, pour noter ce qui est prévu plus tard. | semaine 3 |
| Index | Table des matières du journal : où trouver chaque log et chaque collection. | semaine 3 |
| Collection | Page thématique libre (liste de lecture, projet, courses…). | semaine 3 |
| Migration | En fin de journée ou de mois, chaque tâche non terminée est migrée (recopiée dans un autre log), planifiée (envoyée dans le Future Log) ou abandonnée. | `migrer()`, `planifier()` en semaine 2 |
| Signifiant | Marque ajoutée devant une entrée : `*` pour une priorité, `!` pour une idée. | semaine 2 |

## 2. Symboles du rapid logging

| Symbole | Signification | Retour de `symbole()` |
|---|---|---|
| • | Tâche à faire | `"•"` |
| × | Tâche terminée | `"×"` |
| > | Tâche migrée (reportée à un autre jour ou mois) | `">"` |
| < | Tâche planifiée dans le Future Log | `"<"` |
| ~~tâche~~ | Tâche abandonnée : son nom est barré | `"•"`, et le nom est barré à l'affichage |
| ○ | Événement | `"○"` |
| – | Note | `"–"` |
| `*` / `!` | Signifiants : priorité / idée | semaine 2 |

## 3. Transitions d'état d'une tâche

« oui » : transition autorisée. « non » : transition interdite, la méthode
lève `ErreurTransitionInterdite`.

| État actuel | `terminer()` | `abandonner()` | `migrer()` | `planifier()` |
|---|---|---|---|---|
| à faire | oui | oui | oui | oui |
| terminée | non | non | non | non |
| migrée | non | non | non | non |
| planifiée | non | non | non | non |
| abandonnée | non | non | non | non |

**Seul l'état « à faire » permet une transition ; les quatre autres états
sont finaux.** Migrer ou planifier une tâche ne la déplace pas : l'originale
reste dans son log avec le symbole `>` ou `<`, et une nouvelle tâche est
créée dans le log cible. L'historique du journal reste ainsi intact, et
c'est pour cela que chaque entrée a un identifiant unique.

Le sujet cite deux transitions interdites, qui découlent de ces règles :
terminer une tâche abandonnée, et migrer une note (une note n'a pas d'état,
la classe `Note` n'a donc pas de méthode `migrer()`).

## 4. Choix de conception

- **Identifiant unique.** Chaque entrée reçoit un `uuid4` à sa création, en
  lecture seule. Deux tâches peuvent porter le même nom et une tâche
  réapparaît de jour en jour par migration : le nom ne peut pas servir
  d'identifiant. Deux entrées sont égales si et seulement si elles ont le
  même identifiant.
- **Nom.** Le nom est obligatoire. Un nom vide ou composé uniquement
  d'espaces lève `ErreurNomVide` ; les espaces en début et en fin sont
  retirés.
- **Dates.** `date_log` (le jour du log de l'entrée) est une `date`, et non
  un `datetime` : un log correspond à une journée. Une valeur d'un autre
  type lève `ErreurDateInvalide`. Par défaut, c'est la date du jour ; pour
  un événement, c'est la date de l'événement.
- **Table des transitions.** Les transitions autorisées sont décrites dans
  un dictionnaire (`TRANSITIONS_AUTORISEES`) plutôt que par une suite de
  `if` : ajouter `migrer()` et `planifier()` en semaine 2 ne demandera pas
  de changer la logique de contrôle.

## 5. Sources

| Source | Ce qu'elle apporte |
|---|---|
| Sujet du projet (`projet.pdf`, CY Tech, octobre 2026) | Éléments du journal, symboles du rapid logging, règle de migration, transitions interdites citées en exemple |
| [BuJo – Bullet Journal (partie 1)](https://christophethibierge.com/blogthib/2018/11/04/bujo-bullet-journal-1/), C. Thibierge | Le BuJo comme carnet chronologique « tout-en-un » avec un index et des pages numérotées ; principe du report d'une tâche non faite (cité en commentaire) |
| [BuJo 2 – ajouts, modifications, retraits](https://christophethibierge.com/blogthib/2018/11/06/bujo-2/), C. Thibierge | Index chronologique (original) ou alphabétique avec renvois ; recopie des tâches non faites |
| [BuJo 3 – critiques](https://christophethibierge.com/blogthib/2018/12/31/bujo-3-critiques/), C. Thibierge | Limites de la méthode : temps de mise en forme, abandon après l'enthousiasme initial, risque d'une « énorme ToDo list » |
| [thibierge.net](https://thibierge.net/index.html) | Page consultée le 26/11/2026 : c'est un site de ressources en finance, sans contenu sur le Bullet Journal |
| [Comment faire un bullet journal](https://www.clairefontaine.com/fr/actualites/comment-faire-un-bullet-journal-n105), Clairefontaine | Inaccessible le 26/11/2026 (connexion refusée par le serveur) : à relire plus tard |

Les articles de C. Thibierge décrivent la pratique personnelle de leur
auteur ; ils ne donnent ni la liste des symboles, ni les règles de
migration. Ces deux points sont donc tirés du sujet du projet.
