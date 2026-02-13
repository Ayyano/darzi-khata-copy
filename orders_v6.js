// =============================================
// ORDERS MODULE v6 (Claymorphism Redesign)
// =============================================
console.log('Orders Module v6 Loaded');

function initOrderRoutes() {
    registerRoute('/orders', renderOrderList);
    registerRoute('/orders/new', renderNewOrder);
    registerRoute('/orders/:id', renderOrderDetail);
}

// --------------- ORDER LIST ---------------
async function renderOrderList(container) {
    container.innerHTML = `
    <div class="page page-with-bottom-nav">
      <div class="page-header">
        <h1>✂️ Orders</h1>
      </div>
      
      <!-- Clay Filter Tabs -->
      <div class="filter-tabs" id="order-filters">
        <button class="filter-tab active" onclick="filterOrders('all')">Sab</button>
        <button class="filter-tab" onclick="filterOrders('pending')">⏳ Pending</button>
        <button class="filter-tab" onclick="filterOrders('cutting')">✂️ Cutting</button>
        <button class="filter-tab" onclick="filterOrders('stitching')">🧵 Silaai</button>
        <button class="filter-tab" onclick="filterOrders('finishing')">🔧 Finishing</button>
        <button class="filter-tab" onclick="filterOrders('ready')">✅ Tayyar</button>
        <button class="filter-tab" onclick="filterOrders('delivered')">📦 Delivered</button>
      </div>

      <div id="order-list">${renderSkeletons(4)}</div>
      
      <!-- Clay FAB -->
      <button class="fab" onclick="navigate('/orders/new')">＋</button>
    </div>`;

    window._currentOrderFilter = 'all';
    loadOrders('all');
}

window.filterOrders = function (status) {
    window._currentOrderFilter = status;
    document.querySelectorAll('#order-filters .filter-tab').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');
    loadOrders(status);
};

async function loadOrders(filter) {
    const listEl = document.getElementById('order-list');
    if (!listEl) return;
    listEl.innerHTML = renderSkeletons(3);

    try {
        let q = db.from('orders').select('*, customers(name, phone), karigars(name)')
            .order('delivery_date', { ascending: true });

        if (filter && filter !== 'all') {
            q = q.eq('status', filter);
        }

        const { data, error } = await q;
        if (error) throw error;

        if (!data || data.length === 0) {
            listEl.innerHTML = `
        <div class="card text-center text-muted" style="padding:40px">
          <div style="font-size:48px;margin-bottom:16px">✂️</div>
          <div>Abhi koi order nahi hai</div>
        </div>`;
            return;
        }

        listEl.innerHTML = data.map(o => {
            const overdue = isOverdue(o.delivery_date, o.status);
            const today = isToday(o.delivery_date);
            let dateColor = 'var(--text-muted)';
            let dateIcon = '📅';

            if (overdue) { dateColor = 'var(--red)'; dateIcon = '⚠️'; }
            else if (today && o.status !== 'delivered') { dateColor = 'var(--orange)'; dateIcon = '🚨'; }

            return `
        <div class="card" onclick="navigate('/orders/${o.id}')">
          <div class="flex-between mb-3">
            <span style="font-weight:900;color:var(--text-secondary);font-size:12px;letter-spacing:1px">#${o.order_number || ''}</span>
            ${getStatusBadge(o.status)}
          </div>
          
          <div class="mb-3">
            <div style="font-weight:800;font-size:18px;margin-bottom:4px">${o.customers?.name || 'Unknown'}</div>
            <div style="font-size:14px;color:var(--text-secondary)">
              ${getItemTypeLabel(o.item_type)} × ${o.quantity || 1}
              ${o.karigars?.name ? ` • 👷 ${o.karigars.name}` : ''}
            </div>
          </div>

          <div style="height:1px;background:#F1F5F9;margin-bottom:12px"></div>

          <div class="flex-between">
            <span style="font-weight:900;font-size:18px">${formatRs(o.total_amount)}</span>
            <span style="font-size:12px;font-weight:700;color:${dateColor}">
              ${dateIcon} ${formatDateShort(o.delivery_date)}
            </span>
          </div>
        </div>`;
        }).join('');
    } catch (err) {
        console.error('Load orders error:', err);
        listEl.innerHTML = '<div class="card text-center text-red">❌ Ghalti ho gayi</div>';
    }
}

