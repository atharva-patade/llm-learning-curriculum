(function(){
  const root = document.getElementById('note-list');
  if(!root) return;
  const chipsEl = document.getElementById('track-filters');
  const updatedEl = document.getElementById('updated');
  let DATA = null, active = 'all';
  const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');

  async function load(){
    const res = await fetch('assets/posts.json');
    DATA = await res.json();
    if (updatedEl && DATA.meta && DATA.meta.updated) updatedEl.textContent = DATA.meta.updated;
    buildChips();
    render();
  }
  function buildChips(){
    const tracks = DATA.tracks;
    chipsEl.innerHTML = `<button class="chip active" data-track="all">All</button>` +
      tracks.map(t => `<button class="chip" data-track="${esc(t.id)}"><span class="dot" style="background:${esc(t.color)}"></span>${esc(t.label)}</button>`).join('');
    chipsEl.querySelectorAll('.chip').forEach(c => c.onclick = () => {
      active = c.dataset.track;
      chipsEl.querySelectorAll('.chip').forEach(x => x.classList.toggle('active', x === c));
      render();
    });
  }
  function render(){
    const posts = DATA.posts.filter(p => active === 'all' || p.track === active);
    if(!posts.length){ root.innerHTML = '<p class="empty">No notes in this track yet.</p>'; return; }
    root.innerHTML = posts.map(p => `<a class="note-card" href="posts/${esc(p.id)}.html"><span class="note-num">${String(p.number).padStart(2,'0')}</span><span class="note-main"><strong>${esc(p.title)}</strong><br><span class="muted">${esc(p.hook)}</span></span><span class="note-time">${p.minutes} min</span></a>`).join('');
  }
  load();
})();
