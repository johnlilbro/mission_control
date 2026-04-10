async function loadStatus() {
  const res = await fetch('/api/status');
  return await res.json();
}

function projectCard(project) {
  return `
    <div class="card">
      <div class="badge">${project.status}</div>
      <h3>${project.name}</h3>
      <p class="muted">${project.summary}</p>
      <ul>
        ${project.highlights.map(item => `<li>${item}</li>`).join('')}
      </ul>
    </div>
  `;
}

async function render() {
  const data = await loadStatus();
  document.getElementById('root').innerHTML = `
    <header class="header">
      <div>
        <div class="brand">MISSION CONTROL</div>
        <div class="tag">Tracking the systems, ideas, and experiments we are building</div>
      </div>
      <div class="badge">v1</div>
    </header>
    <main class="shell">
      <section class="panel">
        <h2>Projects</h2>
        <div class="grid">
          ${data.projects.map(projectCard).join('')}
        </div>
      </section>
      <section class="panel">
        <h2>Focus Areas</h2>
        <ul>
          ${data.focusAreas.map(item => `<li>${item}</li>`).join('')}
        </ul>
        <h2>Next Steps</h2>
        <ul>
          ${data.nextSteps.map(item => `<li>${item}</li>`).join('')}
        </ul>
      </section>
    </main>
  `;
}

render();
