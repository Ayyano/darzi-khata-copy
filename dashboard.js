// =============================================
// DASHBOARD PAGE (Claymorphism Redesign)
// =============================================

function initDashboardRoutes() {
  registerRoute('/', renderDashboard);
}

async function renderDashboard(container) {
  container.innerHTML = `
    <div class="page page-with-bottom-nav">
      
      <!-- HEADER -->
      <div class="dashboard-header">
        <div class="flex-between">
          <div>
            <div class="subtitle">Subah Bakhair! 🌅</div>
            <h1>
              <span class="mascot-icon">✂️</span> 
              Darzi Khata
            </h1>
          </div>
          <div style="text-align:right;opacity:0.9;font-size:12px;font-weight:600">
            ${formatDate(new Date())}
          </div>
        </div>
      </div>

      <!-- STATS GRID (Duolingo Style) -->
      <div id="dash-stats">${renderSkeletons(2)}</div>

      <!-- QUICK ACTIONS -->
      <div class="section-title">Quick Actions</div>
      <div class="grid-2 mb-3">
        <button class="quick-action" onclick="navigate('/orders/new')">
          <div style="font-size:28px;margin-bottom:8px">📋</div>
          <div style="font-weight:800;color:var(--primary)">Naya Order</div>
        </button>
        <button class="quick-action" onclick="navigate('/customers/new')">
          <div style="font-size:28px;margin-bottom:8px">👤</div>
          <div style="font-weight:800;color:var(--green)">Naya Grahak</div>
        </button>
        <button class="quick-action" onclick="navigate('/khata')">
          <div style="font-size:28px;margin-bottom:8px">💰</div>
          <div style="font-weight:800;color:var(--red)">Udaar / Wasoli</div>
        </button>
        <button class="quick-action" onclick="navigate('/orders')">
          <div style="font-size:28px;margin-bottom:8px">📦</div>
          <div style="font-weight:800;color:var(--purple)">Orders List</div>
        </button>
      </div>

      <!-- TODAY DELIVERIES -->
      <div id="dash-deliveries" class="mt-4"></div>

      <!-- RECENT UDAAR -->
      <div id="dash-udaar" class="mt-4"></div>

    </div>`;

  loadDashboardStats();
  loadTodayDeliveries();
  loadRecentUdaar();
}

async function loadDashboardStats() {
  const el = document.getElementById('dash-stats');
  try {
    const { data, error } = await db.from('dashboard_stats').select('*').single();
    if (error) throw error;
    const s = data || {};

    el.innerHTML = `
      <div class="grid-2 mb-3">
        <!-- Aaj Ki Wasoli (Green) -->
        <div class="stat-card green">
          <div class="stat-icon">💰</div>
          <div class="stat-value text-green">${formatRs(s.aaj_ki_wasoli || 0)}</div>
          <div class="stat-label">Aaj Ki Wasoli</div>
        </div>
        
        <!-- Total Udaar (Red) -->
        <div class="stat-card red">
          <div class="stat-icon">📕</div>
          <div class="stat-value text-red">${formatRs(s.total_udaar_pending || 0)}</div>
          <div class="stat-label">Total Udaar</div>
        </div>
      </div>

      <div class="grid-2 mb-3">
        <!-- Pending Orders (Orange) -->
        <div class="stat-card orange">
          <div class="stat-icon">⏳</div>
          <div class="stat-value" style="color:var(--orange-dark)">${s.pending_orders || 0}</div>
          <div class="stat-label">Pending Orders</div>
        </div>

        <!-- Tayyar Orders (Blue) -->
        <div class="stat-card blue">
          <div class="stat-icon">✅</div>
          <div class="stat-value" style="color:var(--primary-dark)">${s.tayyar_orders || 0}</div>
          <div class="stat-label">Tayyar Orders</div>
        </div>
      </div>`;
  } catch (err) {
    console.error(err);
    el.innerHTML = '<div class="card p-4 text-center text-muted">Stats load failed</div>';
  }
}

async function loadTodayDeliveries() {
  const el = document.getElementById('dash-deliveries');
  try {
    const { data, error } = await db.from('today_deliveries').select('*');
    if (error) throw error;

    if (!data || data.length === 0) {
      el.innerHTML = `
        <div class="section-title">🚨 Aaj Delivery Wale</div>
        <div class="card text-center" style="padding:32px;color:var(--text-muted)">
          <div style="font-size:40px;margin-bottom:10px;animation:wiggle 1s ease-in-out">🎉</div>
          <div>Aaj koi delivery nahi hai!</div>
        </div>`;
      return;
    }

    el.innerHTML = `
      <div class="section-title">🚨 Aaj Delivery Wale</div>
      ${data.map(o => `
        <div class="card" onclick="navigate('/orders/${o.id}')" style="border-left:5px solid var(--red)">
          <div class="flex-between mb-2">
            <span style="font-weight:800;font-size:16px">${o.customer_name || 'Unknown'}</span>
            ${getStatusBadge(o.status)}
          </div>
          <div class="flex-between">
            <span class="text-muted" style="font-size:13px">${getItemTypeLabel(o.item_type)} × ${o.quantity || 1}</span>
            <span style="font-weight:900;font-size:16px">${formatRs(o.total_amount)}</span>
          </div>
          ${o.status !== 'delivered' ? `
            <div style="margin-top:12px;display:flex;justify-content:flex-end">
              <button class="btn btn-green btn-sm" onclick="event.stopPropagation();navigate('/orders/${o.id}')">
                Deliver Karain 📦
              </button>
            </div>
          ` : ''}
        </div>`).join('')}`;
  } catch (err) { console.error(err); }
}

async function loadRecentUdaar() {
  const el = document.getElementById('dash-udaar');
  try {
    const { data } = await db
      .from('khata_entries')
      .select('*, customers(name)')
      .eq('type', 'udaar')
      .order('created_at', { ascending: false })
      .limit(5);

    if (!data || data.length === 0) {
      el.innerHTML = `
        <div class="section-title">📕 Haal Hi Ka Udaar</div>
        <div class="card text-center" style="padding:32px;color:var(--text-muted)">
          <div style="font-size:40px;margin-bottom:10px">🌟</div>
          <div>Sab udaar clear hai!</div>
        </div>`;
      return;
    }

    el.innerHTML = `
      <div class="section-title">📕 Haal Hi Ka Udaar</div>
      ${data.map(e => `
        <div class="card flex-between" onclick="navigate('/khata/${e.customer_id}')">
          <div>
            <div style="font-weight:800;margin-bottom:4px">${e.customers?.name || 'Grahak'}</div>
            <div style="font-size:12px;color:var(--text-muted)">${timeAgo(e.created_at)}</div>
          </div>
          <div style="text-align:right">
            <div style="font-weight:900;color:var(--red);font-size:16px">${formatRs(e.amount)}</div>
            <div style="font-size:11px;font-weight:700;color:var(--green);margin-top:4px">WASOLI ></div>
          </div>
        </div>`).join('')}`;
  } catch (err) { console.error(err); }
}
