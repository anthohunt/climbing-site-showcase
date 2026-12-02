[English](README.md) · **Français**

# Site d'un collectif de moniteurs d'escalade

**Le site d'un collectif de moniteurs d'escalade, que son gérant fait vivre seul, sans toucher au code.**

> Dépôt vitrine : le code et les données du client sont privés. Cette page décrit le projet avec des enregistrements d'écran du site en ligne et un schéma d'architecture.

![Sur le site en ligne, le calendrier en vue mois puis liste ; « Réserver cette date » ouvre le formulaire de demande sur cette date et un visiteur tape son nom](docs/demo.fr.webp)

<details><summary>Démo en anglais</summary>

![Sur le site en ligne, en anglais : les activités, une sortie, le calendrier en vue liste puis mois, le formulaire de demande (un visiteur tape un e-mail, rien n'est envoyé), puis la carte](docs/demo.webp)

</details>

*Enregistré sur le site en ligne : calendrier, puis « Réserver cette date » ; le formulaire s'ouvre avec la date déjà choisie (rien n'est envoyé).*

## Pourquoi

Une petite structure d'escalade vend des sorties encadrées. Il lui faut un site qui présente ses activités, ses lieux et ses moniteurs, affiche les prochaines dates et reçoit les demandes. Le gérant n'est pas développeur : il doit pouvoir tout modifier lui-même, des tarifs aux libellés, en français comme en anglais.

## Fonctionnalités

- **Activités et calendrier.** Filtres par type, région ou mois ; vue liste ou mois ; « Réserver cette date » ouvre le formulaire de demande sur cette date.
- **Carte.** Les lieux sur une carte OpenStreetMap ; chaque marqueur liste les sorties qui s'y déroulent.
- **Administration.** Le gérant modifie les activités (plusieurs tarifs chacune), les dates, les lieux, chaque libellé public, les sections des pages et les menus, avec un aperçu avant publication. Chaque enregistrement rafraîchit les pages concernées.
- **Albums photo.** Après une sortie, les participants reçoivent un lien privé vers les photos et peuvent laisser un avis étoilé, publié après modération.
- **Version anglaise.** Sous `/en` ; les sections de l'administration ont une bascule FR/EN, et un champ anglais vide affiche le texte français.
- **Statistiques.** Visiteurs, pages, provenance, appareils et pays, sans cookie ni adresse IP stockée.

## En service

En novembre 2026, le client avait créé 11 activités (9 publiées) et 9 lieux ; 345 libellés de l'interface sont traduits et l'éditeur de pages propose 15 types de blocs.

## Architecture

![Architecture : visiteurs et gérant passent par le site Next.js sur Vercel ; pages publiques et administration lisent et écrivent dans une base Supabase ; chaque enregistrement de l'administration rafraîchit les pages publiques ; les photos des albums sont dans le stockage Supabase ; les cartes viennent d'OpenStreetMap](docs/architecture.fr.svg)

<details><summary>Schéma en anglais</summary>

![Architecture: visitors and the manager use the Next.js site on Vercel; public pages and the admin read and write a Supabase database; each admin save refreshes the public pages; album photos are in Supabase storage; maps use OpenStreetMap](docs/architecture.svg)

</details>

## Technologies et hébergement

- **Technologies.** Next.js 16, React 19, Tailwind CSS, Leaflet ; Supabase pour la base, l'authentification et le stockage des photos.
- **Hébergement.** Vercel pour le site, Supabase (région Paris) pour la base et les photos.
- **État.** En ligne depuis septembre 2026 ; le client modifie lui-même son contenu.

## Limites connues

- L'éditeur de blocs n'a pas encore de bascule FR/EN.
- Sous `/en`, le menu principal et les dates restent en français (visible dans la démo).
- Les pages publiques sont en cache 10 minutes ; seules les pages touchées par un enregistrement de l'administration sont rafraîchies aussitôt.

## Vérifications du dépôt

Ce dépôt ne contient que de la documentation. Un workflow GitHub Actions vérifie que chaque image citée par les deux README existe, que les deux README montrent les mêmes images, que les schémas ont un titre et une description, et que les liens externes répondent.

---

**Anthony Hunt** · [ingevision.cloud](https://ingevision.cloud/?p=collectif-vertical) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)

Le code et les données du client sont privés. Les enregistrements d'écran montrent le site en ligne du client.
