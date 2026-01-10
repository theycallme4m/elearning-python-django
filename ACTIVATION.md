# Activation de l'environnement virtuel

Pour utiliser ce projet, vous devez activer l'environnement virtuel Python.

## Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

Si vous obtenez une erreur de politique d'exécution, exécutez d'abord :
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Windows CMD

```cmd
venv\Scripts\activate
```

## Linux / Mac

```bash
source venv/bin/activate
```

## Vérifier l'activation

Une fois activé, vous devriez voir `(venv)` au début de votre ligne de commande.

## Désactiver l'environnement virtuel

Tapez simplement :
```bash
deactivate
```