// --------------- NEW ORDER ---------------
async function renderNewOrder(container) {
    // Check if customer pre-selected from URL
    const urlParams = new URLSearchParams(window.location.hash.split('?')[1] || '');
    const preSelectedCustomer = urlParams.get('customer');

    container.innerHTML = `
    <div class="page page-with-bottom-nav">
      <div class="page-header">
        <button class="back-btn btn-outline" style="border:none;background:none;font-size:24px;padding:0;width:auto;box-shadow:none" onclick="navigate('/orders')">←</button>
        <h1>📋 Naya Order</h1>
      </div>

      <form id="new-order-form" onsubmit="saveOrder(event)">
        <!-- Customer Section -->
        <div class="card mb-3">
          <div class="form-group">
            <label class="form-label">👤 Grahak Chunain *</label>
            <select class="form-input" id="order-customer" required onchange="onOrderCustomerChange()">
              <option value="">-- Grahak Chunain --</option>
            </select>
            <div id="order-customer-balance" class="mt-4"></div>
          </div>
        </div>

        <!-- Item Details -->
        <div class="card mb-3">
          <div class="form-group">
            <label class="form-label">👔 Cheez Ki Qisam *</label>
            <select class="form-input" id="order-item-type" required>
              <option value="">-- Qisam Chunain --</option>
              <option value="shalwar_kameez">Shalwar Kameez</option>
              <option value="pant_shirt">Pant Shirt</option>
              <option value="kurta_pajama">Kurta Pajama</option>
              <option value="coat_waistcoat">Coat / Waistcoat</option>
              <option value="ladies_suit">Ladies Suit</option>
              <option value="other">Doosra</option>
            </select>
          </div>

          <div class="grid-2">
            <div class="form-group">
              <label class="form-label">🔢 Tadaad</label>
              <input type="number" class="form-input" id="order-quantity" value="1" min="1" onchange="calculateOrderTotal()">
            </div>
            <div class="form-group">
              <label class="form-label">📅 Delivery *</label>
              <input type="date" class="form-input" id="order-delivery-date" required min="${new Date().toISOString().split('T')[0]}">
            </div>
          </div>

          <div class="form-group">
            <label class="form-label">📝 Tafseelaat</label>
            <textarea class="form-input" id="order-description" placeholder="Collar, pocket, design details..." style="height:80px"></textarea>
          </div>
        </div>

        <!-- Kapra & Rates -->
        <div class="card mb-3">
          <div class="form-group">
            <label class="form-label">🧶 Kapra Kiska Hai?</label>
            <div class="grid-2" id="kapra-options">
              <button type="button" class="btn btn-outline selected" id="btn-kapra-customer" onclick="selectKapra('customer')">
                👤 Grahak Ka
              </button>
              <button type="button" class="btn btn-outline" id="btn-kapra-shop" onclick="selectKapra('shop')">
                🏪 Shop Ka
              </button>
            </div>
          </div>

          <div id="kapra-shop-fields" class="hidden mt-4">
            <div class="form-group">
              <label class="form-label">Kapra Detail</label>
              <input type="text" class="form-input" id="order-kapra-detail" placeholder="Kapra naam / rang">
            </div>
            <div class="form-group">
              <label class="form-label">Kapra Rate (Rs)</label>
              <input type="number" class="form-input" id="order-kapra-rate" value="0" min="0" onchange="calculateOrderTotal()">
            </div>
          </div>

          <div class="form-group">
            <label class="form-label">💰 Silai Rate (Rs) *</label>
            <input type="number" class="form-input" id="order-silai-rate" placeholder="0" required onchange="calculateOrderTotal()">
          </div>
        </div>

        <!-- Total & Advance -->
        <div class="card mb-3" style="background:var(--primary-gradient);color:white">
          <div class="flex-between mb-3">
            <span style="font-weight:600;opacity:0.9">Kul Raqam</span>
            <span style="font-weight:900;font-size:24px" id="order-total-display">Rs 0</span>
          </div>
          
          <div class="form-group" style="margin-bottom:0">
            <label class="form-label" style="color:white;opacity:0.9">💵 Peshgi (Advance)</label>
            <input type="number" class="form-input" id="order-advance" value="0" min="0" onchange="calculateOrderTotal()" 
                   style="background:rgba(255,255,255,0.2);border:none;color:white;box-shadow:none">
            <div id="order-remaining" class="mt-4" style="font-weight:800;text-align:right"></div>
          </div>
        </div>

        <!-- Karigar -->
        <div class="card mb-3">
          <div class="form-group" style="margin-bottom:0">
            <label class="form-label">👷 Karigar (Optional)</label>
            <select class="form-input" id="order-karigar">
              <option value="">-- Karigar Chunain --</option>
            </select>
          </div>
        </div>

        <button type="submit" class="btn btn-primary" id="order-save-btn" style="position:sticky;bottom:20px;z-index:900;box-shadow:0 10px 30px rgba(0,0,0,0.2)">
          📋 Order Mehfooz Karain
        </button>
        <div style="height:40px"></div>
      </form>
    </div>`;

    loadOrderCustomers(preSelectedCustomer);
    loadOrderKarigars();
    window._orderKapraFrom = 'customer';
}

