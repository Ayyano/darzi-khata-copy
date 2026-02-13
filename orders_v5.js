// =============================================
// ORDERS MODULE v5 (Fixed Schema + Debugging + Receipt)
// =============================================
console.log('Orders Module v5 Loaded');

function initOrderRoutes() {
    registerRoute('/orders', renderOrderList);
    registerRoute('/orders/new', renderNewOrder);
    registerRoute('/orders/:id', renderOrderDetail);
}

// --------------- ORDER LIST ---------------
async function renderOrderList(container) {
    container.innerHTML = `
    <div class="page">
      <div class="page-header">
        <h1>✂️ Orders</h1>
      </div>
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
      <button class="fab" onclick="navigate('/orders/new')">+</button>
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
        <div class="empty-state">
          <div class="empty-icon">✂️</div>
          <div class="empty-text">Abhi koi order nahi hai</div>
        </div>`;
            return;
        }

        listEl.innerHTML = data.map(o => {
            const overdue = isOverdue(o.delivery_date, o.status);
            const today = isToday(o.delivery_date);
            let dateInfo = '';
            if (overdue) dateInfo = '<span class="overdue">⚠️ Waqt guzar gaya!</span>';
            else if (today && o.status !== 'delivered') dateInfo = '<span class="today-delivery">📅 Aaj deliver karna hai!</span>';
            else dateInfo = `<span style="font-size:12px;color:var(--text-muted)">📅 ${formatDateShort(o.delivery_date)}</span>`;

            return `
        <div class="order-card" onclick="navigate('/orders/${o.id}')">
          <div class="order-top">
            <span class="order-number">${o.order_number || ''}</span>
            ${getStatusBadge(o.status)}
          </div>
          <div class="order-customer">${o.customers?.name || ''}</div>
          <div class="order-meta">${getItemTypeLabel(o.item_type)} × ${o.quantity || 1}${o.karigars?.name ? ` • 👷 ${o.karigars.name}` : ''}</div>
          <div class="order-bottom">
            <span class="order-amount">${formatRs(o.total_amount)}</span>
            ${dateInfo}
          </div>
        </div>`;
        }).join('');
    } catch (err) {
        console.error('Load orders error:', err);
        listEl.innerHTML = '<div class="empty-state"><div class="empty-text">❌ Ghalti ho gayi</div></div>';
    }
}

