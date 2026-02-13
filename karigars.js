// =============================================
// KARIGAR MODULE (Claymorphism Redesign)
// =============================================

function initKarigarRoutes() {
  registerRoute('/karigar', renderKarigarList);
  registerRoute('/karigar/new', renderKarigarForm);
  registerRoute('/karigar/:id', renderKarigarDetail);
}

// --------------- KARIGAR LIST ---------------
async function renderKarigarList(container) {
  container.innerHTML = `
    <div class="page page-with-bottom-nav">
      <div class="page-header">
        <h1>👷 Karigar</h1>
      </div>

      <div id="karigar-list">${renderSkeletons(3)}</div>
      
      <button class="fab" onclick="navigate('/karigar/new')">＋</button>
    </div>`;

  loadKarigars();
}

async function loadKarigars() {
  const listEl = document.getElementById('karigar-list');
  try {
    const { data, error } = await db.from('karigars').select('*').order('created_at', { ascending: false });
    if (error) throw error;

    if (!data || data.length === 0) {
      listEl.innerHTML = `
        <div class="card text-center text-muted" style="padding:40px">
          <div style="font-size:40px;margin-bottom:10px">👷</div>
          <div class="text-secondary">Koi karigar nahi hai</div>
        </div>`;
      return;
    }

    listEl.innerHTML = data.map(k => {
      const specLabel = { gents: 'Gents', ladies: 'Ladies', coat_pant: 'Coat/Pant', all: 'Sab' };
      return `
        <div class="card flex-between mb-3" onclick="navigate('/karigar/${k.id}')" style="align-items:center">
          <div style="display:flex;align-items:center;gap:12px">
            <div class="avatar" style="background:#4B5563">👷</div>
            <div>
              <div style="font-weight:800;font-size:16px">${k.name}</div>
              <div style="font-size:13px;color:var(--text-secondary)">${k.phone || 'No phone'}</div>
            </div>
          </div>
          <div style="text-align:right">
             <span class="badge badge-stitching">${specLabel[k.specialty]}</span>
             <div style="font-size:10px;margin-top:4px;color:${k.is_active ? 'var(--green)' : 'var(--text-muted)'}">${k.is_active ? 'Active' : 'Inactive'}</div>
          </div>
        </div>`;
    }).join('');
  } catch (err) {
    console.error(err);
    listEl.innerHTML = '<div class="card p-4 text-center text-red">❌ Error</div>';
  }
}

// --------------- ADD KARIGAR ---------------
async function renderKarigarForm(container) {
  container.innerHTML = `
    <div class="page page-with-bottom-nav">
      <div class="page-header">
        <button class="back-btn btn-outline" style="border:none;background:none;font-size:24px;padding:0;width:auto;box-shadow:none" onclick="navigate('/karigar')">←</button>
        <h1>👷 Naya Karigar</h1>
      </div>

      <div class="card">
        <form id="karigar-form" onsubmit="saveKarigar(event)">
          <div class="form-group">
            <label class="form-label">Naam *</label>
            <input type="text" class="form-input" id="karigar-name" required>
          </div>
          <div class="form-group">
            <label class="form-label">Phone Number</label>
            <input type="tel" class="form-input" id="karigar-phone">
          </div>
          <div class="form-group">
            <label class="form-label">Specialty</label>
            <div class="filter-tabs" id="karigar-specialty-pills" style="margin-bottom:0">
              <button type="button" class="filter-tab" onclick="selectKarigarSpecialty('gents')">Gents</button>
              <button type="button" class="filter-tab" onclick="selectKarigarSpecialty('ladies')">Ladies</button>
              <button type="button" class="filter-tab" onclick="selectKarigarSpecialty('coat_pant')">Coat</button>
              <button type="button" class="filter-tab active" onclick="selectKarigarSpecialty('all')">Sab</button>
            </div>
          </div>
          <button type="submit" class="btn btn-primary" id="karigar-save-btn">
            👷 Karigar Mehfooz Karain
          </button>
        </form>
      </div>
    </div>`;
  window._karigarSpecialty = 'all';
}

window.selectKarigarSpecialty = function (spec) {
  window._karigarSpecialty = spec;
  const labels = { gents: 'Gents', ladies: 'Ladies', coat_pant: 'Coat', all: 'Sab' };
  document.querySelectorAll('#karigar-specialty-pills .filter-tab').forEach(b => {
    b.classList.toggle('active', b.textContent === labels[spec]);
  });
}

window.saveKarigar = async function (event) {
  event.preventDefault();
  const name = document.getElementById('karigar-name').value;
  const phone = document.getElementById('karigar-phone').value;
  const specialty = window._karigarSpecialty;
  const btn = document.getElementById('karigar-save-btn');

  if (!name) { showToast('Name required', 'error'); return; }
  btn.disabled = true;

  try {
    const { data } = await db.from('karigars').insert({ name, phone: phone || null, specialty }).select().single();
    showToast('Saved');
    navigate(`/karigar/${data.id}`);
  } catch (e) { console.error(e); showToast('Error', 'error'); btn.disabled = false; }
}

