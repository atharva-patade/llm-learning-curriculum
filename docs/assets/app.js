(function(){
  const $ = (s, el=document) => el.querySelector(s);
  const app = $('#app');
  const LS_KEY = 'llm-curriculum-progress-v1';
  const NOTES_KEY = 'llm-curriculum-notes-v1';
  let CUR = null, PAPERS = null;
  let progress = load(LS_KEY, {});
  let notes = load(NOTES_KEY, {});

  function load(key, fallback){ try { return JSON.parse(localStorage.getItem(key)) || fallback; } catch(e){ return fallback; } }
  function save(){ localStorage.setItem(LS_KEY, JSON.stringify(progress)); localStorage.setItem(NOTES_KEY, JSON.stringify(notes)); updateProgress(); }
  function toast(msg){ const t = $('#toast'); t.textContent = msg; t.classList.add('show'); setTimeout(()=>t.classList.remove('show'), 1600); }
  function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
  function isDone(id){ return !!progress[id]; }
  function toggle(id){ progress[id] = !progress[id]; if(!progress[id]) delete progress[id]; save(); }

  function counts(){
    let total = 0, done = 0;
    CUR.modules.forEach(m => {
      m.lessons.forEach(l => {
        total += 1; if (isDone(l.id)) done += 1;
        l.exercises.forEach((_, i) => { total += 1; if (isDone(l.id + ':ex:' + i)) done += 1; });
      });
      total += 1; if (isDone('cp:' + m.id)) done += 1;
      m.checkpoint.tasks.forEach((_, i) => { total += 1; if (isDone('cp:' + m.id + ':task:' + i)) done += 1; });
    });
    return {total, done};
  }

  function moduleProgress(m){
    let total = 0, done = 0;
    m.lessons.forEach(l => {
      total += 1; if (isDone(l.id)) done += 1;
      l.exercises.forEach((_, i) => { total += 1; if (isDone(l.id + ':ex:' + i)) done += 1; });
    });
    total += 1; if (isDone('cp:' + m.id)) done += 1;
    m.checkpoint.tasks.forEach((_, i) => { total += 1; if (isDone('cp:' + m.id + ':task:' + i)) done += 1; });
    return total ? Math.round(done / total * 100) : 0;
  }

  function updateProgress(){
    if(!CUR) return;
    const {total, done} = counts();
    const pct = total ? Math.round(done / total * 100) : 0;
    $('#progress-fill').style.width = pct + '%';
    $('#progress-label').textContent = pct + '%';
  }

  function home(){
    const {total, done} = counts();
    const totalLessons = CUR.modules.reduce((a,m)=>a+m.lessons.length,0);
    app.innerHTML = `
      <section class="hero">
        <h1>${esc(CUR.meta.title)}</h1>
        <p class="muted">${esc(CUR.meta.subtitle)}</p>
        <div class="stats">
          <div class="stat"><b>${CUR.modules.length}</b><span>modules</span></div>
          <div class="stat"><b>${totalLessons}</b><span>lessons</span></div>
          <div class="stat"><b>${CUR.meta.estimatedWeeks}</b><span>weeks</span></div>
          <div class="stat"><b>~${CUR.meta.estimatedHours}h</b><span>effort</span></div>
          <div class="stat"><b>${done}/${total}</b><span>items done</span></div>
        </div>
        <div class="toolbar">
          <button class="btn primary" onclick="location.hash='#/papers'">Browse papers</button>
          <button class="btn" onclick="location.hash='#/resources'">Visual guides & tools</button>
          <button class="btn" id="export-btn">Export progress</button>
          <button class="btn danger" id="reset-btn">Reset progress</button>
        </div>
      </section>
      <h2>Learning path</h2>
      <div class="roadmap">
        ${CUR.modules.map(m => `<a href="#/module/${m.id}" class="roadmap-step" style="border-color:${m.color}"><span class="num" style="background:${m.color}">${m.number}</span><span class="lbl">${esc(m.title.split(':')[0])}</span></a>`).join('<span class="arrow">→</span>')}
      </div>
      <h2>Modules</h2>
      <div class="module-grid">
        ${CUR.modules.map(m => `
          <a class="card" href="#/module/${m.id}" style="color:inherit;text-decoration:none">
            <div class="bar" style="background:${m.color}"></div>
            <div class="icon">${m.icon}</div>
            <h3>${m.number}. ${esc(m.title)}</h3>
            <p>${esc(m.tagline)}</p>
            <div class="meta"><span class="pill">${esc(m.weeks)}</span><span>${m.lessons.length} lessons · ${moduleProgress(m)}%</span></div>
          </a>`).join('')}
      </div>
      <footer>Built from <a href="https://magazine.sebastianraschka.com/" target="_blank" rel="noopener">Ahead of AI</a>, <a href="https://newsletter.maartengrootendorst.com/" target="_blank" rel="noopener">A Visual Guide series</a>, and the cited papers. Progress is stored locally in this browser.</footer>`;
    const eb = $('#export-btn');
    if (eb) eb.onclick = exportProgress;
    const rb = $('#reset-btn');
    if (rb) rb.onclick = () => { if(confirm('Reset all progress and notes?')){ progress = {}; notes = {}; save(); render(); } };
  }

  function exportProgress(){
    const blob = new Blob([JSON.stringify({progress, notes, exportedAt:new Date().toISOString()}, null, 2)], {type:'application/json'});
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'llm-curriculum-progress.json';
    a.click();
    URL.revokeObjectURL(a.href);
    toast('Progress exported');
  }

  function moduleView(id){
    const m = CUR.modules.find(x => x.id === id);
    if(!m){ app.innerHTML = '<h1>Not found</h1>'; return; }
    const pct = moduleProgress(m);
    app.innerHTML = `
      <div class="breadcrumb"><a href="#/">Curriculum</a> / Module ${m.number}</div>
      <div class="hero" style="border-left:6px solid ${m.color}">
        <h1>${m.icon} ${esc(m.title)}</h1>
        <p class="muted">${esc(m.tagline)}</p>
        <div class="toolbar">
          <span class="pill">${esc(m.weeks)}</span>
          <span class="pill">${m.lessons.length} lessons</span>
          <span class="pill">${pct}% complete</span>
          <button class="btn" id="notes-btn">Open module notes</button>
        </div>
        <h3>Goals</h3>
        <ul>${m.goals.map(g => `<li>${esc(g)}</li>`).join('')}</ul>
      </div>
      ${m.lessons.map((l, li) => lessonHTML(l, li)).join('')}
      ${checkpointHTML(m)}
      <div class="toolbar"><a class="btn" href="#/">← Back to curriculum</a></div>`;
    bindChecks();
    const nb = app.querySelector('#notes-btn');
    if (nb) nb.onclick = () => noteDialog(m.id, `${m.title} — module notes`);
  }

  function lessonHTML(l, li){
    return `<details class="lesson" ${li === 0 ? 'open' : ''}>
      <summary>
        <span class="check ${isDone(l.id) ? 'done' : ''}" data-id="${l.id}">${isDone(l.id) ? '✓' : ''}</span>
        <span class="t">${esc(l.title)}</span>
        <span class="hours">${l.estHours}h</span>
      </summary>
      <div class="body">
        <p>${esc(l.summary)}</p>
        <h3>Sources</h3>
        <ul class="sources">
          ${l.sources.map(s => `<li><span class="kind">${esc(s.kind || 'link')}</span><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>${s.note ? ` — <span class="muted">${esc(s.note)}</span>` : ''}</li>`).join('')}
        </ul>
        <h3>Exercises</h3>
        <ul class="ex">
          ${l.exercises.map((e, i) => { const eid = l.id + ':ex:' + i; return `<li><span class="check ${isDone(eid) ? 'done' : ''}" data-id="${eid}">${isDone(eid) ? '✓' : ''}</span><span>${esc(e)}</span></li>`; }).join('')}
        </ul>
        ${l.deliverable ? `<p><b>Deliverable:</b> ${esc(l.deliverable)}</p>` : ''}
        <button class="btn" data-note="${l.id}">Notes for this lesson</button>
      </div>
    </details>`;
  }

  function checkpointHTML(m){
    const cid = 'cp:' + m.id;
    return `<div class="cp">
      <h3>${isDone(cid) ? '✅' : '🎯'} ${esc(m.checkpoint.title)}</h3>
      <p>${esc(m.checkpoint.description)}</p>
      <ul class="ex">
        <li><span class="check ${isDone(cid) ? 'done' : ''}" data-id="${cid}">${isDone(cid) ? '✓' : ''}</span><b>Mark checkpoint complete</b></li>
        ${m.checkpoint.tasks.map((t, i) => { const id = cid + ':task:' + i; return `<li><span class="check ${isDone(id) ? 'done' : ''}" data-id="${id}">${isDone(id) ? '✓' : ''}</span><span>${esc(t)}</span></li>`; }).join('')}
      </ul>
    </div>`;
  }

  function bindChecks(){
    app.querySelectorAll('.check[data-id]').forEach(el => {
      el.onclick = (e) => { e.preventDefault(); e.stopPropagation(); const id = el.dataset.id; toggle(id);
        el.classList.toggle('done', isDone(id)); el.textContent = isDone(id) ? '✓' : ''; updateProgress(); };
    });
    app.querySelectorAll('[data-note]').forEach(b => b.onclick = () => noteDialog(b.dataset.note, 'Lesson notes'));
  }

  function noteDialog(id, title){
    const existing = notes[id] || '';
    const div = document.createElement('div');
    div.className = 'cp';
    div.innerHTML = `<h3>${esc(title)}</h3><textarea class="note-area">${esc(existing)}</textarea><div class="toolbar"><button class="btn primary">Save</button><button class="btn">Close</button></div>`;
    app.appendChild(div);
    const box = div.querySelector('textarea');
    const btns = div.querySelectorAll('button');
    box.focus();
    btns[0].onclick = () => { notes[id] = box.value; save(); toast('Note saved'); div.remove(); };
    btns[1].onclick = () => div.remove();
    div.scrollIntoView({behavior:'smooth', block:'nearest'});
  }

  function papersView(){
    const themes = [...new Set(PAPERS.papers.map(p => p.theme))].sort();
    app.innerHTML = `
      <h1>📄 Paper Library</h1>
      <p class="muted">Curated papers with verified arXiv IDs. ⭐ = must-know.</p>
      <div class="toolbar">
        <input class="input" id="q" placeholder="Search title, author, theme..." />
        <select class="input" id="theme"><option value="">All themes</option>${themes.map(t=>`<option>${t}</option>`).join('')}</select>
        <label class="muted"><input type="checkbox" id="must" /> must-know only</label>
      </div>
      <div id="paper-table"></div>`;
    const render = () => {
      const qEl = app.querySelector('#q'), thEl = app.querySelector('#theme'), mustEl = app.querySelector('#must'), tableEl = app.querySelector('#paper-table');
      if (!qEl || !tableEl) return;
      const q = qEl.value.toLowerCase();
      const th = thEl ? thEl.value : '';
      const must = mustEl ? mustEl.checked : false;
      const rows = PAPERS.papers.filter(p => (!th || p.theme === th) && (!must || p.mustKnow) &&
        (!q || (p.title + p.id + p.authors + p.why + p.theme).toLowerCase().includes(q)));
      tableEl.innerHTML = `<table class="table"><thead><tr><th>Theme</th><th>Paper</th><th>Year</th><th>arXiv</th><th>Why it matters</th></tr></thead><tbody>
        ${rows.map(p => `<tr><td><span class="pill">${esc(p.theme)}</span></td><td>${p.mustKnow?'<span class="star">⭐</span> ':''}${esc(p.title)}<br><span class="muted">${esc(p.authors)}</span></td><td>${p.year}</td><td><a href="https://arxiv.org/abs/${esc(p.id)}" target="_blank" rel="noopener">${esc(p.id)}</a></td><td>${esc(p.why)}</td></tr>`).join('')}
      </tbody></table>`;
    };
    render();
    const qEl = app.querySelector('#q'), thEl = app.querySelector('#theme'), mustEl = app.querySelector('#must');
    if (qEl) qEl.oninput = render;
    if (thEl) thEl.onchange = render;
    if (mustEl) mustEl.onchange = render;
  }

  function resourcesView(){
    const types = [...new Set(PAPERS.resources.map(r => r.type))].sort();
    app.innerHTML = `
      <h1>🧭 Visual Guides & Tools</h1>
      <p class="muted">High-quality visual explainers, courses, code repos, and trackers.</p>
      <div class="toolbar"><select class="input" id="rtype"><option value="">All types</option>${types.map(t=>`<option>${t}</option>`).join('')}</select></div>
      <div class="module-grid" id="res-grid"></div>`;
    const render = () => {
      const tEl = app.querySelector('#rtype'), grid = app.querySelector('#res-grid');
      if (!grid) return;
      const t = tEl ? tEl.value : '';
      const rows = PAPERS.resources.filter(r => !t || r.type === t);
      grid.innerHTML = rows.map(r => `<a class="card" href="${esc(r.url)}" target="_blank" rel="noopener" style="color:inherit;text-decoration:none"><span class="pill">${esc(r.type)}</span><h3>${esc(r.title)}</h3><p>${esc(r.why)}</p></a>`).join('');
    };
    render();
    const tEl = app.querySelector('#rtype');
    if (tEl) tEl.onchange = render;
  }

  function notesView(){
    const ids = Object.keys(notes).filter(k => notes[k] && notes[k].trim() && k !== '__scratch__');
    app.innerHTML = `
      <h1>📝 My Notes</h1>
      <p class="muted">Notes live in this browser. Export them from the home page.</p>
      <div class="cp">
        <textarea class="note-area" id="scratch" placeholder="Scratchpad / learning log...">${esc(notes['__scratch__'] || '')}</textarea>
        <div class="toolbar"><button class="btn primary" id="save-scratch">Save scratchpad</button></div>
      </div>
      <h2>Lesson notes (${ids.length})</h2>
      ${ids.map(id => `<div class="cp"><h3>${esc(findTitle(id))}</h3><textarea class="note-area" data-note-id="${esc(id)}">${esc(notes[id])}</textarea><div class="toolbar"><button class="btn" data-save-note="${esc(id)}">Save</button></div></div>`).join('') || '<p class="muted">No notes yet.</p>'}`;
    const sb = app.querySelector('#save-scratch');
    if (sb) sb.onclick = () => { const ta = app.querySelector('#scratch'); if (ta) { notes['__scratch__'] = ta.value; save(); toast('Scratchpad saved'); } };
    app.querySelectorAll('[data-save-note]').forEach(b => b.onclick = () => {
      const id = b.dataset.saveNote;
      const ta = app.querySelector('textarea[data-note-id="' + id + '"]');
      if (ta) { notes[id] = ta.value; save(); toast('Saved'); }
    });
  }

  function findTitle(id){
    for(const m of CUR.modules){ for(const l of m.lessons){ if(l.id===id) return l.title; } if(m.id===id) return m.title; }
    return id;
  }

  function aboutView(){
    app.innerHTML = `
      <h1>ℹ️ About this curriculum</h1>
      <div class="grid2">
        <div class="kpi"><h3>How it works</h3><p>Every module has lessons with primary sources, exercises, and a checkpoint project. Progress and notes live in your browser (localStorage) — nothing is sent anywhere.</p></div>
        <div class="kpi"><h3>How to use it</h3><p>${esc(CUR.meta.howToUse)}</p></div>
        <div class="kpi"><h3>Source of truth</h3><p>Edit <code>data/curriculum.json</code> or <code>data/papers.json</code>, then run <code>python scripts/build.py</code>. The markdown syllabus in <code>notes/</code> is regenerated too.</p></div>
        <div class="kpi"><h3>Sources</h3><p>${CUR.meta.primarySources.map(s => `<a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.name)}</a>`).join('<br>')}</p></div>
      </div>`;
  }

  function router(){
    const h = location.hash || '#/';
    document.querySelectorAll('nav a').forEach(a => {
      const href = a.getAttribute('href');
      a.classList.toggle('active', href === h || (h.startsWith('#/module') && href === '#/'));
    });
    const parts = h.replace(/^#\//, '').split('/');
    if (parts[0] === '' ) return home();
    if (parts[0] === 'module') return moduleView(parts[1]);
    if (parts[0] === 'papers') return papersView();
    if (parts[0] === 'resources') return resourcesView();
    if (parts[0] === 'notes') return notesView();
    if (parts[0] === 'about') return aboutView();
    home();
  }
  function render(){ router(); updateProgress(); }

  async function init(){
    try {
      const [c, p] = await Promise.all([
        fetch('assets/curriculum.json').then(r=>r.json()),
        fetch('assets/papers.json').then(r=>r.json())
      ]);
      CUR = c; PAPERS = p;
      updateProgress();
      window.addEventListener('hashchange', router);
      router();
    } catch (err) {
      app.innerHTML = '<h1>Failed to load curriculum data</h1><p class="muted">' + esc(String(err)) + '</p><p>Serve this folder over HTTP: <code>python -m http.server 8000 --directory docs</code></p>';
    }
  }
  init();
})();