// --------------- NEW ORDER ---------------
async function renderNewOrder(container) {
    // Check if customer pre-selected from URL
    const urlParams = new URLSearchParams(window.location.hash.split('?')[1] || '');
    const preSelectedCustomer = urlParams.get('customer');

    container.innerHTML = `
    <div class="page">
      <div class="page-header">
        <button class="back-btn" onclick="navigate('/orders')">←</button>
        <h1>📋 Naya Order</h1>
      </div>
      <form id="new-order-form" onsubmit="saveOrder(event)">
        <div class="form-group">
          <label class="form-label">👤 Grahak Chunain *</label>
          <select class="form-input" id="order-customer" required onchange="onOrderCustomerChange()">
            <option value="">-- Grahak Chunain --</option>
          </select>
          <div id="order-customer-balance" style="margin-top:4px;font-size:13px"></div>
        </div>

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

        <div class="form-group">
          <label class="form-label">🔢 Tadaad</label>
          <input type="number" class="form-input" id="order-quantity" value="1" min="1" onchange="calculateOrderTotal()">
        </div>

        <div class="form-group">
          <label class="form-label">📝 Tafseelaat (Ikhtiyari)</label>
          <textarea class="form-input" id="order-description" placeholder="maslan: collar band, side pocket, front design..."></textarea>
        </div>

        <div class="form-group">
          <label class="form-label">🧶 Kapra</label>
          <div class="radio-group" id="kapra-options">
            <div class="radio-option selected" onclick="selectKapra('customer')">
              <div class="radio-dot"></div>
              <span>Grahak Ka Kapra</span>
            </div>
            <div class="radio-option" onclick="selectKapra('shop')">
              <div class="radio-dot"></div>
              <span>Shop Ka Kapra</span>
            </div>
          </div>
          <div id="kapra-shop-fields" class="hidden mt-3">
            <div class="form-group">
              <label class="form-label">Kapra Detail</label>
              <input type="text" class="form-input" id="order-kapra-detail" placeholder="Kapra ka naam / colour">
            </div>
            <div class="form-group">
              <label class="form-label">Kapra Rate (Rs)</label>
              <input type="number" class="form-input" id="order-kapra-rate" value="0" min="0" onchange="calculateOrderTotal()">
            </div>
          </div>
        </div>

        <div class="form-group">
          <label class="form-label">💰 Silai Ka Rate (Rs) *</label>
          <input type="number" class="form-input" id="order-silai-rate" placeholder="maslan 2500" required onchange="calculateOrderTotal()">
        </div>

        <div class="card" style="background:var(--bg);margin-bottom:16px" id="order-total-card">
          <div class="flex-between">
            <span style="font-weight:600;color:var(--text-secondary)">Kul Raqam</span>
            <span style="font-weight:800;font-size:20px" id="order-total-display">Rs 0</span>
          </div>
        </div>

        <div class="form-group">
          <label class="form-label">💵 Peshgi (Advance) Rs</label>
          <input type="number" class="form-input" id="order-advance" value="0" min="0" onchange="calculateOrderTotal()">
          <div id="order-remaining" style="margin-top:4px;font-size:13px;font-weight:600"></div>
        </div>

        <div class="form-group">
          <label class="form-label">📅 Delivery Ki Tareekh *</label>
          <input type="date" class="form-input" id="order-delivery-date" required min="${new Date().toISOString().split('T')[0]}">
        </div>

        <div class="form-group">
          <label class="form-label">👷 Karigar Lagayein (Ikhtiyari)</label>
          <select class="form-input" id="order-karigar">
            <option value="">-- Karigar Chunain --</option>
          </select>
        </div>

        <button type="submit" class="btn btn-primary" id="order-save-btn">
          📋 Order Mehfooz Karain
        </button>
      </form>
    </div>`;

    // Load customers for dropdown
    loadOrderCustomers(preSelectedCustomer);
    loadOrderKarigars();

    window._orderKapraFrom = 'customer';
}

async function loadOrderCustomers(preSelected) {
    try {
        const { data } = await db.from('customers').select('id, name, phone, balance')
            .order('name');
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
    } catch (err) { console.error(err); }

    const sel = document.getElementById('order-karigar');
    if (sel) {
        // Add "Add New" option at the end
        const newOpt = document.createElement('option');
        newOpt.value = 'new';
        newOpt.textContent = '➕ Naya Karigar...';
        newOpt.style.fontWeight = 'bold';
        newOpt.style.color = 'var(--primary)';
        sel.appendChild(newOpt);

        // Add change listener
        sel.onchange = function () {
            if (this.value === 'new') {
                navigate('/karigar/new');
            }
        };
    }
}

window.onOrderCustomerChange = async function () {
    const id = document.getElementById('order-customer').value;
    const el = document.getElementById('order-customer-balance');
    if (!id || !el) { if (el) el.innerHTML = ''; return; }

    try {
        const { data } = await db.from('customers').select('balance').eq('id', id).single();
        if (data) {
            const bal = Number(data.balance) || 0;
            if (bal > 0) el.innerHTML = `<span style="color:var(--red);font-weight:600">Baqi Udaar: ${formatRs(bal)}</span>`;
            else el.innerHTML = `<span style="color:var(--green);font-weight:600">✅ Clear</span>`;
        }
    } catch (err) { console.error(err); }
};

