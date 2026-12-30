<script lang="ts">
  import ProjectCard from '$lib/components/ProjectCard.svelte';
  import { featuredProjects } from '$lib/data/projects';
  import { labProjects } from '$lib/data/lab';
  import { questions } from '$lib/data/questions';
  const active = labProjects[0];
</script>

<svelte:head>
  <title>Tiziano Lupo — Curiosity, explored through data</title>
</svelte:head>

<section class="hero">
  <div class="hero-copy">
    <p class="eyebrow"><span class="eyebrow-line"></span> INDEPENDENT DATA PROJECTS · LONDON</p>
    <h1>Curiosity,<br /><em>explored</em> through data.</h1>
    <p class="intro">A space for investigating the world, finding patterns and making sense of interesting questions — one experiment at a time.</p>
    <div class="hero-actions"><a class="primary-link" href="/projects">Explore the projects <span>↗</span></a><a class="quiet-link" href="/about">A little about me</a></div>
  </div>
  <div class="hero-art" aria-label="Abstract topographic data-inspired illustration">
    <div class="art-label top">FIELD NOTES / 001</div>
    <div class="orbit orbit-one"></div><div class="orbit orbit-two"></div><div class="orbit orbit-three"></div>
    <div class="art-cross cross-one">+</div><div class="art-cross cross-two">+</div>
    <div class="art-coordinate">51°30'26.4"N<br />00°07'39.0"W</div>
    <div class="art-label bottom">OBSERVE · QUESTION · EXPLORE</div>
  </div>
</section>

