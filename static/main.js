// static/main.js
(() => {
  const fileInput = document.getElementById('fileInput');
  const pickFile = document.getElementById('pickFile');
  const drop = document.getElementById('drop');
  const fileName = document.getElementById('fileName');
  const textInput = document.getElementById('textInput');
  const analyzeBtn = document.getElementById('analyzeBtn');
  const resetBtn = document.getElementById('resetBtn');
  const clearText = document.getElementById('clearText');

  const plagPct = document.getElementById('plagPct');
  const plagBar = document.getElementById('plagBar');
  const aiPct = document.getElementById('aiPct');
  const aiBar = document.getElementById('aiBar');
  const details = document.getElementById('details');

  // pick file button
  pickFile.addEventListener('click', () => fileInput.click());
  fileInput.addEventListener('change', (e) => {
    const f = e.target.files[0];
    fileName.innerText = f ? f.name : 'Aucun fichier sélectionné';
  });

  // drag & drop
  ['dragenter','dragover'].forEach(ev => drop.addEventListener(ev, e => { e.preventDefault(); drop.classList.add('drag'); }));
  ['dragleave','drop'].forEach(ev => drop.addEventListener(ev, e => { e.preventDefault(); drop.classList.remove('drag'); }));
  drop.addEventListener('drop', e => {
    e.preventDefault();
    const f = e.dataTransfer.files[0];
    if (f && f.type === 'application/pdf') {
      fileInput.files = (new DataTransfer()).files; // create empty
      const dt = new DataTransfer();
      dt.items.add(f);
      fileInput.files = dt.files;
      fileName.innerText = f.name;
    } else {
      alert('Veuillez déposer un fichier PDF.');
    }
  });

  clearText.addEventListener('click', () => { textInput.value = ''; });

  resetBtn.addEventListener('click', () => {
    fileInput.value = '';
    fileName.innerText = 'Aucun fichier sélectionné';
    textInput.value = '';
    setResultEmpty();
  });

  // helper to set empty
  function setResultEmpty(){
    plagPct.innerText = '—'; plagBar.style.width = '0%';
    aiPct.innerText = '—'; aiBar.style.width = '0%';
    details.innerText = 'Aucun résultat.';
  }
  setResultEmpty();

  // Analyze
  analyzeBtn.addEventListener('click', async () => {
    analyzeBtn.disabled = true;
    analyzeBtn.innerText = 'Analyse en cours...';

    const fd = new FormData();
    if (fileInput.files[0]) fd.append('file', fileInput.files[0]);
    fd.append('text', textInput.value || '');

    try {
      const resp = await fetch('/analyze', { method: 'POST', body: fd });
      if (!resp.ok) throw new Error('erreur serveur');
      const data = await resp.json();

      // expected: {plagiarism_rate:float, ai_prob:float, reason:string}
      const p = Math.round((data.plagiarism_rate || 0) * 100);
      const a = Math.round((data.ai_prob || 0) * 100);

      plagPct.innerText = `${p}%`;
      plagBar.style.width = `${p}%`;

      aiPct.innerText = `${a}%`;
      aiBar.style.width = `${a}%`;

      details.innerText = data.reason ? data.reason : (data.details || 'Analyse terminée.');

    } catch (err) {
      details.innerText = 'Erreur: ' + (err.message || err);
      setResultEmpty();
    } finally {
      analyzeBtn.disabled = false;
      analyzeBtn.innerText = 'Analyser';
    }
  });
})();