window.selectKapra = function (type) {
    window._orderKapraFrom = type;
    const options = document.querySelectorAll('#kapra-options .radio-option');
    options[0].classList.toggle('selected', type === 'customer');
    options[1].classList.toggle('selected', type === 'shop');
    document.getElementById('kapra-shop-fields').classList.toggle('hidden', type === 'customer');
    calculateOrderTotal();
};

window.calculateOrderTotal = function () {
    const silai = parseFloat(document.getElementById('order-silai-rate')?.value) || 0;
    const kapra = window._orderKapraFrom === 'shop' ?
        (parseFloat(document.getElementById('order-kapra-rate')?.value) || 0) : 0;
    const qty = parseInt(document.getElementById('order-quantity')?.value) || 1;
    const advance = parseFloat(document.getElementById('order-advance')?.value) || 0;

    const total = (silai + kapra) * qty;
    const remaining = total - advance;

    document.getElementById('order-total-display').textContent = formatRs(total);

    const remEl = document.getElementById('order-remaining');
    if (remEl) {
        if (advance > 0) {
            remEl.innerHTML = `<span style="color:${remaining > 0 ? 'var(--red)' : 'var(--green)'}">Baqi: ${formatRs(remaining)}</span>`;
        } else {
            remEl.innerHTML = '';
        }
    }
};

