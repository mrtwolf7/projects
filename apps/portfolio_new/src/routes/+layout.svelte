<script lang="ts">
  import favicon from '$lib/assets/favicon.svg';
  import { page } from '$app/state';
  let { children } = $props();

  const navigation = [
    { label: 'Projects', href: '/projects' },
    { label: 'In progress', href: '/lab' },
    { label: 'Questions', href: '/questions' },
    { label: 'About', href: '/about' }
  ];
</script>

<svelte:head>
  <title>Tiziano Lupo — Data, questions & experiments</title>
  <meta name="description" content="Independent data projects, investigations and questions by Tiziano Lupo." />
  <link rel="icon" href={favicon} />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="anonymous" />
  <link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap" rel="stylesheet" />
</svelte:head>

<div class="site-shell">
  <header class="site-header">
    <a class="wordmark" href="/" aria-label="Tiziano Lupo home">TL<span>.</span></a>
    <nav aria-label="Main navigation">
      {#each navigation as item}
        <a class:active={page.url.pathname === item.href || (item.href === '/projects' && page.url.pathname.startsWith('/projects/'))} href={item.href}>{item.label}</a>
      {/each}
    </nav>
    <a class="header-link" href="https://github.com/mrtwolf7/projects" target="_blank" rel="noreferrer">GitHub <span>↗</span></a>
  </header>

  <main>{@render children()}</main>

  <footer class="site-footer">
    <a class="footer-mark" href="/">Tiziano Lupo<span>.</span></a>
    <p>A small space for questions, experiments and things learned along the way.</p>
    <div class="footer-links">
      <a href="https://github.com/mrtwolf7/projects" target="_blank" rel="noreferrer">GitHub ↗</a>
      <a href="/about">About</a>
    </div>
    <small>© {new Date().getFullYear()} · Made with curiosity.</small>
  </footer>
</div>

<style>
  :global(*) { box-sizing: border-box; }
  :global(html) { background: #f5f3ee; scroll-behavior: smooth; }
  :global(body) { margin: 0; color: #202723; background: #f5f3ee; font-family: 'DM Sans', sans-serif; -webkit-font-smoothing: antialiased; }
  :global(a) { color: inherit; }
  :global(::selection) { color: #fff; background: #527b64; }
  .site-shell { width: min(1160px, calc(100% - 64px)); margin: 0 auto; }
  .site-header { min-height: 88px; display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid #d9dcd4; gap: 28px; }
  .wordmark { font-family: 'Playfair Display', serif; font-size: 29px; font-weight: 700; text-decoration: none; letter-spacing: -1.5px; }
  .wordmark span, .footer-mark span { color: #64866c; }
  nav { display: flex; align-items: center; gap: clamp(18px, 3vw, 38px); }
  nav a, .header-link { color: #626d65; text-decoration: none; font-size: 13px; transition: color .2s ease; }
  nav a:hover, nav a.active, .header-link:hover { color: #315c43; }
  nav a.active { position: relative; }
  nav a.active::after { content: ''; position: absolute; height: 2px; background: #64866c; left: 0; right: 0; bottom: -34px; }
  .header-link { font-family: 'DM Mono', monospace; font-size: 11px; }
  .header-link span { color: #64866c; }
  main { min-height: 55vh; }
  .site-footer { margin-top: 110px; padding: 30px 0 25px; border-top: 1px solid #d9dcd4; display: grid; grid-template-columns: 1fr 2fr auto; align-items: center; gap: 16px; }
  .footer-mark { font-family: 'Playfair Display', serif; font-size: 18px; font-weight: 600; text-decoration: none; }
  .site-footer p { color: #7a827b; font-size: 12px; margin: 0; }
  .footer-links { display: flex; gap: 20px; }
  .footer-links a { color: #68736b; text-decoration: none; font-size: 11px; }
  .site-footer small { grid-column: 1 / -1; color: #9a9f99; font: 10px 'DM Mono', monospace; }
  @media (max-width: 700px) {
    .site-shell { width: min(100% - 36px, 560px); }
    .site-header { min-height: 76px; flex-wrap: wrap; gap: 12px; padding: 15px 0; }
    nav { order: 3; width: 100%; justify-content: space-between; gap: 10px; }
    nav a.active::after { bottom: -9px; }
    .site-footer { margin-top: 70px; grid-template-columns: 1fr auto; }
    .site-footer p { grid-column: 1 / -1; grid-row: 2; }
    .footer-links { grid-column: 2; grid-row: 1; }
  }
</style>