async function loadOrderCustomers(preSelected) {
    try {
        const { data } = await db.from('customers').select('id, name, phone, balance').order('name');
        const sel = document.getElementById('order-customer');
        if (!sel) return;
        (data || []).forEach(c => {
            const opt = document.createElement('option');
            opt.value = c.id;
            opt.textContent = `${c.name} (${c.phone || ''})`;
            if (preSelected === c.id) opt.selected = true;
            sel.appendChild(opt);
        });
        if (preSelected) onOrderCustomerChange();
    } catch (err) { console.error(err); }
}

async function loadOrderKarigars() {
    try {
        const { data } = await db.from('karigars').select('*').eq('is_active', true);
        const sel = document.getElementById('order-karigar');
        if (!sel) return;
        (data || []).forEach(k => {
            const opt = document.createElement('option');
            opt.value = k.id;
            opt.textContent = `${k.name} (${k.specialty || ''})`;
            sel.appendChild(opt);
        });
        // Add "Add New"
        const newOpt = document.createElement('option');
        newOpt.value = 'new';
        newOpt.textContent = '➕ Naya Karigar...';
        sel.appendChild(newOpt);
        sel.onchange = function () { if (this.value === 'new') navigate('/karigar/new'); };
    } catch (err) { console.error(err); }
}

window.onOrderCustomerChange = async function () {
    const id = document.getElementById('order-customer').value;
    const el = document.getElementById('order-customer-balance');
    if (!id || !el) { if (el) el.innerHTML = ''; return; }

    try {
        const { data } = await db.from('customers').select('balance').eq('id', id).single();
        if (data) {
            const bal = Number(data.balance) || 0;
            if (bal > 0) el.innerHTML = `<span class="badge badge-udaar">Baqi Udaar: ${formatRs(bal)}</span>`;
            else el.innerHTML = `<span class="badge badge-wasoli">✅ Clear</span>`;
        }
    } catch (err) { console.error(err); }
};

