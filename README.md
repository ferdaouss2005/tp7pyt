# tp7pyt



### Exercice 1 : Utilisation des classes Mixins


<img width="646" height="109" alt="image" src="https://github.com/user-attachments/assets/5f0756df-785f-4da8-8844-275158e918e7" />


Dans cet exercice, j'ai utilisé les classes Mixins pour ajouter plusieurs comportements à une classe `Document`. J'ai créé les mixins `Horodatable`, `Validable`, `Serializable` et `Historisable`. La classe `Document` combine ces fonctionnalités pour valider son titre, enregistrer la date de sauvegarde, conserver un historique des actions et convertir ses données en JSON. Cette approche permet de séparer les responsabilités et de réutiliser les comportements.

### Exercice 2 : Gestion d'un contrat avec Mixins

<img width="514" height="83" alt="image" src="https://github.com/user-attachments/assets/206cdd36-a067-4b8d-a74a-9638f25e83af" />


Dans cet exercice, j'ai créé plusieurs mixins pour ajouter des fonctionnalités réutilisables à la classe `Contrat`. Le mixin `Serializable` permet de convertir un contrat en JSON et de le reconstruire à partir d'une chaîne JSON. Le mixin `Historisable` conserve les anciennes descriptions, tandis que `Journalisable` affiche les actions réalisées. J'ai également ajouté `Horodatable` pour enregistrer la date des opérations. Cette organisation permet de séparer les responsabilités et de rendre le code modulaire.

### Exercice 3 : Gestion des tâches professionnelles avec Mixins

<img width="548" height="113" alt="image" src="https://github.com/user-attachments/assets/b79236b4-709e-4b02-a39d-280d87fcf91f" />


Dans cet exercice, j'ai développé une classe `Tache` en utilisant trois mixins : `ValidationMixin`, `HistoriqueMixin` et `JournalisationMixin`. Le premier vérifie que le titre est obligatoire, le deuxième conserve les anciennes versions de la description et le troisième affiche les actions effectuées sur la tâche. J'ai implémenté les méthodes `mettre_a_jour()` et `afficher_historique()` pour gérer les modifications et consulter l'historique. J'ai également utilisé `datetime.now()` et le module `copy` pour conserver les anciennes données.
