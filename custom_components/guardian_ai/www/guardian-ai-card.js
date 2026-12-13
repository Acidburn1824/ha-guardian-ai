class GuardianAICard extends HTMLElement {
  setConfig(config) { this.config = config; if (!this.shadowRoot) this.attachShadow({mode:'open'}); this.render(); }
  set hass(hass) {
    this._hass = hass;
    const relevant = Object.values(hass.states).filter(s=>s.attributes.guardian_role).map(s=>[s.entity_id,s.state,s.attributes]);
    const signature = JSON.stringify([hass.language,relevant]);
    if (signature !== this._signature) { this._signature = signature; this.render(); }
  }
  async runAction(role, entity) {
    if (!entity || this._busy) return;
    this._busy = role;
    this._feedback = null;
    this.render();
    try {
      await this._hass.callService('button','press',{entity_id:entity.entity_id});
      this._feedback = {role, ok:true};
    } catch (error) {
      this._feedback = {role, ok:false};
      console.error('Guardian AI',error);
    } finally {
      this._busy = null;
      this.render();
    }
  }
  getCardSize() { return 5; }
  static getStubConfig() { return {}; }
  render() {
    if (!this._hass || !this.shadowRoot) return;
    const h = this._hass, fr = (h.language || '').startsWith('fr');
    const tr = (a,b) => fr ? a : b;
    const find = role => h.states[this.config?.[role]] || Object.values(h.states).find(s=>s.attributes.guardian_role===role);
    const roles = ['overview','warnings','information','pending','unobserved','history'];
    const labels = [tr('Entités observées','Observed entities'),tr('Alertes','Warnings'),tr('Informations','Information'),tr('En attente','Pending'),tr('Non observés','Unobserved'),tr('Historique','History')];
    const esc = v => String(v ?? '').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
    const items = (find('warnings')?.attributes.incidents || []).slice(0,20);
    const infos = (find('information')?.attributes.incidents || []).slice(0,20);
    const brain = find('brain')?.attributes;
    const uncertain = (find('unobserved')?.attributes.incidents || []).slice(0,20);
    const rawHealth = find('health')?.state;
    const score = rawHealth != null && rawHealth !== '' && Number.isFinite(Number(rawHealth)) ? Math.max(0,Math.min(100,Number(rawHealth))) : null;
    const ringColor = score >= 98 ? '#22a684' : score >= 90 ? '#e99a22' : '#d9534f';
    const gauge = score === null ? '' : '<div class="health"><small>'+tr('Santé des entités observées','Observed entity health')+'</small><svg class="ring" viewBox="0 0 200 200" role="img" aria-label="'+esc(tr('Score de santé','Health score')+' '+score+' %')+'"><circle cx="100" cy="100" r="82" fill="none" stroke="var(--divider-color)" stroke-width="12"/><circle class="progress" cx="100" cy="100" r="82" fill="none" stroke="'+ringColor+'" stroke-width="12" stroke-linecap="round" pathLength="100" stroke-dasharray="'+score+' 100" transform="rotate(-90 100 100)"/><text x="100" y="99" text-anchor="middle" fill="currentColor" font-size="35" font-weight="700">'+esc(score.toLocaleString(h.language))+' %</text><text x="100" y="122" text-anchor="middle" fill="'+ringColor+'" font-size="12">'+tr('SANTÉ','HEALTH')+'</text></svg><small>'+tr('Hors incidents non observés ; contrôles en attente déduits.','Excludes unobserved incidents; pending checks deducted.')+'</small></div>';
    const feedback = this._feedback ? '<p class="feedback '+(this._feedback.ok?'ok':'warn')+'" role="status">'+(this._feedback.ok ? tr('Action terminée.','Action completed.') : tr('Échec de l’action. Vérifiez les journaux.','Action failed. Check logs.'))+'</p>' : '';
    const actionLabel = (role, idle, busy) => this._busy===role ? '<span class="spinner" aria-hidden="true"></span>'+busy : idle;
    const archived = (find('history')?.attributes.incidents || []).slice(0,10);
    const opened = Array.from(this.shadowRoot.querySelectorAll('details')).map(d=>d.open);
    const last = find('overview')?.attributes.last_scan;
    const healthy = find('warnings')?.state === '0' && find('pending')?.state === '0' && (!find('unobserved') || find('unobserved').state === '0');
    const kinds = {missing_entity:tr('Entité manquante','Missing entity'),resource_high:tr('Charge élevée','High utilization'),unusual_reading:tr('Mesure inhabituelle','Unusual reading'),exclusive_overlap:tr('Activation simultanée','Simultaneous activation'),unavailable:tr('Indisponible','Unavailable'),low_battery:tr('Batterie faible','Low battery'),silent_sensor:tr('Capteur silencieux','Silent sensor'),unknown_sensor:tr('État inconnu','Unknown state'),idle_automation:tr('Automatisation inactive récemment','Automation recently idle'),disabled_automation:tr('Automatisation désactivée','Disabled automation')};
    const tips = {unavailable:tr('Vérifier la connexion, l’alimentation et les journaux.','Check connectivity, power and logs.'),low_battery:tr('Vérifier ou remplacer la pile.','Check or replace the battery.'),silent_sensor:tr('Vérifier la fréquence de transmission.','Check reporting frequency.'),unknown_sensor:tr('Vérifier la source du capteur.','Check sensor source.'),idle_automation:tr('Vérifier les déclencheurs et traces. Une inactivité ne prouve pas une panne.','Check triggers and traces. Inactivity is not proof of failure.'),disabled_automation:tr('Vérifier si la désactivation est volontaire.','Check if intentionally disabled.')};
    this.shadowRoot.innerHTML = '<style>ha-card{padding:18px;overflow:hidden}.health{margin-top:16px;padding:12px;border:1px solid var(--divider-color);border-radius:12px}.health{text-align:center}.ring{display:block;width:min(100%,190px);margin:6px auto}.progress{animation:guardian-ring .65s ease-out}@keyframes guardian-ring{from{stroke-dasharray:0 100}}.spinner{display:inline-block;width:12px;height:12px;margin-right:8px;border:2px solid currentColor;border-right-color:transparent;border-radius:50%;vertical-align:middle;animation:guardian-spin .7s linear infinite}@keyframes guardian-spin{to{transform:rotate(360deg)}}@media(prefers-reduced-motion:reduce){.progress,.spinner{animation:none}}.feedback{font-size:13px;margin:8px 0}.status{border-radius:12px;padding:12px;margin-top:12px;background:var(--secondary-background-color)}.ok{color:var(--success-color,#22a684)}.tile:first-child{grid-column:1/-1;background:linear-gradient(120deg,rgba(0,170,170,.13),transparent)}.tile:hover{border-color:var(--primary-color)}button+button{margin-top:8px}summary{cursor:pointer;font-weight:600}.head{display:flex;align-items:center;gap:12px}.head img{width:64px;height:64px;object-fit:contain;border-radius:12px}h2{font-size:20px;margin:0}small{color:var(--secondary-text-color)}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:16px 0}.tile{border:1px solid var(--divider-color);border-radius:12px;padding:12px}.num{font-size:26px;font-weight:600}.warn{color:var(--warning-color,#e99a22)}button{width:100%;padding:12px;border:0;border-radius:10px;background:var(--primary-color);color:var(--text-primary-color);cursor:pointer}button:disabled{opacity:.5}li{overflow-wrap:anywhere;margin:8px 0}details{margin:12px 0}</style><ha-card><div class="head"><img src="/guardian_ai/logo.png" alt="Guardian AI"><div><h2>Guardian AI</h2><small>'+tr('Supervision locale','Local monitoring')+'</small></div></div><div class="status"><strong class="'+(healthy?'ok':'warn')+'">'+(healthy?tr('Aucune alerte active','No active warnings'):tr('Contrôles à consulter','Review checks'))+'</strong><br><small>'+tr('Dernier diagnostic : ','Last scan: ')+esc(last?new Date(last).toLocaleString(h.language):'—')+'</small></div>'+gauge+'<div class="grid">'+roles.map((r,i)=>'<div class="tile"><small>'+labels[i]+'</small><div class="num '+(r==='warnings'&&Number(find(r)?.state)>0?'warn':'')+'">'+esc(find(r)?.state ?? '—')+'</div></div>').join('')+'</div><details><summary>'+tr('Alertes actives','Active warnings')+'</summary><ul>'+items.map(x=>'<li>'+esc(x.entity)+' — '+esc(kinds[x.type]||x.type)+ (x.observation==='not_observed'?' — '+tr('non observé','not observed'):'')+'<br><small>'+esc(tips[x.type]||x.recommendation)+'</small></li>').join('')+'</ul></details><details><summary>'+tr('Informations','Information')+'</summary><ul>'+infos.map(x=>'<li>'+esc(x.entity)+' — '+esc(kinds[x.type]||x.type)+'<br><small>'+esc(tips[x.type]||x.recommendation)+'</small></li>').join('')+'</ul></details><details><summary>'+tr('Non observés (état à confirmer)','Unobserved (status unverified)')+'</summary><ul>'+uncertain.map(x=>'<li>'+esc(x.entity)+' — '+esc(kinds[x.type]||x.type)+'</li>').join('')+'</ul></details><details><summary>'+tr('Incidents clôturés','Closed incidents')+'</summary><ul>'+archived.map(x=>'<li>'+esc(x.entity)+' — '+esc(x.closure_reason)+' — '+esc(x.closed_at)+'</li>').join('')+'</ul></details><button id="scan" '+(!find('scan')||this._busy?'disabled':'')+'>'+actionLabel('scan',tr('Lancer un diagnostic','Run diagnostic'),tr('Diagnostic en cours…','Running diagnostic…'))+'</button><p><small>'+esc(brain?.analysis || tr('Aucune analyse IA','No AI analysis'))+'</small></p><button id="analyze" '+(!brain?.enabled||!find('analyze')||this._busy?'disabled':'')+'>'+actionLabel('analyze',tr('Analyser avec IA','Analyze with AI'),tr('Analyse IA en cours…','AI analysis in progress…'))+'</button>'+feedback+'</ha-card>';
    this.shadowRoot.querySelectorAll('details').forEach((d,i)=>{d.open=!!opened[i];});
    this.shadowRoot.getElementById('analyze').onclick=()=>this.runAction('analyze',find('analyze'));
    this.shadowRoot.getElementById('scan').onclick=()=>this.runAction('scan',find('scan'));
  }
}
if(!customElements.get('guardian-ai-card')) customElements.define('guardian-ai-card',GuardianAICard);
window.customCards=window.customCards||[];
if(!window.customCards.some(c=>c.type==='guardian-ai-card'))window.customCards.push({type:'guardian-ai-card',name:'Guardian AI',description:'Local health monitoring'});