<section class="section-block featured-section">
  <div class="section-heading"><div><p class="eyebrow">01 / SELECTED WORK</p><h2>Projects <span>with a point of view.</span></h2></div><a class="section-link" href="/projects">All projects <span>↗</span></a></div>
  <div class="project-grid">{#each featuredProjects as project}<ProjectCard {project} />{/each}</div>
</section>

<section class="lab-preview">
  <div class="lab-intro"><p class="eyebrow">02 / CURRENTLY INVESTIGATING</p><h2>The lab<br /><em>is never closed.</em></h2><p>Some projects are still taking shape. Follow the questions, experiments and small discoveries along the way.</p><a class="section-link" href="/lab">Inside the lab <span>↗</span></a></div>
  <a class="lab-feature" href="/lab">
    <div class="lab-topline"><span>ACTIVE INVESTIGATION</span><span>01 / {labProjects.length.toString().padStart(2, '0')}</span></div>
    <div class="lab-number">01</div>
    <div class="lab-feature-copy"><p>{active.category}</p><h3>{active.title}</h3><span>{active.focus}</span></div>
    <div class="lab-bottom"><span>LAST UPDATED · {active.updated}</span><span>READ PROGRESS NOTES ↗</span></div>
  </a>
</section>

<section class="questions-preview">
  <div class="section-heading"><div><p class="eyebrow">03 / QUESTIONS</p><h2>Things worth <em>figuring out.</em></h2></div><a class="section-link" href="/questions">All questions <span>↗</span></a></div>
  <p class="questions-lead">Not every interesting question needs to become a project. Some are worth keeping around until the right idea or dataset comes along.</p>
  <div class="question-list">
    {#each questions.slice(0, 3) as question, i}
      <a href="/questions" class="question-row"><span class="question-index">0{i + 1}</span><span class="question-title">{question.title}</span><span class="question-category">{question.category}</span><span class="question-arrow">↗</span></a>
    {/each}
  </div>
</section>

<style>
  .hero { display: grid; grid-template-columns: 1.05fr .95fr; gap: 55px; align-items: center; padding: 82px 0 105px; }
  .eyebrow { margin: 0; color: #66816c; font: 10px 'DM Mono', monospace; letter-spacing: .11em; text-transform: uppercase; }
  .eyebrow-line { display: inline-block; width: 25px; height: 1px; margin: 0 9px 3px 0; background: #66816c; }
  h1 { margin: 27px 0 22px; font: 600 clamp(52px, 6.3vw, 78px)/1.08 'Playfair Display', serif; letter-spacing: -2.8px; }
  h1 em, h2 em { color: #64866c; font-weight: 500; }
  .intro { max-width: 440px; margin: 0; color: #6c776e; font-size: 16px; line-height: 1.8; }
  .hero-actions { display: flex; align-items: center; gap: 27px; margin-top: 34px; }
  .primary-link { display: inline-block; padding: 14px 18px; background: #315c43; color: #fff; text-decoration: none; font-size: 12px; transition: background .2s ease; }
  .primary-link:hover { background: #234a34; }
  .primary-link span { margin-left: 15px; }
  .quiet-link { color: #68736b; font-size: 12px; text-decoration: none; }
  .hero-art { min-height: 390px; position: relative; overflow: hidden; background: #e4e9e0; color: #54765d; }
  .hero-art::before { content: ''; position: absolute; inset: 0; opacity: .36; background-image: linear-gradient(rgba(80,112,87,.13) 1px, transparent 1px), linear-gradient(90deg, rgba(80,112,87,.13) 1px, transparent 1px); background-size: 34px 34px; }
  .orbit { position: absolute; top: 50%; left: 50%; border: 1px solid #739078; border-radius: 50%; transform: translate(-50%, -50%) rotate(-26deg) scaleY(.53); }
  .orbit-one { width: 83%; aspect-ratio: 1; }.orbit-two { width: 65%; aspect-ratio: 1; transform: translate(-50%, -50%) rotate(28deg) scaleY(.62); }.orbit-three { width: 43%; aspect-ratio: 1; transform: translate(-50%, -50%) rotate(5deg) scaleY(.7); }
  .art-label, .art-coordinate { position: absolute; z-index: 1; font: 9px 'DM Mono', monospace; letter-spacing: .08em; }
  .art-label.top { top: 20px; left: 22px; }.art-label.bottom { right: 22px; bottom: 20px; }
  .art-coordinate { left: 22px; bottom: 20px; line-height: 1.7; opacity: .75; }
  .art-cross { position: absolute; font: 18px 'DM Mono', monospace; }.cross-one { top: 25%; right: 19%; }.cross-two { bottom: 28%; left: 23%; }
  .section-block { padding: 0 0 100px; }
  .section-heading { display: flex; align-items: end; justify-content: space-between; gap: 25px; margin-bottom: 30px; }
  h2 { margin: 12px 0 0; font: 500 clamp(34px, 4vw, 47px)/1.15 'Playfair Display', serif; letter-spacing: -1.1px; }
  h2 span { color: #929a92; }
  .section-link { flex-shrink: 0; color: #41694e; text-decoration: none; font: 10px 'DM Mono', monospace; text-transform: uppercase; letter-spacing: .04em; }
  .section-link span { margin-left: 7px; }
  .project-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 34px 26px; }
  .lab-preview { padding: 58px 0; border-top: 1px solid #d9dcd4; border-bottom: 1px solid #d9dcd4; display: grid; grid-template-columns: .72fr 1.28fr; gap: 65px; align-items: center; }
  .lab-intro h2 { margin: 18px 0; font-size: 48px; }.lab-intro > p:not(.eyebrow) { max-width: 300px; color: #778078; font-size: 13px; line-height: 1.8; margin: 0 0 23px; }
  .lab-feature { position: relative; display: flex; min-height: 280px; flex-direction: column; justify-content: space-between; padding: 23px 26px; background: #e5e9e1; color: #315c43; text-decoration: none; overflow: hidden; }
  .lab-feature::after { content: '⌁'; position: absolute; right: 5%; top: 12%; color: #b9c9b8; font: 180px 'Playfair Display', serif; line-height: 1; }
  .lab-topline, .lab-bottom { position: relative; z-index: 1; display: flex; justify-content: space-between; gap: 15px; font: 9px 'DM Mono', monospace; letter-spacing: .06em; }
  .lab-number { position: absolute; right: 27px; bottom: 40px; z-index: 1; color: #c2d0c1; font: 64px 'Playfair Display', serif; }
  .lab-feature-copy { position: relative; z-index: 1; max-width: 390px; padding: 30px 0; }.lab-feature-copy p { margin: 0 0 8px; color: #718a75; font: 9px 'DM Mono', monospace; text-transform: uppercase; }.lab-feature-copy h3 { margin: 0 0 10px; color: #253d2d; font: 500 29px 'Playfair Display', serif; }.lab-feature-copy span { color: #68796b; font-size: 12px; line-height: 1.6; }
  .questions-preview { padding: 100px 0 0; }.questions-lead { max-width: 500px; color: #788078; font-size: 13px; line-height: 1.8; margin: -10px 0 32px; }
  .question-list { border-top: 1px solid #d9dcd4; }.question-row { display: grid; grid-template-columns: 45px 1fr 190px 20px; align-items: center; gap: 15px; padding: 20px 4px; border-bottom: 1px solid #d9dcd4; text-decoration: none; transition: padding .2s ease; }.question-row:hover { padding-left: 10px; }.question-index, .question-category { color: #8a948b; font: 9px 'DM Mono', monospace; }.question-title { font: 500 18px 'Playfair Display', serif; }.question-arrow { color: #64866c; text-align: right; }
  @media (max-width: 760px) { .hero { grid-template-columns: 1fr; gap: 38px; padding: 65px 0 75px; }.hero-art { min-height: 300px; }.lab-preview { grid-template-columns: 1fr; gap: 30px; }.lab-intro h2 { font-size: 42px; }.section-block { padding-bottom: 75px; }.questions-preview { padding-top: 75px; } }
  @media (max-width: 520px) { h1 { font-size: 54px; }.project-grid { grid-template-columns: 1fr; gap: 35px; }.section-heading { align-items: start; flex-direction: column; }.question-row { grid-template-columns: 27px 1fr 20px; gap: 9px; }.question-category { display: none; }.question-title { font-size: 16px; }.lab-feature { padding: 18px; }.lab-bottom { font-size: 8px; } }
</style>
