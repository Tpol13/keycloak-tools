[TOCM]

[TOC]

# Keycloak Tools
## Ce que ça fait...

### Français
Outils d'urgence intervention !!! :D

* Change un mot de passe
    * compatible Argon2
* Active ou désactive un compte
* Force le changement de mot de passe.
* Liste les 'realms'
* Liste les utilisateurs

    Il sait récupérer les identifiants DBASE dans docker-compose.yml

## Motivation
Dans mon entreprise, nous devons changer nos mots de passe tous les 6 mois, y compris le compte administrateur, et nous n’avons pas l’autorisation de les stocker dans un coffre commun (Keepass ou autre gestionnaire connecté).

Nous avons voulu simuler une perte totale d’accès au compte super-admin de Keycloak, installé avec les variables d’environnement (`KC_*`), donc sans fichier de configuration dans le conteneur.

Nous avons réussi à récupérer l’accès avec la méthode détaillée dans le [tutoriel officiel](https://www.keycloak.org/server/bootstrap-admin-recovery), mais non sans mal.  
Le processus était assez stressant — la moindre erreur avec `kc.sh` et ses options peut corrompre l’image Docker ou bloquer le conteneur, rendant le système d’authentification inutilisable.  
Nous avons fait plusieurs erreurs avant de pouvoir enfin changer le mot de passe du super-admin, notamment en lançant `kc.sh` sans les options de base SQL !

En résumé, changer un mot de passe doit être rapide, et devoir lire une documentation complète à chaque fois est inacceptable.  
Nous n’utilisons pas assez souvent `kc.sh` pour mémoriser toutes ses contraintes, même si elles sont justifiées.  
Keycloak est un outil parmi d’autres, et nous ne souhaitons pas devenir des experts de `kc.sh`.

C’est pourquoi j’ai développé **keyc-tools.py**, sur mon temps libre — pour changer un mot de passe en urgence sans avoir à me souvenir de la syntaxe ni des prérequis... même s’il faut arrêter le service pendant une minute (chrono en main !).

Je vous le partage donc pour que vous puissiez l’utiliser aussi :D

### Exemple 1
Si vous avez le fichier `docker-compose.yml` disponible, placez-le dans le même dossier que `keyc-tools.py` afin qu’il récupère automatiquement les informations SQL. Puis exécutez :
```
python3 keyc-tools.py realm=master user=kadmin password
ou
python3 keyc-tools.py realm=master user=kadmin password="XxxxXxx"
```

### Exemple 1.1 - Tous les realms
```
python3 keyc-tools.py user=kadmin password
```

### Exemple 2
Sans `docker-compose.yml`, utilisez la syntaxe complète :

***<!> Si le compte est désactivé, ajoutez l’option "activate"***
```
python3 keyc-tools.py dbuser=NomUserDB dbname=NomDB dbpassword=MotDePasse dbhost=localhost dbport=3306 dbtype=mariadb realm=master user=kadmin password
```

### Exemple 3 - Lister les utilisateurs
```
./keyc-tools.py get_user
```

#### Exemple 3.1 - Pour un 'realm' spécifique
```
./keyc-tools.py get_user realm=master
```

## Example 4
```
./keyc-tools.py help  :)
```

# Tutoriel d’installation / aide-mémoire
* [Extrait du tutoriel d’installation / aide-mémoire](https://mans.gyptis.org/w/Keycloak:Tutorial_EN#faqs-qa-2)
