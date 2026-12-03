# Hands-on de Git en pareja

Tiempo: unos 50 minutos. Trabajáis dos personas sobre este mismo repositorio. Decidid quién es **A** y quién es **B** (A es quien tiene el nombre de usuario primero por orden alfabético).

Cada paso marca quién lo hace. Cuando pongáis `ana/` o `luis/` en el nombre de una rama, usad vuestro propio nombre.

## 0. Antes de empezar

Comprobad que funciona esto en una terminal (en VS Code: menú Terminal, Nueva terminal):

```
git --version
git config --global user.name
git config --global user.email
```

Si los dos últimos no devuelven nada, configuradlos:

```
git config --global user.name "Vuestro Nombre"
git config --global user.email "el-email-de-vuestra-cuenta-de-GitHub"
```

También tenéis que tener cuenta en GitHub y saber el nombre de usuario de vuestra pareja.

## 1. Crear el repositorio de la pareja (A) y clonar (los dos)

**A**: abrid https://github.com/muds-26-27-estadistica/plantilla-git-handson y pulsad **Use this template**, luego **Create a new repository**. Ponedle de nombre `git-handson`, marcad **Private** y crearlo. Después, en el repositorio nuevo: **Settings**, **Collaborators**, **Add people**, y añadid a B con su usuario. **B** recibe un correo y tiene que aceptar la invitación.

**Los dos**: en la página del repositorio de A, botón verde **Code**, copiad la URL HTTPS.

En VS Code: `Ctrl+Shift+P`, escribid `Git: Clone`, pegad la URL y elegid una carpeta. O en terminal:

```
git clone URL_DEL_REPOSITORIO
cd nombre-del-repositorio
```

La primera vez se abrirá una ventana del navegador para iniciar sesión en GitHub. Es normal.

Ejecutad `python analisis.py`. Ahora mismo debe salir `En alerta: ninguna`, porque falta calcular las medias. Lo compararéis al final.

## 2. Cada uno crea su rama (los dos)

```
git switch -c ana/umbral        # A
git switch -c luis/umbral       # B
```

En VS Code se ve el nombre de la rama abajo a la izquierda.

## 3. Trabajad cada uno en lo suyo

**A** hace dos commits.

1. En `analisis.py`, la función `resumen` tiene un TODO. Sustituid el `return {}` por:

   ```python
   return {t: media(v) for t, v in ventas.items()}
   ```

   Quitad el comentario del TODO. Ejecutad el script. Commit con el mensaje `Calcular la media por tienda`.

2. Cambiad `UMBRAL_ALERTA = 100` por `UMBRAL_ALERTA = 120`. Commit con el mensaje `Subir el umbral de alerta a 120`.

**B** hace un commit.

1. Cambiad `UMBRAL_ALERTA = 100` por `UMBRAL_ALERTA = 90`. Commit con el mensaje `Bajar el umbral de alerta a 90`.

Para hacer un commit en VS Code: panel Control de código fuente (`Ctrl+Shift+G`), `+` junto al fichero, escribir el mensaje y pulsar Confirmar. En terminal:

```
git add analisis.py
git commit -m "Calcular la media por tienda"
```

Comprobad con `git log --oneline` que vuestros commits aparecen.

## 4. Subir la rama (los dos)

```
git push -u origin ana/umbral      # A
git push -u origin luis/umbral     # B
```

## 5. Primer pull request (A abre, B revisa)

**A**: en GitHub aparece un aviso amarillo con **Compare & pull request**. Rellenad la plantilla y crearlo hacia `main`. Añadid a B como revisor.

**B**: abrid el PR de A, pestaña **Files changed**. Dejad al menos un comentario en una línea concreta (puede ser una pregunta). Después **Review changes**, **Approve**, y **Merge pull request**.

Ahora `main` tiene los cambios de A y la rama de B no.

## 6. Conflicto (B)

Es el momento esperado. B quiere subir su cambio, pero `main` ha cambiado la misma línea.

```
git fetch
git merge origin/main
```

Git avisa de un conflicto en `analisis.py`. En VS Code el fichero aparece con una exclamación. Ábrelo y verás esto:

```
<<<<<<< HEAD
UMBRAL_ALERTA = 90
=======
UMBRAL_ALERTA = 120
>>>>>>> origin/main
```

Hablad entre vosotros y decidid qué valor se queda. Elegid en VS Code *Accept Current*, *Accept Incoming* o *Accept Both* y borrad a mano lo que sobre. El fichero final no debe contener `<<<<<<<`, `=======` ni `>>>>>>>`. Después:

```
python analisis.py
git add analisis.py
git commit --no-edit
git push
```

`--no-edit` usa el mensaje que Git ya ha preparado para la fusión. Si omitís esa opción, se puede abrir un editor de texto en la terminal (Vim) y es fácil quedarse atascado.

## 7. Segundo pull request (B abre, A revisa)

Mismo proceso al revés. **B** abre el PR de `luis/umbral` hacia `main`, **A** lo revisa, comenta y lo aprueba. Se fusiona.

## 8. Comprobar el resultado (los dos)

```
git switch main
git pull
git log --graph --oneline
```

Debéis ver las dos ramas que se unen. Ejecutad `python analisis.py`: debe salir lo mismo en los dos ordenadores.

## 9. Retos (si os sobra tiempo)

1. Cread un fichero `.env` con una contraseña inventada. Ejecutad `git status`. ¿Aparece? ¿Por qué no?
2. Haced un commit tonto en vuestra rama y deshacedlo con `git revert HEAD`. Mirad cómo queda el log.
3. Que A escriba su nombre en la sección Equipo del README y B el suyo. ¿Hay conflicto? ¿Depende de dónde lo escribáis?

## Si te sale este error

| Mensaje | Qué pasa | Qué hacer |
|---|---|---|
| `Authentication failed` o `Permission denied` | B no ha aceptado la invitación o has iniciado sesión con otra cuenta | Acepta la invitación (B) en el correo. Si sigue, borra la credencial guardada en Windows (Administrador de credenciales, `git:https://github.com`) y repite el push |
| `rejected ... (non-fast-forward)` o `fetch first` | Alguien ha subido a esa rama antes que tú | `git pull` y vuelve a hacer `git push` |
| `You have unmerged paths` | Tienes un conflicto sin terminar | Resuelve los ficheros marcados, `git add` y `git commit` |
| `HEAD detached at ...` | Te has quedado en un commit suelto, no en una rama | `git switch nombre-de-tu-rama` |
| `Please tell me who you are` | Falta `user.name` y `user.email` | Ver apartado 0 |
| `LF will be replaced by CRLF` | Aviso de saltos de línea en Windows | Ignóralo, el repo ya está preparado |
| El PR no deja fusionar | Hay conflicto con `main` | Haz el paso 6 en tu rama y vuelve a subir |
