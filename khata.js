// =============================================
// KHATA MODULE (Claymorphism Redesign)
// =============================================

function initKhataRoutes() {
  registerRoute('/khata', renderKhataMain);
  registerRoute('/khata/:customerId', renderKhataDetail);
}

// --------------- KHATA MAIN ---------------
async function renderKhataMain(container) {
  container.innerHTML = `
    <div class="page page-with-bottom-nav">
      <div class="page-header">
        <h1>💰 Khata Ledger</h1>
      </div>

      <!-- Top Summary -->
      <div id="khata-summary" class="mb-4">${renderSkeletons(1)}</div>

      <!-- Search -->
      <div class="search-bar mb-3">
        <span class="search-icon">🔍</span>
        <input type="text" id="khata-search" placeholder="Grahak talash karain..." 
               class="form-input" style="padding-left:40px"
               oninput="searchKhataDebounced()">
      </div>

      <!-- Customer List -->
      <div class="section-title">Grahak List</div>
      <div id="khata-customer-list">${renderSkeletons(4)}</div>
      
      <!-- FAB -->
      <button class="fab" onclick="navigate('/customers/new')">＋</button>
    </div>`;

  window.searchKhataDebounced = debounce(searchKhataCustomers, 300);
  loadKhataCustomers();
}

async function loadKhataCustomers(query = '') {
  const listEl = document.getElementById('khata-customer-list');
  const summaryEl = document.getElementById('khata-summary');

  try {
    let q = db.from('customers').select('*').order('balance', { ascending: false });
    if (query) {
      q = q.or(`name.ilike.%${query}%,phone.ilike.%${query}%`);
    }
    const { data, error } = await q;
    if (error) throw error;

    const totalUdaar = (data || []).reduce((sum, c) => sum + Math.max(0, Number(c.balance) || 0), 0);
    const today = new Date().toISOString().split('T')[0];
    const { data: todayData } = await db.from('khata_entries').select('amount')
      .eq('type', 'wasoli').gte('created_at', today + 'T00:00:00');
    const todayWasoli = (todayData || []).reduce((sum, e) => sum + Number(e.amount), 0);

    if (summaryEl) {
      summaryEl.innerHTML = `
        <div class="grid-2">
          <div class="stat-card red">
            <div class="stat-icon">📕</div>
            <div class="stat-value text-red">${formatRs(totalUdaar)}</div>
            <div class="stat-label">Kul Udaar</div>
          </div>
          <div class="stat-card green">
            <div class="stat-icon">💰</div>
            <div class="stat-value text-green">${formatRs(todayWasoli)}</div>
            <div class="stat-label">Aaj Wasoli</div>
          </div>
        </div>`;
    }

    if (!data || data.length === 0) {
      listEl.innerHTML = `
        <div class="card text-center text-muted" style="padding:32px">
          <div style="font-size:40px;margin-bottom:8px">👥</div>
          <div>Koi grahak nahi mila</div>
        </div>`;
      return;
    }

    const udaarCustomers = data.filter(c => Number(c.balance) > 0);
    const clearCustomers = data.filter(c => Number(c.balance) <= 0);
    let html = '';

    if (udaarCustomers.length > 0) {
      html += `<div class="mb-3">${udaarCustomers.map(c => renderKhataCustomerCard(c)).join('')}</div>`;
    }
    if (clearCustomers.length > 0) {
      html += `<div class="section-title">✅ Clear</div>`;
      html += `<div class="mb-3">${clearCustomers.map(c => renderKhataCustomerCard(c)).join('')}</div>`;
    }

    listEl.innerHTML = html;
  } catch (err) {
    console.error(err);
    listEl.innerHTML = '<div class="card p-4 text-center text-red">❌ Error loading customers</div>';
  }
}

function renderKhataCustomerCard(c) {
  const bal = Number(c.balance) || 0;
  return `
    <div class="card flex-between mb-2" onclick="navigate('/khata/${c.id}')" style="align-items:center">
      <div style="display:flex;align-items:center;gap:12px">
        <div class="avatar" style="background:${getRandomColor(c.name)}">${c.name[0]?.toUpperCase()}</div>
        <div>
          <div style="font-weight:700;font-size:15px">${c.name}</div>
          <div style="font-size:12px;color:var(--text-secondary)">${c.phone || 'No phone'}</div>
        </div>
      </div>
      <div style="text-align:right">
        ${bal > 0
      ? `<div style="font-weight:900;color:var(--red);font-size:16px">${formatRs(bal)}</div><div style="font-size:10px;color:var(--red)">Udaar</div>`
      : `<div style="font-weight:800;color:var(--green);font-size:14px">Clear</div>`
    }
      </div>
    </div>`;
}

function searchKhataCustomers() {
  const q = document.getElementById('khata-search')?.value?.trim() || '';
  loadKhataCustomers(q);
}