// --------------- KARIGAR DETAIL ---------------
async function renderKarigarDetail(container, params) {
  container.innerHTML = `<div class="page">${renderSpinner()}</div>`;

  try {
    const { data: k, error } = await db.from('karigars').select('*').eq('id', params.id).single();
    if (error) throw error;

    const specLabel = { gents: 'Gents', ladies: 'Ladies', coat_pant: 'Coat/Pant', all: 'Sab' };

    container.innerHTML = `
      <div class="page page-with-bottom-nav">
        <!-- Header -->
        <div class="dashboard-header" style="background:var(--primary-gradient);padding-bottom:60px">
          <div class="flex-between">
            <button class="back-btn btn-outline" style="border:none;background:none;color:white;font-size:24px;padding:0;width:auto;box-shadow:none" onclick="navigate('/karigar')">←</button>
            <button class="btn btn-sm btn-red" onclick="deleteKarigar('${k.id}')">🗑️</button>
          </div>
          <h2 style="color:white;margin-top:10px">👷 ${k.name}</h2>
          <div style="opacity:0.9;color:white">${k.phone || ''}</div>
          <div class="badge badge-stitching mt-2" style="background:rgba(255,255,255,0.2);color:white;border:none">${specLabel[k.specialty]}</div>
        </div>

        <div style="margin-top:-40px;padding:0 20px">
           <!-- Tabs -->
           <div class="card mb-3" style="padding:10px">
             <div class="filter-tabs" id="karigar-tabs" style="margin-bottom:0">
               <button class="filter-tab active" onclick="switchKarigarTab('orders', '${k.id}')">📦 Orders</button>
               <button class="filter-tab" onclick="switchKarigarTab('payments', '${k.id}')">💰 Payments</button>
             </div>
           </div>

           <div id="karigar-tab-content">${renderSpinner()}</div>

           <button class="btn btn-green mt-4" style="width:100%" onclick="openKarigarModal('${k.id}')">
             💰 Adaaigi (Payment)
           </button>
        </div>
      </div>
      
      <!-- Payment Modal -->
      <div class="modal-backdrop" id="modal-backdrop" onclick="hideBottomSheet('karigar-modal')"></div>
      <div class="bottom-sheet" id="karigar-modal">
        <div class="sheet-handle"></div>
        <h3 class="mb-3">💰 Payment</h3>
        <form onsubmit="saveKarigarPayment(event, '${k.id}')">
            <div class="form-group">
                <label class="form-label">Raqam</label>
                <input type="number" class="form-input big-amount-input" id="kp-amount" required placeholder="0" style="font-size:24px;text-align:center;font-weight:bold">
            </div>
            <div class="form-group">
                <label class="form-label">Type</label>
                <select class="form-input" id="kp-type">
                    <option value="salary">Tankhwah</option>
                    <option value="per_piece">Per Piece</option>
                    <option value="advance">Peshgi</option>
                    <option value="bonus">Bonus</option>
                </select>
            </div>
            <div class="form-group">
                <label class="form-label">Note</label>
                <input type="text" class="form-input" id="kp-desc">
            </div>
            <button type="submit" class="btn btn-green w-full">Pay Now</button>
        </form>
      </div>`;

    switchKarigarTab('orders', k.id);
  } catch (err) {
    console.error(err);
    container.innerHTML = '<div class="card p-4 text-center">❌ Not Found</div>';
  }
}

function switchKarigarTab(tab, id) {
  document.querySelectorAll('#karigar-tabs .filter-tab').forEach((b, i) => b.classList.toggle('active', ['orders', 'payments'][i] === tab));
  const container = document.getElementById('karigar-tab-content');
  container.innerHTML = renderSpinner();

  if (tab === 'orders') loadKarigarOrders(container, id);
  else loadKarigarPayments(container, id);
}

async function loadKarigarOrders(container, id) {
  const { data } = await db.from('orders').select('*, customers(name)').eq('karigar_id', id).order('created_at', { ascending: false });
  if (!data?.length) { container.innerHTML = '<div class="card p-4 text-center">No Orders Assigned</div>'; return; }
  container.innerHTML = data.map(o => `
        <div class="card mb-3" onclick="navigate('/orders/${o.id}')">
            <div class="flex-between"><span class="font-bold">#${o.order_number}</span>${getStatusBadge(o.status)}</div>
            <div class="text-secondary">${o.customers?.name} • ${getItemTypeLabel(o.item_type)}</div>
            <div class="font-bold mt-2">${formatRs(o.total_amount)}</div>
        </div>
    `).join('');
}

async function loadKarigarPayments(container, id) {
  const { data } = await db.from('karigar_payments').select('*').eq('karigar_id', id).order('created_at', { ascending: false });
  if (!data?.length) { container.innerHTML = '<div class="card p-4 text-center">No Payments</div>'; return; }
  const labels = { salary: 'Tankhwah', per_piece: 'Per Piece', advance: 'Peshgi', bonus: 'Bonus' };
  container.innerHTML = data.map(p => `
        <div class="card mb-2 flex-between p-3">
            <div>
               <div class="font-bold">${labels[p.type]}</div>
               <div class="text-xs text-secondary">${p.description || ''} • ${formatDateShort(p.created_at)}</div>
            </div>
            <div class="font-bold text-green text-lg">${formatRs(p.amount)}</div>
        </div>
    `).join('');
}

window.openKarigarModal = function () { showBottomSheet('karigar-modal'); }

window.saveKarigarPayment = async function (e, id) {
  e.preventDefault();
  const amount = parseFloat(document.getElementById('kp-amount').value);
  const type = document.getElementById('kp-type').value;
  const desc = document.getElementById('kp-desc').value;

  await db.from('karigar_payments').insert({ karigar_id: id, amount, type, description: desc || null });
  hideBottomSheet('karigar-modal');
  showToast('Paid');
  switchKarigarTab('payments', id);
}

window.deleteKarigar = async function (id) {
  if (await showConfirm('Delete Karigar?')) {
    await db.from('karigars').delete().eq('id', id);
    navigate('/karigar');
  }
}
