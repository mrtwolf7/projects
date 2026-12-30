
<script lang="ts">
  import type { Project } from '$lib/data/projects';

  let { project }: { project: Project } = $props();
</script>

<a class="project-card" href={`/projects/${project.slug}`}>
  <div class={`artwork ${project.accent} ${project.image ? 'has-image' : ''}`} aria-hidden="true">
    {#if project.image}
      <img src={project.image} alt="" />
    {:else}
      <span class="art-index">PROJECT / {project.visual}</span>
      <span class="art-symbol">
        {#if project.accent === 'blue'}◌
        {:else if project.accent === 'green'}⌁
        {:else if project.accent === 'orange'}◒
        {:else if project.accent === 'purple'}◎
        {:else if project.accent === 'red'}╱
        {:else if project.accent === 'gold'}✳
        {:else}∿{/if}
      </span>
      <span class="art-caption">{project.category}</span>
    {/if}
  </div>

  <div class="card-copy">
    <div class="card-meta">
      <span>{project.category}</span>
      <span>{project.year}</span>
    </div>
    <h3>{project.title}</h3>
    <p>{project.description}</p>
    <span class="card-link">Explore project <span>↗</span></span>
  </div>
</a>

<style>
  .project-card {
    display: block;
    text-decoration: none;
    min-width: 0;
  }

  .artwork {
    aspect-ratio: 1.55;
    position: relative;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #dce5dd;
    transition: transform .35s ease;
  }

  .project-card:hover .artwork {
    transform: translateY(-3px);
  }

  .artwork::before,
  .artwork::after {
    content: '';
    position: absolute;
    border: 1px solid currentColor;
    border-radius: 50%;
    width: 65%;
    aspect-ratio: 1;
    opacity: .28;
    transform: rotate(-24deg) scaleY(.48);
  }

  .artwork::after {
    width: 43%;
    transform: rotate(34deg) scaleY(.55);
  }

  .artwork.has-image::before,
  .artwork.has-image::after {
    display: none;
  }

  .artwork img {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
  }

  .art-index,
  .art-caption {
    position: absolute;
    z-index: 1;
    font: 9px 'DM Mono', monospace;
    letter-spacing: .08em;
    text-transform: uppercase;
  }

  .art-index {
    top: 16px;
    left: 17px;
  }

  .art-caption {
    bottom: 15px;
    right: 17px;
  }

  .art-symbol {
    font-family: 'Playfair Display', serif;
    font-size: clamp(76px, 10vw, 130px);
    line-height: 1;
    opacity: .72;
  }

  .blue { background: #dce5e8; color: #496b7a; }
  .green { background: #dce5da; color: #55745b; }
  .orange { background: #eee2d3; color: #a06d42; }
  .purple { background: #e4dfeb; color: #78648e; }
  .red { background: #eaded9; color: #9b6254; }
  .gold { background: #eee8d4; color: #8d7940; }
  .pink { background: #eadfe3; color: #946b7b; }

  .card-copy {
    padding: 17px 1px 0;
  }

  .card-meta {
    display: flex;
    justify-content: space-between;
    gap: 10px;
    color: #849087;
    font: 9px 'DM Mono', monospace;
    text-transform: uppercase;
    letter-spacing: .04em;
  }

  h3 {
    margin: 10px 0 7px;
    font: 600 23px 'Playfair Display', serif;
    letter-spacing: -.35px;
  }

  p {
    min-height: 42px;
    margin: 0;
    color: #6d776f;
    font-size: 13px;
    line-height: 1.65;
  }

  .card-link {
    display: inline-block;
    margin-top: 15px;
    color: #41694e;
    font: 10px 'DM Mono', monospace;
    text-transform: uppercase;
    letter-spacing: .04em;
  }

  .card-link span {
    margin-left: 5px;
    transition: margin .2s ease;
  }

  .project-card:hover .card-link span {
    margin-left: 10px;
  }
</style>