// --------------- KHATA DETAIL ---------------
async function renderKhataDetail(container, params) {
  container.innerHTML = `<div class="page">${renderSpinner()}</div>`;

  try {
    const { data: customer, error } = await db.from('customers').select('*').eq('id', params.customerId).single();
    if (error) throw error;

    container.innerHTML = `
      <div class="page" style="padding-bottom:100px">
        <!-- Header -->
        <div class="dashboard-header" style="background:var(--primary-gradient);padding-bottom:60px">
          <div class="flex-between">
            <button class="back-btn btn-outline" style="border:none;background:none;color:white;font-size:24px;padding:0;width:auto;box-shadow:none" onclick="navigate('/khata')">←</button>
            <div style="display:flex;gap:8px">
              ${customer.phone ? `
                <a href="tel:${customer.phone}" class="btn btn-sm btn-white">📞</a>
                <a href="https://wa.me/${customer.phone.replace(/^0/, '92')}" target="_blank" class="btn btn-sm btn-green">📱</a>
              ` : ''}
            </div>
          </div>
          <h2 style="color:white;margin-top:10px">${customer.name}</h2>
          <div style="opacity:0.9;color:white">${customer.phone || ''}</div>
        </div>

        <div style="margin-top:-40px;padding:0 20px">
          <!-- 3 Stats Cards -->
          <div class="grid-3 mb-4">
            <div class="stat-card red" style="padding:10px">
              <div class="stat-label" style="font-size:10px">Total Udaar</div>
              <div class="stat-value text-red" style="font-size:14px" id="khata-total-udaar">${formatRs(customer.total_udaar)}</div>
            </div>
            <div class="stat-card green" style="padding:10px">
              <div class="stat-label" style="font-size:10px">Total Wasoli</div>
              <div class="stat-value text-green" style="font-size:14px" id="khata-total-wasoli">${formatRs(customer.total_wasoli)}</div>
            </div>
            <div class="stat-card blue" style="padding:10px">
              <div class="stat-label" style="font-size:10px">Baqi</div>
              <div class="stat-value text-primary" style="font-size:14px" id="khata-balance">${formatRs(customer.balance)}</div>
            </div>
          </div>

          <!-- Filter Tabs -->
          <div class="filter-tabs mb-3" id="khata-filter-tabs">
            <button class="filter-tab active" onclick="filterKhataEntries('all', '${params.customerId}')">Sab</button>
            <button class="filter-tab" onclick="filterKhataEntries('udaar', '${params.customerId}')">🔴 Udaar</button>
            <button class="filter-tab" onclick="filterKhataEntries('wasoli', '${params.customerId}')">🟢 Wasoli</button>
          </div>

          <!-- Entries List -->
          <div id="khata-entries-list">${renderSkeletons(3)}</div>
        </div>
      </div>

      <!-- Fixed Bottom Bar -->
      <div class="fixed-bottom-bar grid-2" style="background:white;padding:12px 16px;box-shadow:0 -4px 20px rgba(0,0,0,0.1);z-index:100">
        <button class="btn btn-red" onclick="openKhataModal('udaar', '${params.customerId}')" style="height:50px;font-size:16px">
          🔴 Udaar Diya
        </button>
        <button class="btn btn-green" onclick="openKhataModal('wasoli', '${params.customerId}')" style="height:50px;font-size:16px">
          🟢 Wasoli Ki
        </button>
      </div>

      <!-- Bottom Sheet Modal (Hidden by default) -->
      <div class="modal-backdrop" id="modal-backdrop" onclick="hideBottomSheet('khata-modal')"></div>
      <div class="bottom-sheet" id="khata-modal">
        <div class="sheet-handle"></div>
        <div class="flex-between mb-4">
          <h2 id="khata-modal-title">Entry</h2>
          <button class="btn-text" onclick="hideBottomSheet('khata-modal')">✕</button>
        </div>
        
        <form id="khata-entry-form" onsubmit="saveKhataEntry(event, '${params.customerId}')">
          <div class="form-group">
            <label class="form-label" style="font-size:16px">Kitne Rupay?</label>
            <input type="number" class="form-input big-amount-input" id="khata-amount" placeholder="0" min="1" required style="font-size:32px;height:70px;text-align:center;font-weight:900;color:var(--primary)">
          </div>

          <div class="amount-chips mb-4">
             <div class="amount-chip" onclick="setKhataAmount(500)">500</div>
             <div class="amount-chip" onclick="setKhataAmount(1000)">1k</div>
             <div class="amount-chip" onclick="setKhataAmount(2000)">2k</div>
             <div class="amount-chip" onclick="setKhataAmount(5000)">5k</div>
          </div>

          <div class="form-group">
            <label class="form-label">Tafseelaat</label>
            <input type="text" class="form-input" id="khata-description" placeholder="Optional details...">
          </div>

          <button type="submit" class="btn btn-primary" id="khata-save-btn" style="width:100%;height:56px;font-size:18px">
            Mehfooz Karain
          </button>
        </form>
      </div>`;

    window._khataCustomerId = params.customerId;
    window._khataEntryType = 'udaar';
    loadKhataEntries(params.customerId, 'all');
  } catch (err) {
    console.error(err);
    container.innerHTML = '<div class="card p-4 text-center">❌ Error</div>';
  }
}

