**English** · [Français](README.fr.md)

# Climbing instructors' website

**A website for a collective of climbing instructors, which its manager runs alone, without touching the code.**

> Showcase repository: the code and the client's data are private. This page describes the project with screen recordings of the live site and an architecture diagram.

![On the live site in English: activities, an outing's page, the calendar in list then month view, the enquiry form (a visitor types an e-mail, nothing is sent), then the map](docs/demo.webp)

<details><summary>French version of the demo</summary>

![On the live site in French: the calendar in month then list view; "Réserver cette date" opens the enquiry form on that date and a visitor types a name](docs/demo.fr.webp)

</details>

*Recorded on the live site: activities, an outing, the calendar, the enquiry form (never sent), the map. The instructors' own texts stay in French.*

## Why

A small climbing organisation sells guided outings. It needs a site that presents its activities, venues and instructors, shows upcoming dates and takes enquiries. The manager is not a developer and must be able to change everything, from prices to labels, in French and in English.

## Features

- **Activities and calendar.** Filters by type, region or month; list or month view; "Book this date" opens the enquiry form on that date.
- **Map.** Venues on an OpenStreetMap map; each marker lists the outings held there.
- **Admin.** The manager edits activities (several prices each), dates, venues, every public label, page sections and menus, and previews before publishing. Each save refreshes the affected pages.
- **Photo albums.** After an outing, participants get a private link to the photos and can leave a star rating, published after moderation.
- **English version.** Under `/en`; admin sections have a FR/EN toggle, and an empty English field shows the French text.
- **Statistics.** Visitors, pages, referrers, devices and countries, with no cookie and no stored IP address.

## In use

As of November 2026 the client had created 11 activities (9 published) and 9 venues; 345 interface labels are translated and the page editor offers 15 block types.

## Architecture

![Architecture: visitors and the manager use the Next.js site on Vercel; public pages and the admin read and write a Supabase database; each admin save refreshes the public pages; album photos are in Supabase storage; maps use OpenStreetMap](docs/architecture.svg)

<details><summary>French version of the diagram</summary>

![Architecture : visiteurs et gérant passent par le site Next.js sur Vercel ; pages publiques et administration lisent et écrivent dans une base Supabase ; chaque enregistrement de l'administration rafraîchit les pages publiques ; les photos des albums sont dans le stockage Supabase ; les cartes viennent d'OpenStreetMap](docs/architecture.fr.svg)

</details>

## Stack and hosting

- **Stack.** Next.js 16, React 19, Tailwind CSS, Leaflet; Supabase for the database, authentication and photo storage.
- **Hosting.** Vercel for the site, Supabase (Paris region) for the database and photos.
- **Status.** Online since September 2026; the client edits its own content.

## Known limits

- The block editor has no FR/EN toggle yet.
- Under `/en`, the main menu and the dates are still in French (visible in the demo).
- Public pages are cached for 10 minutes; only pages touched by an admin save are refreshed at once.

## Repository checks

This repository holds documentation only. A GitHub Actions workflow checks that every image referenced by the two READMEs exists, that both READMEs show the same images, that the diagrams carry a title and a description, and that external links answer.

---

**Anthony Hunt** · [ingevision.cloud](https://ingevision.cloud/en/?p=collectif-vertical) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)

Code and client data are private. Screen recordings show the client's live site.
