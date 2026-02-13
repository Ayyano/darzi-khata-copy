// =============================================
// REPORTS MODULE (Claymorphism Redesign)
// =============================================

function initReportRoutes() {
  registerRoute('/report', renderReports);
}

// --------------- REPORTS MAIN ---------------
async function renderReports(container) {
  container.innerHTML = `
    <div class="page page-with-bottom-nav">
      <div class="page-header">
        <h1>📊 Hisaab Kitaab</h1>
      </div>

      <!-- Range Tabs -->
      <div class="card p-2 mb-3">
        <div class="filter-tabs" id="report-range-tabs" style="margin-bottom:0">
          <button class="filter-tab active" onclick="loadReportData('today')">Aaj</button>
          <button class="filter-tab" onclick="loadReportData('week')">Is Hafte</button>
          <button class="filter-tab" onclick="loadReportData('month')">Mahana</button>
          <button class="filter-tab" onclick="loadReportData('all')">Sab</button>
        </div>
      </div>

      <div id="report-summary">${renderSkeletons(2)}</div>
      
      <div id="report-items" class="mt-4"></div>
      
      <div id="report-udaar" class="mt-4"></div>
      
      <div id="report-karigar" class="mt-4"></div>
    </div>`;

  loadReportData('today');
}

window.loadReportData = async function (range) {
  document.querySelectorAll('#report-range-tabs .filter-tab').forEach(b => b.classList.remove('active'));
  event?.target?.classList.add('active');

  const summaryEl = document.getElementById('report-summary');
  summaryEl.innerHTML = renderSkeletons(2);

  const now = new Date();
  let fromDate = null;
  if (range === 'today') fromDate = now.toISOString().split('T')[0] + 'T00:00:00';
  else if (range === 'week') { const d = new Date(); d.setDate(d.getDate() - 7); fromDate = d.toISOString(); }
  else if (range === 'month') { const d = new Date(); d.setMonth(d.getMonth() - 1); fromDate = d.toISOString(); }

  try {
    let orderQ = db.from('orders').select('total_amount, item_type');
    if (fromDate) orderQ = orderQ.gte('created_at', fromDate);
    const { data: orders } = await orderQ;

    let wasoliQ = db.from('khata_entries').select('amount').eq('type', 'wasoli');
    if (fromDate) wasoliQ = wasoliQ.gte('created_at', fromDate);
    const { data: wasoli } = await wasoliQ;

    let udaarQ = db.from('khata_entries').select('amount').eq('type', 'udaar');
    if (fromDate) udaarQ = udaarQ.gte('created_at', fromDate);
    const { data: udaar } = await udaarQ;

    const totalKamaai = (orders || []).reduce((s, o) => s + (Number(o.total_amount) || 0), 0);
    const totalWasoli = (wasoli || []).reduce((s, e) => s + (Number(e.amount) || 0), 0);
    const totalUdaar = (udaar || []).reduce((s, e) => s + (Number(e.amount) || 0), 0);

    summaryEl.innerHTML = `
      <div class="grid-2 mb-3">
        <div class="stat-card blue">
          <div class="stat-icon">💰</div>
          <div class="stat-value text-primary">${formatRs(totalKamaai)}</div>
          <div class="stat-label">Kul Kamaai</div>
        </div>
        <div class="stat-card green">
          <div class="stat-icon">📈</div>
          <div class="stat-value text-green">${formatRs(totalWasoli)}</div>
          <div class="stat-label">Kul Wasoli</div>
        </div>
      </div>
      <div class="grid-2">
        <div class="stat-card red">
           <div class="stat-icon">📕</div>
           <div class="stat-value text-red">${formatRs(totalUdaar)}</div>
           <div class="stat-label">Naya Udaar</div>
        </div>
        <div class="stat-card orange">
           <div class="stat-icon">📦</div>
           <div class="stat-value text-orange">${(orders || []).length}</div>
           <div class="stat-label">Orders</div>
        </div>
      </div>`;

    // Items Breakdown
    const counts = {};
    (orders || []).forEach(o => counts[o.item_type || 'other'] = (counts[o.item_type || 'other'] || 0) + 1);
    const sorted = Object.entries(counts).sort((a, b) => b[1] - a[1]);

    const itemsEl = document.getElementById('report-items');
    if (sorted.length > 0) {
      const max = sorted[0][1];
      itemsEl.innerHTML = `
        <div class="section-title">📊 Top Items</div>
        <div class="card">
          ${sorted.map(([t, c]) => `
            <div class="mb-3">
              <div class="flex-between mb-1">
                <span class="text-sm font-bold">${getItemTypeLabel(t)}</span>
                <span class="text-sm font-bold">${c}</span>
              </div>
              <div style="background:#F1F5F9;height:10px;border-radius:10px;overflow:hidden">
                <div style="background:var(--primary);width:${(c / max) * 100}%;height:100%;border-radius:10px"></div>
              </div>
            </div>`).join('')}
        </div>`;
    } else itemsEl.innerHTML = '';

  } catch (err) { console.error(err); summaryEl.innerHTML = 'Error loading stats'; }

  loadUdaarReport();
  loadKarigarReport();
}

async function loadUdaarReport() {
  const el = document.getElementById('report-udaar');
  try {
    const { data } = await db.from('customers').select('*').gt('balance', 0).order('balance', { ascending: false }).limit(5);
    if (!data?.length) { el.innerHTML = ''; return; }

    el.innerHTML = `
      <div class="section-title">📕 Top Udaar Customers</div>
      ${data.map(c => `
        <div class="card flex-between mb-2" onclick="navigate('/khata/${c.id}')">
          <div style="display:flex;align-items:center;gap:12px">
            <div class="avatar" style="background:${getRandomColor(c.name)};width:40px;height:40px;font-size:16px">${c.name[0]}</div>
            <div>
               <div class="font-bold">${c.name}</div>
               <div class="text-xs text-secondary">${c.phone || ''}</div>
            </div>
          </div>
          <div class="font-bold text-red">${formatRs(c.balance)}</div>
        </div>`).join('')}`;
  } catch (err) { console.error(err); }
}

async function loadKarigarReport() {
  const el = document.getElementById('report-karigar');
  try {
    const { data: karigars } = await db.from('karigars').select('*').eq('is_active', true);
    if (!karigars?.length) return;

    // Approximating for visual speed (fetching all payments is expensive in real app but okay for demo)
    const startOfMonth = new Date(); startOfMonth.setDate(1); startOfMonth.setHours(0, 0, 0, 0);
    const { data: payments } = await db.from('karigar_payments').select('karigar_id, amount').gte('created_at', startOfMonth.toISOString());
    const payMap = {}; (payments || []).forEach(p => payMap[p.karigar_id] = (payMap[p.karigar_id] || 0) + Number(p.amount));

    el.innerHTML = `
      <div class="section-title">👷 Karigar Payments (This Month)</div>
      ${karigars.map(k => `
        <div class="card flex-between mb-2">
           <div class="font-bold">${k.name}</div>
           <div class="font-bold text-green">${formatRs(payMap[k.id] || 0)}</div>
        </div>`).join('')}`;
  } catch (err) { console.error(err); }
}

function getRandomColor(name) {
  const colors = ['#EF476F', '#FFD166', '#06D6A0', '#118AB2', '#073B4C', '#9D4EDD'];
  let hash = 0;
  for (let i = 0; i < name.length; i++) hash = name.charCodeAt(i) + ((hash << 5) - hash);
  return colors[Math.abs(hash) % colors.length];
}