async function loadKhataEntries(customerId, filter = 'all') {
  const listEl = document.getElementById('khata-entries-list');
  if (!listEl) return;
  listEl.innerHTML = renderSkeletons(3);

  try {
    let q = db.from('khata_entries').select('*, orders(order_number)').eq('customer_id', customerId).order('created_at', { ascending: false });
    if (filter === 'udaar') q = q.eq('type', 'udaar');
    else if (filter === 'wasoli') q = q.eq('type', 'wasoli');

    const { data } = await q;

    if (!data || data.length === 0) {
      listEl.innerHTML = `<div class="card p-4 text-center text-muted">Koi entry nahi hai</div>`;
      return;
    }

    listEl.innerHTML = data.map(e => `
      <div class="card flex-between mb-2" style="padding:16px">
        <div style="display:flex;align-items:center;gap:12px">
          <div style="font-size:20px">${e.type === 'udaar' ? '📕' : '💰'}</div>
          <div>
            <div style="font-weight:700;font-size:14px">${e.type === 'udaar' ? 'Udaar Diya' : 'Wasoli Ki'}</div>
            <div style="font-size:12px;color:var(--text-secondary)">
              ${e.description ? e.description : (e.orders?.order_number ? `Order #${e.orders.order_number}` : '')}
            </div>
            <div style="font-size:11px;color:var(--text-muted);margin-top:2px">${formatDateShort(e.created_at)}</div>
          </div>
        </div>
        <div style="text-align:right">
          <div style="font-weight:900;font-size:16px;color:${e.type === 'udaar' ? 'var(--red)' : 'var(--green)'}">
            ${e.type === 'udaar' ? '+' : '-'} ${formatRs(e.amount)}
          </div>
          <div style="font-size:10px;color:var(--text-muted)">Baqi: ${formatRs(e.balance_after)}</div>
        </div>
      </div>`).join('');
  } catch (err) { console.error(err); }
}

window.filterKhataEntries = function (filter, customerId) {
  document.querySelectorAll('#khata-filter-tabs .filter-tab').forEach(btn => btn.classList.remove('active'));
  event.target.classList.add('active');
  loadKhataEntries(customerId, filter);
};

window.openKhataModal = function (type, customerId) {
  window._khataEntryType = type;
  const title = document.getElementById('khata-modal-title');
  const saveBtn = document.getElementById('khata-save-btn');
  const amountInput = document.getElementById('khata-amount');

  if (type === 'udaar') {
    title.textContent = '📕 Udaar Entry';
    title.style.color = 'var(--red)';
    saveBtn.textContent = '📕 Udaar Mehfooz Karain';
    saveBtn.className = 'btn btn-red';
  } else {
    title.textContent = '💰 Wasoli Entry';
    title.style.color = 'var(--green)';
    saveBtn.textContent = '💰 Wasoli Mehfooz Karain';
    saveBtn.className = 'btn btn-green';
  }

  amountInput.value = '';
  showBottomSheet('khata-modal');
  setTimeout(() => amountInput.focus(), 300);
};

window.setKhataAmount = function (amount) {
  const input = document.getElementById('khata-amount');
  if (input) input.value = amount;
};

window.saveKhataEntry = async function (event, customerId) {
  event.preventDefault();
  const amount = parseFloat(document.getElementById('khata-amount').value);
  const description = document.getElementById('khata-description').value.trim();
  const type = window._khataEntryType;

  if (!amount || amount <= 0) { showToast('❌ Raqam zaruri hai', 'error'); return; }

  const saveBtn = document.getElementById('khata-save-btn');
  saveBtn.disabled = true;
  saveBtn.textContent = 'Saving...';

  try {
    const { error } = await db.from('khata_entries').insert({
      customer_id: customerId, type, amount, description: description || null
    });
    if (error) throw error;

    hideBottomSheet('khata-modal');
    const { data: updatedCustomer } = await db.from('customers').select('*').eq('id', customerId).single();
    if (updatedCustomer) {
      document.getElementById('khata-total-udaar').textContent = formatRs(updatedCustomer.total_udaar);
      document.getElementById('khata-total-wasoli').textContent = formatRs(updatedCustomer.total_wasoli);
      document.getElementById('khata-balance').textContent = formatRs(updatedCustomer.balance);
    }
    loadKhataEntries(customerId, 'all');
    showToast(`✅ Saved!`);
  } catch (err) {
    console.error(err);
    showToast('Error', 'error');
  } finally {
    saveBtn.disabled = false;
  }
};

function getRandomColor(name) {
  const colors = ['#EF476F', '#FFD166', '#06D6A0', '#118AB2', '#073B4C', '#9D4EDD'];
  let hash = 0;
  for (let i = 0; i < name.length; i++) hash = name.charCodeAt(i) + ((hash << 5) - hash);
  return colors[Math.abs(hash) % colors.length];
}
