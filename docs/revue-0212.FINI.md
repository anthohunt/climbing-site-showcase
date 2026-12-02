# Revue du 02/12/2026 — climbing-site-showcase : terminé

- Branche : https://github.com/anthohunt/climbing-site-showcase/tree/revue-0212 (jamais fusionnée dans `main`)
- Run CI vert (jobs `docs` et `links`) : https://github.com/anthohunt/climbing-site-showcase/actions/runs/46906569411
- Audit complet : [docs/audit-0212.md](audit-0212.md)

## Ce qui a changé sur la branche

1. `docs: add 02/12 showcase audit` : l'audit.
2. `docs(architecture): …` : titre des schémas corrigé (« gym » était faux), `<desc>` ajoutée et liée par `aria-labelledby`, boîte Photos dans le style interne (Supabase).
3. `docs(readme): …` : bandeau « dépôt vitrine, code privé » sous le titre, section « Why », chiffres repris du premier README (commit b6399c3, novembre 2026), sections renommées, « Known limits », ordre du calendrier corrigé dans le texte alternatif, liens ingevision canoniques. Le README français montre d'abord la démo et le schéma français.
4. `ci: …` : 8 tests `unittest` (images présentes, textes alternatifs, mêmes images dans les deux README, liens de langue, même nombre de sections, schémas titrés et décrits, aucun e-mail, chemin local, IP ou clé dans les fichiers suivis) et vérification des liens avec lychee (LinkedIn exclu, il bloque les robots). Workflow lancé aussi chaque lundi.

## Statut de chaque critique de l'audit

### 1. Données privées, sécurité
- `.claude/settings.json` commité (bypassPermissions) — **à valider par Anthony** : c'est le fichier de réglages de cette session, commité exprès ; je ne l'ai pas supprimé pour ne pas casser les sessions lancées sur cette branche. Il ne doit jamais arriver sur `main`. Geste : à la fin de la revue, supprimer la branche `revue-0212` ou `git rm --cached .claude/settings.json` avant toute fusion.
- E-mail dans ce même fichier — **à valider par Anthony** (même geste).
- Liens Google Drive dans l'historique (d23ec3f) — **à valider par Anthony** : retirer le partage public des deux fichiers dans Drive (Partager → Accès général → Limité).
- Deux identités d'auteur et e-mail dans des commits — **à valider par Anthony** : GitHub → Settings → Emails → cocher « Keep my email addresses private » et « Block command line pushes that expose my email ». Historique de `main` non réécrit (règle).
- URL de sessions privées dans les messages de commit — **non fait** : historique non réécrit ; les nouveaux commits portent le trailer de session imposé par l'outil.
- Marque du client visible dans les démos alors que le texte ne la nomme pas — **à valider par Anthony** : le nom est déjà public via le slug ingevision ; décider de l'assumer (avec accord écrit du client) ou de refilmer en masquant le logo.
- Ancien GIF de 1,3 Mo dans l'historique — **non fait** (réécriture d'historique interdite ; impact faible).

### 2. Métadonnées GitHub
- Description qui ne dit pas « vitrine » — **à valider par Anthony** (proposition plus bas).
- Deux topics génériques — **à valider par Anthony** (proposition plus bas).
- Branche `refonte` parasite (contenu identique à `main`) — **à valider par Anthony** : `git push origin --delete refonte`.
- Homepage non canonique — **fait** dans le README ; **à valider par Anthony** pour le champ « Website » du dépôt.
- Pas de licence ni de mention de droits — **fait en partie** : ligne finale « Screenshots show the client's live site » ; **à valider par Anthony** : ajouter « published with the client's permission » si c'est vrai.
- Aucune release — **non fait** : la vidéo complète n'est pas dans le dépôt ; optionnel.