window.selectKapra = function (type) {
    window._orderKapraFrom = type;
    const btnCust = document.getElementById('btn-kapra-customer');
    const btnShop = document.getElementById('btn-kapra-shop');

    if (type === 'customer') {
        btnCust.classList.add('selected');
        btnCust.style.background = 'var(--primary-lighter)';
        btnCust.style.color = 'var(--primary-dark)';
        btnShop.classList.remove('selected');
        btnShop.style.background = 'transparent';
        btnShop.style.color = 'var(--text-secondary)';
        document.getElementById('kapra-shop-fields').classList.add('hidden');
    } else {
        btnShop.classList.add('selected');
        btnShop.style.background = 'var(--primary-lighter)';
        btnShop.style.color = 'var(--primary-dark)';
        btnCust.classList.remove('selected');
        btnCust.style.background = 'transparent';
        btnCust.style.color = 'var(--text-secondary)';
        document.getElementById('kapra-shop-fields').classList.remove('hidden');
    }
    calculateOrderTotal();
};

window.calculateOrderTotal = function () {
    const silai = parseFloat(document.getElementById('order-silai-rate')?.value) || 0;
    const kapra = window._orderKapraFrom === 'shop' ? (parseFloat(document.getElementById('order-kapra-rate')?.value) || 0) : 0;
    const qty = parseInt(document.getElementById('order-quantity')?.value) || 1;
    const advance = parseFloat(document.getElementById('order-advance')?.value) || 0;

    const total = (silai + kapra) * qty;
    const remaining = total - advance;

    const totalEl = document.getElementById('order-total-display');
    if (totalEl) totalEl.textContent = formatRs(total);

    const remEl = document.getElementById('order-remaining');
    if (remEl) {
        if (advance > 0) {
            remEl.innerHTML = remaining > 0
                ? `Baqi: ${formatRs(remaining)}`
                : `✅ Pura Ada Ho Gaya`;
        } else {
            remEl.innerHTML = '';
        }
    }
};

window.saveOrder = async function (event) {
    event.preventDefault();
    const btn = document.getElementById('order-save-btn');
    btn.disabled = true;
    btn.textContent = 'Mehfooz...';

    const customerId = document.getElementById('order-customer').value;
    const itemType = document.getElementById('order-item-type').value;
    const quantity = parseInt(document.getElementById('order-quantity').value) || 1;
    const description = document.getElementById('order-description').value.trim();
    const kapraFrom = window._orderKapraFrom || 'customer';
    const kapraDetail = document.getElementById('order-kapra-detail')?.value?.trim() || '';
    const silaiRate = parseFloat(document.getElementById('order-silai-rate').value) || 0;
    const kapraRate = kapraFrom === 'shop' ? (parseFloat(document.getElementById('order-kapra-rate')?.value) || 0) : 0;
    const totalAmount = (silaiRate + kapraRate) * quantity;
    const advancePaid = parseFloat(document.getElementById('order-advance').value) || 0;
    const deliveryDate = document.getElementById('order-delivery-date').value;
    let karigarId = document.getElementById('order-karigar').value;
    if (!karigarId || karigarId === 'new') karigarId = null;

    if (!customerId || !itemType || !deliveryDate) {
        showToast('❌ Zaruri fields bharen', 'error');
        btn.disabled = false;
        btn.textContent = '📋 Order Mehfooz Karain';
        return;
    }

    try {
        let finalDesc = description;
        if (kapraDetail) finalDesc = finalDesc ? `${finalDesc} (Kapra: ${kapraDetail})` : `Kapra: ${kapraDetail}`;

        const { data: order, error: orderErr } = await db.from('orders').insert({
            customer_id: customerId,
            item_type: itemType,
            quantity,
            description: finalDesc || null,
            is_shop_cloth: kapraFrom === 'shop',
            stitching_rate: silaiRate,
            cloth_rate: kapraRate,
            advance_paid: advancePaid,
            status: 'pending',
            delivery_date: deliveryDate,
            karigar_id: karigarId
        }).select().single();

        if (orderErr) throw orderErr;

        if (advancePaid > 0) {
            await db.from('khata_entries').insert({
                customer_id: customerId,
                order_id: order.id,
                type: 'wasoli',
                amount: advancePaid,
                description: `Order ${order.order_number || ''} peshgi`
            });
        }

        const remaining = totalAmount - advancePaid;
        if (remaining > 0) {
            await db.from('khata_entries').insert({
                customer_id: customerId,
                order_id: order.id,
                type: 'udaar',
                amount: remaining,
                description: `Order ${order.order_number || ''} udaar`
            });
        }

        showToast(`✅ Order ${order.order_number || ''} saved!`);
        navigate(`/orders/${order.id}`);
    } catch (err) {
        console.error(err);
        showToast('❌ Error: ' + err.message, 'error');
        btn.disabled = false;
        btn.textContent = '📋 Order Mehfooz Karain';
    }
};