window.saveOrder = async function (event) {
    event.preventDefault();
    const btn = document.getElementById('order-save-btn');
    btn.disabled = true;
    btn.textContent = 'Mehfooz ho raha hai...';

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
        if (kapraDetail) {
            finalDesc = finalDesc ? `${finalDesc} (Kapra: ${kapraDetail})` : `Kapra: ${kapraDetail}`;
        }

        // Insert order (FIXED: Removing invalid columns)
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
            // REMOVED: kapra_from, kapra_detail, order_date, total_amount
        }).select().single();

        if (orderErr) throw orderErr;

        // Create khata entries
        if (advancePaid > 0) {
            await db.from('khata_entries').insert({
                customer_id: customerId,
                order_id: order.id,
                type: 'wasoli',
                amount: advancePaid,
                description: `Order ${order.order_number || ''} ki peshgi`
            });
        }

        const remaining = totalAmount - advancePaid;
        if (remaining > 0) {
            await db.from('khata_entries').insert({
                customer_id: customerId,
                order_id: order.id,
                type: 'udaar',
                amount: remaining,
                description: `Order ${order.order_number || ''} - ${getItemTypeLabel(itemType)} ki silai`
            });
        }

        showToast(`✅ Order ${order.order_number || ''} daakhil ho gaya!`);
        navigate(`/orders/${order.id}`);
    } catch (err) {
        console.error('Save order error:', err);
        // DETAILED ERROR TOAST
        showToast('❌ Error: ' + (err.message || JSON.stringify(err)), 'error');
        // ALERT FOR DEBUGGING
        alert('Debugging Error:\n' + JSON.stringify(err, null, 2));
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
      <div class="page" style="padding-top:0">
        <div class="detail-header">
          <div style="display:flex;justify-content:space-between;align-items:flex-start">
            <button class="back-btn" onclick="navigate('/orders')" style="color:white;margin-left:-8px">←</button>
            <button class="back-btn" onclick="deleteOrder('${o.id}')" style="color:white;font-size:18px">🗑️</button>
          </div>
          <h2>Order ${o.order_number || ''}</h2>
          <div class="subtitle">${o.customers?.name || ''} • ${o.customers?.phone || ''}</div>
        </div>

        <!-- Status Pipeline -->
        <div class="card mb-3">
          <div class="pipeline">
            ${renderPipeline(o.status)}
          </div>
        </div>

        <!-- Order Info -->
        <div class="card mb-3">
          <div class="info-row">
            <span class="info-label">Grahak</span>
            <span class="info-value">${o.customers?.name || ''}</span>
          </div>
          ${o.customers?.phone ? `
          <div class="info-row">
            <span class="info-label">Phone</span>
            <div style="display:flex;gap:8px;align-items:center">
              <span class="info-value">${o.customers.phone}</span>
              <a href="tel:${o.customers.phone}" class="contact-btn call" style="font-size:12px">📞</a>
              <a href="https://wa.me/${o.customers.phone.replace(/^0/, '92')}" target="_blank" class="contact-btn whatsapp" style="font-size:12px">📱</a>
            </div>
          </div>` : ''}
          <div class="info-row">
            <span class="info-label">Cheez</span>
            <span class="info-value">${getItemTypeLabel(o.item_type)} × ${o.quantity || 1}</span>
          </div>
          ${o.description ? `
          <div class="info-row">
            <span class="info-label">Tafseelaat</span>
            <span class="info-value">${o.description}</span>
          </div>` : ''}
          <div class="info-row">
            <span class="info-label">Kapra</span>
            <span class="info-value">${o.is_shop_cloth ? 'Shop Ka' : 'Grahak Ka'}</span>
          </div>
          <div class="info-row">
            <span class="info-label">Silai Rate</span>
            <span class="info-value">${formatRs(o.silai_rate)}</span>
          </div>
          ${o.kapra_rate > 0 ? `
          <div class="info-row">
            <span class="info-label">Kapra Rate</span>
            <span class="info-value">${formatRs(o.kapra_rate)}</span>
          </div>` : ''}
          <div class="info-row">
            <span class="info-label" style="font-weight:700">Kul Raqam</span>
            <span class="info-value" style="font-size:18px;color:var(--text)">${formatRs(o.total_amount)}</span>
          </div>
          <div class="info-row">
            <span class="info-label">Peshgi</span>
            <span class="info-value text-green">${formatRs(o.advance_paid)}</span>
          </div>
          <div class="info-row">
            <span class="info-label">Baqi</span>
            <span class="info-value ${remaining > 0 ? 'text-red' : 'text-green'}">${formatRs(remaining)}</span>
          </div>
          <div class="info-row">
            <span class="info-label">Order Date</span>
            <span class="info-value">${formatDateShort(o.created_at)}</span>
          </div>
          <div class="info-row">
            <span class="info-label">Delivery Date</span>
            <span class="info-value ${overdue ? 'text-red' : ''}">${formatDateShort(o.delivery_date)} ${overdue ? '⚠️' : ''}</span>
          </div>
          <div class="info-row">
            <span class="info-label">Karigar</span>
            <span class="info-value">${o.karigars?.name || 'Assign nahi hua'}</span>
          </div>
        </div>

        <!-- Action Buttons -->
        <div style="display:flex;flex-direction:column;gap:10px">
          ${nextBtn ? `
            <button class="btn ${nextBtn.class}" onclick="updateOrderStatus('${o.id}', '${nextStatus}', '${o.customer_id}')">
              ${nextBtn.label}
            </button>` :
                (o.status === 'delivered' ? '<div class="card text-center" style="padding:16px;color:var(--green);font-weight:700">✅ Deliver ho chuka hai</div>' : '')}

          <div class="grid-3">
             <button class="btn btn-outline" style="border-color:var(--primary);color:var(--primary)"
               onclick="printOrderReceipt(window._currentOrder)">
               🖨️ Print
             </button>
            <button class="btn btn-outline" onclick="generateReceipt('${o.id}')">📄 Text</button>
            <button class="btn btn-outline" onclick="shareWhatsApp('${o.id}')">📱 WA</button>
          </div>

          <button class="btn btn-outline text-red" onclick="deleteOrder('${o.id}')" style="border-color:var(--red);color:var(--red)">
            🗑️ Order Mitao
          </button>
        </div>
      </div>`;

        // Store order data for receipt
        window._currentOrder = o;
    } catch (err) {
        console.error(err);
        container.innerHTML = '<div class="page"><div class="empty-state"><div class="empty-text">❌ Order nahi mila</div></div></div>';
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
        <div class="step-label">${step.label}</div>
      </div>`;
        if (i < steps.length - 1) {
            html += `<div class="pipeline-line ${i < currentIdx ? 'completed' : ''}"></div>`;
        }
    });

    return html;
}