### 3. README
- La promesse « sans toucher au code » n'est pas filmée (aucune capture de l'admin) — **non fait** : l'admin est privée et son URL n'est pas dans le dépôt. Geste : capturer avec Playwright 10 à 15 s d'admin (modifier un tarif → aperçu → enregistrer → page publique à jour) et me la confier pour l'intégrer sous l'accroche.
- Site en ligne non lié — **à valider par Anthony** : ajouter un lien « Live site » si le client l'accepte, sinon le dire.
- Démo anglaise avec menu et dates en français — **fait** côté README (limite écrite dans « Known limits ») ; la correction i18n dans le code privé est **non faite** (hors dépôt).
- README français qui montre d'abord l'anglais — **fait**.
- Rôle, durée, contexte absents — **à valider par Anthony** : je n'ai pas ces faits ; ligne à compléter, par exemple « My role: design, development, deployment and handover, alone, N weeks in 2026 ».
- Chiffres supprimés — **fait** (repris du commit b6399c3, datés novembre 2026).
- « Pourquoi » supprimé — **fait**.
- « Code privé » relégué en bas — **fait** (bandeau sous le titre).
- Pas de section Limites — **fait**.
- Promesses invérifiables (sans cookie, aperçu, rafraîchissement) — **non fait** : il faudrait un lien vers la politique de confidentialité du site en ligne ou une capture de l'admin.
- Noms incohérents (« gym », « site », « structure ») — **fait** dans les README et les SVG ; la page ingevision doit être resynchronisée (voir gestes de production).
- Titres de section maladroits — **fait** (Features, Stack and hosting).
- « Souvenir albums » — **fait** (« Photo albums ») ; « outing » et « enquiry » gardés (anglais britannique correct).
- Texte alternatif « month then list » faux — **fait** (« list then month »).
- Dates d'octobre 2026 qui datent la démo — **non fait** : je ne connais pas la date exacte d'enregistrement ; à préciser dans la légende ou refilmer.

### 4. Démos (webp)
- Texte illisible (contenu sur environ 460 px) — **non fait** : refilmer sur le site en ligne à 1280 px et recadrer ; URL du site absente du dépôt.
- Démos non homogènes (format, cadence, curseur) — **non fait** (même raison).
- Démo FR qui passe la moitié du temps sur une saisie — **non fait** (même raison).
- Plus de vidéo complète depuis le retrait de Drive — **non fait** ; geste proposé : mp4 en asset de release ou sur ingevision.cloud/clips/.

### 5. Schémas
- Titre faux, pas de `<desc>` — **fait**.
- Briques manquantes (auth, notification, WhatsApp) — **fait en partie** : l'authentification Supabase est citée dans « Stack » ; le schéma n'est pas modifié, la notification n'étant pas prouvée dans le dépôt.
- Boîte Photos au style externe — **fait**.
- Étapes 1 à 5 sans légende — **non fait** (basse ; la `<desc>` décrit maintenant le flux).
- Pas de variante sombre — **non fait** (basse ; le fond blanc reste lisible).
- Police non embarquée — **non fait** (polices de repli déclarées ; acceptable).

### 6. Historique
- Langues mélangées dans les messages — **fait** pour les nouveaux commits (anglais) ; ancien historique non réécrit.
- Fusion « reviewed by Anthony » sans PR — **non fait** (historique de `main`) ; à l'avenir, passer par une PR.
- Doublon de d3cda11 sur `refonte` — **à valider par Anthony** (supprimer `refonte`).
- Reste de modèle dans le premier commit, commit de session — **non fait** (historique).

### 7. Outillage
- Pas de vérification des liens — **fait** (lychee en CI, hebdomadaire).
- Pas de contrôle d'alignement des deux README ni de lint — **fait** pour l'alignement (tests) ; markdownlint **non fait**.
- Pas de preuve de qualité (Lighthouse) — **non fait** : nécessite l'URL du site en ligne.

### 8. Cohérence avec ingevision.cloud
- Titre différent sur ingevision — **fait** côté README (H1 aligné sur « Climbing instructors' website ») ; **à valider par Anthony** : resynchroniser le README embarqué dans la page.
- Aucun lien vers le site du client — **à valider par Anthony** (même décision que plus haut).

### Comparaison avec les dépôts de référence
- Démo en ligne et licence en tête — **fait en partie** (bandeau, démo, droits) ; lien vers le site **à valider**.
- Contexte absent — **fait** (Why, chiffres, limites).

## Réglages GitHub proposés (non appliqués)

- Description : `Showcase (code private): website a climbing instructors' collective runs alone. Next.js, Supabase. Demo and architecture.`
- Topics : `showcase`, `portfolio`, `case-study`, `nextjs`, `react`, `supabase`, `vercel`, `tailwindcss`, `leaflet`, `openstreetmap`, `i18n`, `cms`
- Website : `https://ingevision.cloud/en/?p=collectif-vertical`

## Gestes de production à valider

1. Drive : retirer le partage public des deux vidéos citées en d23ec3f.
2. GitHub : bloquer les pushs qui exposent l'e-mail ; supprimer la branche `refonte` ; appliquer description, topics et site ci-dessus.
3. ingevision.cloud : resynchroniser le README embarqué dans la page `collectif-vertical` (FR et EN) après fusion.
4. Démos : refilmer sur le site en ligne (1280 px, 16:9, curseur visible, au moins 10 i/s) et ajouter un court clip de l'admin.
5. Fin de revue : ne pas fusionner `.claude/settings.json` dans `main`.
