<script lang="ts">
  import ProjectCard from '$lib/components/ProjectCard.svelte';
  import { projects } from '$lib/data/projects';
  let category = $state('All');
  const categories = ['All', ...new Set(projects.map((project) => project.category.split(' · ')[0]))];
  let filtered = $derived(category === 'All' ? projects : projects.filter((project) => project.category.startsWith(category)));
</script>

<svelte:head><title>Projects — Tiziano Lupo</title><meta name="description" content="Completed data projects and interactive investigations." /></svelte:head>

<section class="page-intro"><p class="eyebrow">THE ARCHIVE / 01</p><h1>Projects <em>& experiments.</em></h1><p>A collection of investigations, visualisations and small tools. Each project starts with a question and follows the data wherever it leads.</p></section>
<div class="filter-bar"><span class="filter-label">FILTER BY TOPIC</span><div class="filters">{#each categories as item}<button class:chosen={category === item} onclick={() => category = item}>{item}</button>{/each}</div><span class="count">{filtered.length.toString().padStart(2, '0')} PROJECTS</span></div>
<div class="project-grid">{#each filtered as project}<ProjectCard {project} />{/each}</div>

<style>
  .page-intro { padding: 78px 0 55px; max-width: 720px; }.eyebrow { color: #66816c; font: 10px 'DM Mono', monospace; letter-spacing: .1em; }.page-intro h1 { margin: 18px 0; font: 500 clamp(45px, 6vw, 68px)/1.1 'Playfair Display', serif; letter-spacing: -2px; }.page-intro h1 em { color: #64866c; }.page-intro > p:last-child { max-width: 570px; color: #6d776f; font-size: 15px; line-height: 1.8; }.filter-bar { display: flex; align-items: center; gap: 20px; padding: 17px 0; margin-bottom: 28px; border-top: 1px solid #d9dcd4; border-bottom: 1px solid #d9dcd4; }.filter-label, .count { flex-shrink: 0; color: #8a948b; font: 9px 'DM Mono', monospace; letter-spacing: .06em; }.filters { display: flex; flex-wrap: wrap; gap: 7px; }.filters button { padding: 7px 11px; border: 1px solid transparent; background: transparent; color: #69746c; font: 11px 'DM Sans', sans-serif; cursor: pointer; }.filters button:hover, .filters button.chosen { border-color: #b9c9b8; background: #e7ebe4; color: #315c43; }.count { margin-left: auto; }.project-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 38px 26px; }
  @media (max-width: 650px) { .page-intro { padding: 55px 0 35px; }.filter-bar { align-items: flex-start; flex-wrap: wrap; gap: 12px; }.filters { order: 3; width: 100%; }.count { margin-left: auto; }.project-grid { grid-template-columns: 1fr; } }
</style>
