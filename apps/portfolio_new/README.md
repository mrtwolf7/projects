# Tiziano Lupo — Portfolio

A SvelteKit portfolio for completed projects, ongoing investigations and open questions.

## Run locally

```bash
npm install
npm run dev -- --open
```

## Check and build

```bash
npm run check
npm run build
```

## Content

- `src/lib/data/projects.ts` — completed projects and project metadata.
- `src/lib/data/lab.ts` — active investigations, current focus and next steps.
- `src/lib/data/questions.ts` — open questions and ideas.

The pages and cards read from these files, so most content updates do not require editing Svelte components.

## Routes

- `/` — homepage
- `/projects` — completed project archive
- `/projects/[slug]` — individual project overview
- `/lab` — ongoing investigations
- `/questions` — open questions
- `/about` — about this space

The site currently uses SvelteKit with `adapter-auto`. Hosting-specific adapter configuration can be added once the deployment platform is chosen.