// --------------- ORDER DETAIL ---------------
async function renderOrderDetail(container, params) {
    container.innerHTML = `<div class="page">${renderSpinner()}</div>`;

    try {
        const { data: o, error } = await db.from('orders')
            .select('*, customers(name, phone, balance), karigars(name)')
            .eq('id', params.id).single();
        if (error) throw error;

        const remaining = (o.total_amount || 0) - (o.advance_paid || 0);
        const overdue = isOverdue(o.delivery_date, o.status);
        const nextStatus = getNextStatus(o.status);
        const nextBtn = getNextStatusButton(o.status);

        container.innerHTML = `
      <div class="page page-with-bottom-nav">
        <!-- Detail Header -->
        <div class="dashboard-header" style="background:var(--primary-gradient);padding-bottom:60px">
          <div class="flex-between">
            <button class="back-btn btn-outline" style="border:none;background:none;color:white;font-size:24px;padding:0;width:auto;box-shadow:none" onclick="navigate('/orders')">←</button>
            <button class="btn btn-sm btn-red" onclick="deleteOrder('${o.id}')" style="width:auto;padding:8px">🗑️</button>
          </div>
          <h2 style="color:white;margin-top:10px">Order #${o.order_number || ''}</h2>
          <div style="opacity:0.9;color:white">${o.customers?.name || ''}</div>
        </div>

        <div style="margin-top:-40px;padding:0 20px">
          <!-- Status Pipeline Card -->
          <div class="card mb-3">
            <div class="pipeline">
              ${renderPipeline(o.status)}
            </div>
            <div class="text-center mt-4">
               ${getStatusBadge(o.status)}
            </div>
          </div>

          <!-- Order Info -->
          <div class="card mb-3">
            <div class="flex-between mb-3">
               <span class="text-secondary font-bold">Cheez</span>
               <span class="font-bold">${getItemTypeLabel(o.item_type)} × ${o.quantity}</span>
            </div>
             <div class="flex-between mb-3">
               <span class="text-secondary font-bold">Silai Rate</span>
               <span>${formatRs(o.stitching_rate)}</span>
            </div>
             <div style="height:1px;background:#F1F5F9;margin:10px 0"></div>
             <div class="flex-between mb-2">
               <span class="font-bold">Kul Raqam</span>
               <span class="font-bold text-lg">${formatRs(o.total_amount)}</span>
            </div>
             <div class="flex-between mb-2">
               <span class="text-success font-bold">Peshgi</span>
               <span class="text-success font-bold">${formatRs(o.advance_paid)}</span>
            </div>
             <div class="flex-between">
               <span class="text-danger font-bold">Baqi</span>
               <span class="text-danger font-bold">${formatRs(remaining)}</span>
            </div>
          </div>

          <!-- Actions -->
           <div class="grid-2 mb-3">
             <button class="btn btn-outline" onclick="printOrderReceipt(window._currentOrder)">🖨️ Print</button>
             <button class="btn btn-green" onclick="shareWhatsApp('${o.id}')">📱 WhatsApp</button>
           </div>

           ${nextBtn ? `
            <button class="btn ${nextBtn.class} mb-3" onclick="updateOrderStatus('${o.id}', '${nextStatus}', '${o.customer_id}')">
              ${nextBtn.label}
            </button>` : ''}
            
        </div>
      </div>`;

        window._currentOrder = o;
    } catch (err) {
        console.error(err);
        container.innerHTML = '<div class="card p-4 text-center">❌ Not Found</div>';
    }
}

