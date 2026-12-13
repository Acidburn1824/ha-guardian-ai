class GuardianAICard extends HTMLElement {
  setConfig(config) { this.config = config; if (!this.shadowRoot) this.attachShadow({mode:'open'}); this.render(); }
  set hass(hass) { this._hass = hass; this.render(); }
  getCardSize() { return 5; }
  static getStubConfig() { return {}; }
  render() {
    if (!this._hass || !this.shadowRoot) return;
    const h = this._hass, fr = (h.language || '').startsWith('fr');
    const tr = (a,b) => fr ? a : b;
    const find = role => h.states[this.config?.[role]] || Object.values(h.states).find(s=>s.attributes.guardian_role===role);
    const roles = ['overview','warnings','information','pending','history'];
    const labels = [tr('Entités observées','Observed entities'),tr('Alertes','Warnings'),tr('Informations','Information'),tr('En attente','Pending'),tr('Historique','History')];
    const esc = v => String(v ?? '').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
    const items = (find('warnings')?.attributes.incidents || []).slice(0,20);
    const infos = (find('information')?.attributes.incidents || []).slice(0,20);
    const brain = find('brain')?.attributes;
    const archived = (find('history')?.attributes.incidents || []).slice(0,10);
    this.shadowRoot.innerHTML = '<style>ha-card{padding:18px}.head{display:flex;align-items:center;gap:12px}.head img{width:64px;height:64px;object-fit:contain;border-radius:12px}h2{font-size:20px;margin:0}small{color:var(--secondary-text-color)}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:16px 0}.tile{border:1px solid var(--divider-color);border-radius:12px;padding:12px}.num{font-size:26px;font-weight:600}.warn{color:var(--warning-color,#e99a22)}button{width:100%;padding:12px;border:0;border-radius:10px;background:var(--primary-color);color:var(--text-primary-color);cursor:pointer}button:disabled{opacity:.5}li{overflow-wrap:anywhere;margin:8px 0}details{margin:12px 0}</style><ha-card><div class="head"><img src="/guardian_ai/logo.png" alt="Guardian AI"><div><h2>Guardian AI</h2><small>'+tr('Supervision locale','Local monitoring')+'</small></div></div><div class="grid">'+roles.map((r,i)=>'<div class="tile"><small>'+labels[i]+'</small><div class="num '+(r==='warnings'&&Number(find(r)?.state)>0?'warn':'')+'">'+esc(find(r)?.state ?? '—')+'</div></div>').join('')+'</div><details><summary>'+tr('Alertes actives','Active warnings')+'</summary><ul>'+items.map(x=>'<li>'+esc(x.entity)+' — '+esc(x.type)+'<br><small>'+esc(x.recommendation)+'</small></li>').join('')+'</ul></details><details><summary>'+tr('Informations','Information')+'</summary><ul>'+infos.map(x=>'<li>'+esc(x.entity)+' — '+esc(x.type)+'<br><small>'+esc(x.recommendation)+'</small></li>').join('')+'</ul></details><details><summary>'+tr('Incidents clôturés','Closed incidents')+'</summary><ul>'+archived.map(x=>'<li>'+esc(x.entity)+' — '+esc(x.closure_reason)+' — '+esc(x.closed_at)+'</li>').join('')+'</ul></details><button id="scan" '+(!find('scan')?'disabled':'')+'>'+tr('Lancer un diagnostic','Run diagnostic')+'</button><p><small>'+esc(brain?.analysis || tr('Aucune analyse IA','No AI analysis'))+'</small></p><button id="analyze" '+(!brain?.enabled||!find('analyze')?'disabled':'')+'>'+tr('Analyser avec IA','Analyze with AI')+'</button></ha-card>';
    this.shadowRoot.getElementById('analyze').onclick=async()=>{const e=find('analyze');if(e)try{await h.callService('button','press',{entity_id:e.entity_id});}catch(err){console.error('Guardian AI',err);}};
    this.shadowRoot.getElementById('scan').onclick=async()=>{const e=find('scan');if(e)try{await h.callService('button','press',{entity_id:e.entity_id});}catch(err){console.error('Guardian AI',err);}};
  }
}
if(!customElements.get('guardian-ai-card')) customElements.define('guardian-ai-card',GuardianAICard);
window.customCards=window.customCards||[];
if(!window.customCards.some(c=>c.type==='guardian-ai-card'))window.customCards.push({type:'guardian-ai-card',name:'Guardian AI',description:'Local health monitoring'});