window.updateOrderStatus = async function (orderId, newStatus, customerId) {
    // If delivering, check for remaining balance
    if (newStatus === 'delivered' && customerId) {
        try {
            const { data: cust } = await db.from('customers').select('balance').eq('id', customerId).single();
            if (cust && Number(cust.balance) > 0) {
                const collectBalance = await showConfirm(
                    `Baqi Rs ${Number(cust.balance).toLocaleString('en-PK')} wasool karain?`,
                    null, 'Haan, Wasool Karain', 'btn-green'
                );
                if (collectBalance) {
                    // Create wasoli entry for remaining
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
        if (newStatus === 'delivered') {
            updateData.delivered_at = new Date().toISOString();
        }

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
    const confirmed = await showConfirm('⚠️ Kya aap waqai mitana chahte hain? Yeh wapas nahi aayega!');
    if (!confirmed) return;

    try {
        const { error } = await db.from('orders').delete().eq('id', id);
        if (error) throw error;
        showToast('🗑️ Order mit gaya!');
        navigate('/orders');
    } catch (err) {
        console.error(err);
        showToast('❌ Ghalti ho gayi', 'error');
    }
};

window.generateReceipt = function (orderId) {
    const o = window._currentOrder;
    if (!o) return;

    const remaining = (o.total_amount || 0) - (o.advance_paid || 0);
    const receipt = `
━━━━━━━━━━━━━━━━
  ✂️ DARZI KHATA
━━━━━━━━━━━━━━━━
Order: ${o.order_number || ''}
Tareekh: ${formatDateShort(o.created_at)}
Grahak: ${o.customers?.name || ''}
Phone: ${o.customers?.phone || ''}
━━━━━━━━━━━━━━━━
${getItemTypeLabel(o.item_type)} × ${o.quantity || 1}
Silai: ${formatRs(o.silai_rate)}
${o.kapra_rate > 0 ? `Kapra: ${formatRs(o.kapra_rate)}` : ''}
━━━━━━━━━━━━━━━━
Kul Raqam: ${formatRs(o.total_amount)}
Peshgi: ${formatRs(o.advance_paid)}
Baqi: ${formatRs(remaining)}
━━━━━━━━━━━━━━━━
Delivery: ${formatDateShort(o.delivery_date)}
Haalat: ${o.status}
━━━━━━━━━━━━━━━━
Shukriya! Phir Aayein 🙏`.trim();

    // Try native share, fallback to copy
    if (navigator.share) {
        navigator.share({ title: 'Darzi Khata Raseed', text: receipt }).catch(() => { });
    } else {
        navigator.clipboard.writeText(receipt).then(() => {
            showToast('📋 Raseed copy ho gayi!');
        }).catch(() => {
            // Fallback: show in alert
            alert(receipt);
        });
    }
};

window.shareWhatsApp = function (orderId) {
    const o = window._currentOrder;
    if (!o) return;

    const remaining = (o.total_amount || 0) - (o.advance_paid || 0);
    const receipt = `✂️ *DARZI KHATA*\n\nOrder: ${o.order_number || ''}\nGrahak: ${o.customers?.name || ''}\n${getItemTypeLabel(o.item_type)} × ${o.quantity || 1}\n\nKul Raqam: ${formatRs(o.total_amount)}\nPeshgi: ${formatRs(o.advance_paid)}\nBaqi: ${formatRs(remaining)}\n\nDelivery: ${formatDateShort(o.delivery_date)}\n\nShukriya! 🙏`;

    const phone = o.customers?.phone?.replace(/^0/, '92') || '';
    window.open(`https://wa.me/${phone}?text=${encodeURIComponent(receipt)}`, '_blank');
};