function renderPipeline(currentStatus) {
    const steps = [
        { key: 'pending', label: 'Pending', icon: '⏳' },
        { key: 'cutting', label: 'Cutting', icon: '✂️' },
        { key: 'stitching', label: 'Silaai', icon: '🧵' },
        { key: 'finishing', label: 'Finishing', icon: '🔧' },
        { key: 'ready', label: 'Tayyar', icon: '✅' },
        { key: 'delivered', label: 'Delivered', icon: '📦' }
    ];

    const currentIdx = steps.findIndex(s => s.key === currentStatus);
    let html = '';

    steps.forEach((step, i) => {
        const cls = i < currentIdx ? 'completed' : i === currentIdx ? 'current' : '';
        html += `
      <div class="pipeline-step ${cls}">
        <div class="step-dot">${i < currentIdx ? '✓' : step.icon}</div>
        <div style="font-size:10px;margin-top:4px;font-weight:700;opacity:0.8">${step.label}</div>
      </div>`;
        if (i < steps.length - 1) {
            html += `<div class="pipeline-line ${i < currentIdx ? 'completed' : ''}"></div>`;
        }
    });

    return html;
}

// ... existing helpers ...
window.updateOrderStatus = async function (orderId, newStatus, customerId) {
    // ... same logic as before ...
    if (newStatus === 'delivered' && customerId) {
        try {
            const { data: cust } = await db.from('customers').select('balance').eq('id', customerId).single();
            if (cust && Number(cust.balance) > 0) {
                const collectBalance = await showConfirm(
                    `Baqi Rs ${Number(cust.balance).toLocaleString('en-PK')} wasool karain?`,
                    null, 'Haan, Wasool Karain', 'btn-green'
                );
                if (collectBalance) {
                    await db.from('khata_entries').insert({
                        customer_id: customerId,
                        type: 'wasoli',
                        amount: Number(cust.balance),
                        description: 'Delivery pe wasoli'
                    });
                }
            }
        } catch (err) { console.error(err); }
    }

    try {
        const updateData = { status: newStatus };
        if (newStatus === 'delivered') updateData.delivered_at = new Date().toISOString();
        const { error } = await db.from('orders').update(updateData).eq('id', orderId);
        if (error) throw error;
        showToast('✅ Status update ho gaya!');
        navigate(`/orders/${orderId}`);
    } catch (err) {
        console.error(err);
        showToast('❌ Ghalti ho gayi', 'error');
    }
};

window.deleteOrder = async function (id) {
    if (!await showConfirm('⚠️ Order delete karain?')) return;
    try {
        const { error } = await db.from('orders').delete().eq('id', id);
        if (error) throw error;
        showToast('🗑️ Deleted');
        navigate('/orders');
    } catch (err) { console.error(err); }
};

window.shareWhatsApp = function (orderId) {
    const o = window._currentOrder;
    if (!o) return;
    const remaining = (o.total_amount || 0) - (o.advance_paid || 0);
    const receipt = `✂️ *DARZI KHATA*\nCard #${o.order_number}\n${getItemTypeLabel(o.item_type)}\nBaqi: ${formatRs(remaining)}`;
    const phone = o.customers?.phone?.replace(/^0/, '92') || '';
    window.open(`https://wa.me/${phone}?text=${encodeURIComponent(receipt)}`, '_blank');
};
