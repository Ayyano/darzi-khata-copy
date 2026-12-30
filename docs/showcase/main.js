(() => {
  const canvas = document.getElementById("scene");
  const ctx = canvas.getContext("2d");

  const NODES = [
    {
      id: "db",
      label: "Supabase DB",
      badge: "CORE BACKEND",
      file: "db_schema.sql · 150 lines · 5.24 KB",
      routes: "PostgreSQL + Views",
      detail: "on_khata_entry_created",
      desc: "6 tables (customers, measurements, karigars, orders, khata_entries, karigar_payments), 2 views (dashboard_stats, today_deliveries), and automatic PL/pgSQL balance sync trigger.",
      color: "#51cf66",
      x: 0, y: 0, z: 0, r: 44
    },
    {
      id: "dashboard",
      label: "Dashboard",
      badge: "PAGE MODULE",
      file: "dashboard.js · 184 lines · 6.75 KB",
      routes: "/",
      detail: "dashboard_stats view",
      desc: "Displays Aaj Ki Wasoli, Total Udaar, today's deliveries, and the 5 most recent udaar entries with Claymorphism skeleton loading.",
      color: "#4f7cff",
      x: -210, y: -90, z: 40, r: 30
    },
    {
      id: "customers",
      label: "Grahak & Naap",
      badge: "PAGE MODULE",
      file: "customers.js · 422 lines · 18.5 KB",
      routes: "/grahak, /grahak/:id",
      detail: "10-field naap forms",
      desc: "Debounced search (300ms), Postgres 23505 duplicate phone handling, tel:/wa.me actions, and dedicated shalwar_kameez / kurta_pajama measurement forms.",
      color: "#4f7cff",
      x: -185, y: 95, z: -65, r: 32
    },
    {
      id: "orders",
      label: "Orders v6",
      badge: "ACTIVE MODULE",
      file: "orders_v6.js · 583 lines · 23.8 KB",
      routes: "/orders, /orders/new",
      detail: "6-stage pipeline",
      desc: "Active orders module loaded by index.html. Tracks pending → cutting → stitching → finishing → ready → delivered with shop cloth pricing and karigar assignment.",
      color: "#ff922b",
      x: 195, y: -85, z: -45, r: 34
    },
    {
      id: "khata",
      label: "Khata Ledger",
      badge: "LEDGER MODULE",
      file: "khata.js · 347 lines · 14.3 KB",
      routes: "/khata, /khata/:id",
      detail: "udaar / wasoli",
      desc: "Splits customers into pending udaar and clear balances, inserts ledger entries that fire the DB balance trigger, and builds Pakistani wa.me links.",
      color: "#ff6b6b",
      x: 190, y: 90, z: 75, r: 32
    },
    {
      id: "karigars",
      label: "Karigars",
      badge: "WORKER MODULE",
      file: "karigars.js · 256 lines · 11.1 KB",
      routes: "/karigar, /karigar/:id",
      detail: "salary / per_piece",
      desc: "Manages tailor worker specialties (gents, ladies, coat_pant, all), assigned orders, and payment history (Tankhwah, Per Piece, Peshgi, Bonus).",
      color: "#9775fa",
      x: 10, y: -150, z: 120, r: 28
    },
    {
      id: "reports",
      label: "Reports",
      badge: "ANALYTICS MODULE",
      file: "reports.js · 173 lines · 7.11 KB",
      routes: "/report",
      detail: "CSS bar chart",
      desc: "Date-range tabs (today, week, month, all) summarizing revenue, wasoli, udaar, top 5 udaar customers, and monthly karigar payments.",
      color: "#69db7c",
      x: -25, y: 155, z: 105, r: 27
    },
    {
      id: "receipt",
      label: "80mm Receipt",
      badge: "UTILITY MODULE",
      file: "receipt.js · 121 lines · 4.34 KB",
      routes: "window.printOrderReceipt",
      detail: "@media print popup",
      desc: "Client-side thermal receipt generator with remaining balance calculation and auto-print. Uses placeholder shop metadata that should be customized.",
      color: "#ffa94d",
      x: 240, y: 5, z: -130, r: 26
    }
  ];

  const EDGES = [
    ["dashboard", "db"], ["customers", "db"], ["orders", "db"],
    ["khata", "db"], ["karigars", "db"], ["reports", "db"],
    ["orders", "receipt"], ["orders", "khata"], ["customers", "orders"], ["karigars", "orders"]
  ];

  const nodeById = Object.fromEntries(NODES.map(n => [n.id, n]));
  const particles = EDGES.map((e, i) => ({ edge: e, t: (i * 0.17) % 1, speed: 0.0045 + (i % 3) * 0.0014 }));

  let rotY = -0.35;
  let rotX = 0.22;
  let zoom = 1.0;
  let autoRotate = true;
  let selectedId = "db";
  let dragging = false;
  let lastX = 0, lastY = 0;
  let projectedCache = [];

  function resize() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = canvas.clientWidth * dpr;
    canvas.height = canvas.clientHeight * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  function project(x, y, z) {
    const cosY = Math.cos(rotY), sinY = Math.sin(rotY);
    const cosX = Math.cos(rotX), sinX = Math.sin(rotX);
    const x1 = x * cosY - z * sinY;
    const z1 = x * sinY + z * cosY;
    const y2 = y * cosX - z1 * sinX;
    const z2 = y * sinX + z1 * cosX;
    const fov = 720 * zoom;
    const dist = 620 + z2;
    const scale = fov / Math.max(180, dist);
    const cx = canvas.clientWidth / 2 - (window.innerWidth > 780 ? 110 : 0);
    const cy = canvas.clientHeight / 2;
    return { sx: cx + x1 * scale, sy: cy + y2 * scale, scale, depth: z2 };
  }

  function updateInspector(node) {
    document.getElementById("ins-badge").textContent = node.badge;
    document.getElementById("ins-title").textContent = node.label;
    document.getElementById("ins-file").textContent = node.file;
    document.getElementById("ins-desc").textContent = node.desc;
    document.getElementById("ins-routes").textContent = node.routes;
    document.getElementById("ins-detail").textContent = node.detail;
  }

  function draw() {
    const w = canvas.clientWidth;
    const h = canvas.clientHeight;
    ctx.clearRect(0, 0, w, h);

    if (autoRotate && !dragging) rotY += 0.0032;

    // Project all nodes
    const projected = NODES.map(n => ({ node: n, p: project(n.x, n.y, n.z) }));
    const pMap = Object.fromEntries(projected.map(item => [item.node.id, item.p]));
    projectedCache = projected;

    // Subtle stitched ledger base ring
    ctx.save();
    ctx.strokeStyle = "rgba(107, 155, 255, 0.16)";
    ctx.lineWidth = 1.5;
    ctx.setLineDash([8, 6]);
    ctx.beginPath();
    for (let i = 0; i <= 48; i++) {
      const a = (i / 48) * Math.PI * 2;
      const pt = project(Math.cos(a) * 265, 18, Math.sin(a) * 210);
      if (i === 0) ctx.moveTo(pt.sx, pt.sy);
      else ctx.lineTo(pt.sx, pt.sy);
    }
    ctx.stroke();
    ctx.restore();

    // Draw edges
    EDGES.forEach(([a, b]) => {
      const pa = pMap[a], pb = pMap[b];
      ctx.save();
      ctx.strokeStyle = (a === selectedId || b === selectedId)
        ? "rgba(139, 171, 255, 0.72)"
        : "rgba(148, 163, 184, 0.28)";
      ctx.lineWidth = (a === selectedId || b === selectedId) ? 2.2 : 1.3;
      ctx.setLineDash([6, 5]);
      ctx.beginPath();
      ctx.moveTo(pa.sx, pa.sy);
      ctx.lineTo(pb.sx, pb.sy);
      ctx.stroke();
      ctx.restore();
    });

    // Draw animated data-flow particles
    particles.forEach(pt => {
      pt.t = (pt.t + pt.speed) % 1;
      const pa = pMap[pt.edge[0]], pb = pMap[pt.edge[1]];
      const x = pa.sx + (pb.sx - pa.sx) * pt.t;
      const y = pa.sy + (pb.sy - pa.sy) * pt.t;
      ctx.beginPath();
      ctx.fillStyle = nodeById[pt.edge[0]].color;
      ctx.arc(x, y, 3.2, 0, Math.PI * 2);
      ctx.fill();
    });

    // Depth sort back-to-front
    projected.sort((a, b) => b.p.depth - a.p.depth);

    projected.forEach(({ node, p }) => {
      const radius = node.r * p.scale;
      const isSelected = node.id === selectedId;

      // Outer glow
      const grad = ctx.createRadialGradient(p.sx, p.sy, radius * 0.2, p.sx, p.sy, radius * 1.9);
      grad.addColorStop(0, node.color + (isSelected ? "66" : "38"));
      grad.addColorStop(1, "rgba(9,15,29,0)");
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.arc(p.sx, p.sy, radius * 1.9, 0, Math.PI * 2);
      ctx.fill();

      // Node sphere/tile
      ctx.fillStyle = node.color;
      ctx.beginPath();
      ctx.arc(p.sx, p.sy, radius, 0, Math.PI * 2);
      ctx.fill();

      // Highlight ring
      ctx.lineWidth = isSelected ? 3 : 1.5;
      ctx.strokeStyle = isSelected ? "#ffffff" : "rgba(255,255,255,0.45)";
      ctx.stroke();

      // Label pill
      const fontSize = Math.max(10, Math.round(12 * p.scale));
      ctx.font = `700 ${fontSize}px Inter, -apple-system, sans-serif`;
      const tw = ctx.measureText(node.label).width;
      const lx = p.sx - tw / 2 - 8;
      const ly = p.sy + radius + 8;
      ctx.fillStyle = "rgba(9, 15, 29, 0.85)";
      ctx.strokeStyle = isSelected ? node.color : "rgba(148,163,184,0.3)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.roundRect(lx, ly, tw + 16, fontSize + 10, 7);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = "#f8fafc";
      ctx.fillText(node.label, p.sx - tw / 2, ly + fontSize + 1);
    });

    requestAnimationFrame(draw);
  }

  canvas.addEventListener("pointerdown", e => {
    dragging = true;
    lastX = e.clientX;
    lastY = e.clientY;
  });

  window.addEventListener("pointermove", e => {
    if (!dragging) return;
    rotY += (e.clientX - lastX) * 0.008;
    rotX = Math.max(-0.85, Math.min(0.85, rotX + (e.clientY - lastY) * 0.006));
    lastX = e.clientX;
    lastY = e.clientY;
  });

  window.addEventListener("pointerup", () => { dragging = false; });

  canvas.addEventListener("click", e => {
    const rect = canvas.getBoundingClientRect();
    const mx = e.clientX - rect.left;
    const my = e.clientY - rect.top;
    for (let i = projectedCache.length - 1; i >= 0; i--) {
      const { node, p } = projectedCache[i];
      const r = node.r * p.scale + 8;
      if (Math.hypot(mx - p.sx, my - p.sy) <= r) {
        selectedId = node.id;
        updateInspector(node);
        break;
      }
    }
  });

  canvas.addEventListener("wheel", e => {
    e.preventDefault();
    zoom = Math.max(0.65, Math.min(1.55, zoom - e.deltaY * 0.0008));
  }, { passive: false });

  document.getElementById("toggle-rotate").addEventListener("click", e => {
    autoRotate = !autoRotate;
    e.target.textContent = autoRotate ? "Pause Orbit" : "Resume Orbit";
  });

  document.getElementById("reset-view").addEventListener("click", () => {
    rotY = -0.35; rotX = 0.22; zoom = 1.0; selectedId = "db";
    updateInspector(nodeById.db);
  });

  window.addEventListener("resize", resize);
  resize();
  updateInspector(nodeById.db);
  draw();
})();
