// OmniAudit AI — Pure HTML/CSS/JS Frontend (14 Screens across 3 RBAC Roles)

const ICONS = {
  overview: `<svg viewBox="0 0 24 24"><path d="M4 19V10M10 19V5M16 19v-7M20 19v-4"/></svg>`,
  dossiers: `<svg viewBox="0 0 24 24"><path d="M3 7a2 2 0 0 1 2-2h5l2 2h7a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg>`,
  approvals: `<svg viewBox="0 0 24 24"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></svg>`,
  workbench: `<svg viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 15l2 2 4-4"/></svg>`,
  contracts: `<svg viewBox="0 0 24 24"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>`,
  rules: `<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9c.26.6.77 1.02 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>`,
  auditlog: `<svg viewBox="0 0 24 24"><path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg>`,
  health: `<svg viewBox="0 0 24 24"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>`,
  users: `<svg viewBox="0 0 24 24"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>`,
  referentials: `<svg viewBox="0 0 24 24"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/></svg>`
};

const ROLES = {
  analyst: {
    name: "Nadia El Fassi",
    initials: "NE",
    email: "analyst@omniaudit.local",
    defaultPage: "overview",
    nav: [
      { id: "overview", label: "Overview", icon: "overview" },
      { id: "dossiers", label: "Audit Dossiers", icon: "dossiers", dot: true },
      { id: "workbench", label: "Audit Workbench", icon: "workbench" },
      { id: "contracts", label: "Contract Library", icon: "contracts" }
    ]
  },
  approver: {
    name: "Karim Benjelloun",
    initials: "KB",
    email: "finance@omniaudit.local",
    defaultPage: "overview",
    nav: [
      { id: "overview", label: "Finance Overview", icon: "overview" },
      { id: "approvals", label: "Escalated Approvals", icon: "approvals", dot: true },
      { id: "workbench", label: "Audit Workbench", icon: "workbench" },
      { id: "rules", label: "Rules & Tolerances", icon: "rules" },
      { id: "auditlog", label: "Financial Audit Trail", icon: "auditlog" }
    ]
  },
  admin: {
    name: "Youssef Tazi",
    initials: "YT",
    email: "admin@omniaudit.local",
    defaultPage: "health",
    nav: [
      { id: "health", label: "Pipeline Health", icon: "health", dot: true },
      { id: "users", label: "Users & RBAC", icon: "users" },
      { id: "referentials", label: "Suppliers & Contracts", icon: "referentials" },
      { id: "auditlog", label: "Security Audit Journal", icon: "auditlog" }
    ]
  }
};

const state = {
  role: "analyst",
  page: "overview",
  filter: "all",
  activeDossierId: "SMOKE-DEMO-01",
  activeDocTab: "invoice",
  activeContractId: "CTR-FR-001",
  referentialTab: "suppliers",
  rulesVersion: "v1.2",
  tolerances: { pricePct: "3.0", priceAbs: "0.00", qtyPct: "5.0", epsilon: "0.02", graceDays: "0" },
  rulesHistory: [
    { version: "v1.2", by: "Karim Benjelloun", ts: "2026-12-10 09:15", params: "price=3.0%, qty=5.0%, grace=0d", reason: "Aligned with 2026 Moroccan supplier framework" },
    { version: "v1.1", by: "Karim Benjelloun", ts: "2026-11-02 14:20", params: "price=2.0%, qty=5.0%, grace=2d", reason: "Initial pilot baseline" }
  ],
  dossiers: [
    {
      id: "SMOKE-DEMO-01", supplier: "Atlas Composants SA", buyer: "Nordia Industrie SARL",
      amount: "1,375.00 EUR", contract: "CTR-FR-001", status: "Écart non justifié détecté", risk: "high",
      escalatedBy: "Nadia El Fassi", escalationNote: "+5.04% price variance exceeds 3.0% contract cap.",
      unitPrice: 12.50, poPrice: 11.90, invQty: 110, grnQty: 100, missingGrn: false, reportVer: 1,
      findings: [
        { id: "D-001", type: "price_variance", title: "Unit price +5.04% above PO", detail: "Invoiced 12.50 EUR vs PO 11.90 EUR (exceeds 3.0% contract cap).", quote: "Clause 4.2 (p. 2): La hausse annuelle résultant de la révision des prix est plafonnée à 3 % du prix unitaire en vigueur.", page: 2 },
        { id: "D-002", type: "quantity_over_po", title: "Invoiced +10 units above GRN", detail: "Invoiced 110 units vs 100 received on GRN-0342.", quote: "Article 9 (p. 4): Seules les quantités réceptionnées sont facturables.", page: 4 }
      ]
    },
    {
      id: "DOSSIER-MA-002", supplier: "Nord Équipement SA", buyer: "Tanja Agro SA",
      amount: "14,200.00 MAD", contract: "CTR-MA-002", status: "Écart non justifié détecté", risk: "critical",
      escalatedBy: "Nadia El Fassi", escalationNote: "Strict 0% price revision contract violated.",
      unitPrice: 95.00, poPrice: 88.60, invQty: 150, grnQty: 150, missingGrn: false, reportVer: 1,
      findings: [
        { id: "D-003", type: "price_variance", title: "Price increase on fixed-price contract", detail: "Invoiced 95.00 MAD vs contracted 88.60 MAD (0% revision allowed).", quote: "Article 4.1 (p. 2): Les prix sont strictement fermes et non révisables (plafond : 0 %).", page: 2 }
      ]
    },
    {
      id: "DOSSIER-MA-004", supplier: "Kasbah Informatique SA", buyer: "Tanja Agro SA",
      amount: "9,800.00 MAD", contract: "CTR-MA-004", status: "À vérifier", risk: "medium",
      escalatedBy: null, escalationNote: null,
      unitPrice: 980.00, poPrice: 980.00, invQty: 10, grnQty: 0, missingGrn: true, reportVer: 1,
      findings: [
        { id: "D-004", type: "missing_grn", title: "Missing Goods Received Note", detail: "PO and Invoice match, but no GRN is attached yet.", quote: "Section 4.4 (p. 2): Invoicing shall be strictly based on quantities validated on the GRN.", page: 2 }
      ]
    },
    {
      id: "DOSSIER-MA-001", supplier: "Argan Services SARL", buyer: "Tanja Agro SA",
      amount: "4,480.00 MAD", contract: "CTR-MA-001", status: "Conforme — à approuver", risk: "low",
      escalatedBy: null, escalationNote: null,
      unitPrice: 56.00, poPrice: 56.00, invQty: 80, grnQty: 80, missingGrn: false, reportVer: 1,
      findings: []
    }
  ],
  contracts: [
    { id: "CTR-FR-001", supplier: "Atlas Composants SA", lang: "FR", currency: "EUR", clauses: 14, validity: "2026-01-01 → 2027-12-31", sampleClause: "Clause 4.2 (p. 2): La hausse annuelle résultant de la révision des prix est plafonnée à 3 %." },
    { id: "CTR-MA-001", supplier: "Argan Services SARL", lang: "FR", currency: "MAD", clauses: 13, validity: "2026-01-01 → 2027-12-31", sampleClause: "Article 4.3 (p. 2): Toute hausse annuelle est strictement plafonnée à 3 %; TVA 20 %." },
    { id: "CTR-MA-002", supplier: "Nord Équipement SA", lang: "FR", currency: "MAD", clauses: 13, validity: "2026-01-01 → 2027-12-31", sampleClause: "Article 4.1 (p. 2): Prix unitaires strictement fermes et non révisables (0 %)." },
    { id: "CTR-MA-003", supplier: "Médina Papeterie SARL", lang: "FR", currency: "MAD", clauses: 13, validity: "2026-01-01 → 2027-12-31", sampleClause: "Article 4.2 (p. 2): Remise de volume de 5 % au-delà de 15 000 MAD HT." },
    { id: "CTR-MA-004", supplier: "Kasbah Informatique SA", lang: "EN", currency: "MAD", clauses: 13, validity: "2026-01-01 → 2027-12-31", sampleClause: "Section 4.3 (p. 2): Annual price increase capped at 2.5 %; payment 60 days." },
    { id: "CTR-MA-005", supplier: "Cèdre Logistique SARL", lang: "FR", currency: "MAD", clauses: 7, validity: "2026-01-01 → 2026-12-31", sampleClause: "Note: Contrat simplifié sans clauses de pénalités, remises ou tolérances." }
  ],
  qaHistory: [
    { q: "What is the price revision cap in CTR-FR-001?", a: "Annual price revision is capped at 3% (Clause 4.2, Page 2). Quote: 'La hausse annuelle résultant de la révision des prix est plafonnée à 3 %.'" }
  ],
  users: [
    { name: "Nadia El Fassi", email: "analyst@omniaudit.local", role: "analyst", active: true, lastLogin: "2026-12-19 08:42" },
    { name: "Karim Benjelloun", email: "finance@omniaudit.local", role: "approver", active: true, lastLogin: "2026-12-19 09:05" },
    { name: "Youssef Tazi", email: "admin@omniaudit.local", role: "admin", active: true, lastLogin: "2026-12-19 07:55" }
  ],
  suppliers: [
    { id: "SUP-001", name: "Atlas Composants SA", ice: "001122334000056", rc: "48213", currency: "EUR", contract: "CTR-FR-001" },
    { id: "SUP-MA-001", name: "Argan Services SARL", ice: "000252406843088", rc: "54812", currency: "MAD", contract: "CTR-MA-001" },
    { id: "SUP-MA-002", name: "Nord Équipement SA", ice: "000899260526324", rc: "63901", currency: "MAD", contract: "CTR-MA-002" },
    { id: "SUP-MA-003", name: "Médina Papeterie SARL", ice: "000540804513433", rc: "31945", currency: "MAD", contract: "CTR-MA-003" },
    { id: "SUP-MA-004", name: "Kasbah Informatique SA", ice: "000187419360019", rc: "88412", currency: "MAD", contract: "CTR-MA-004" },
    { id: "SUP-MA-005", name: "Cèdre Logistique SARL", ice: "000113343459516", rc: "41209", currency: "MAD", contract: "CTR-MA-005" }
  ],
  failedJobs: [
    { id: "DOSSIER-ERR-09", step: "A1 / OCR", err: "OCR_TIMEOUT: Page 2 exceeded 120s on worker-1", ts: "2026-12-19 08:12", resolved: false }
  ],
  auditLogs: [
    { ts: "2026-12-19 09:05", user: "Karim Benjelloun", role: "approver", action: "LOGIN", target: "auth", details: "Local HS256 JWT issued" },
    { ts: "2026-12-19 08:45", user: "Nadia El Fassi", role: "analyst", action: "ESCALATED", target: "SMOKE-DEMO-01", details: "Escalated +5.04% price variance to Finance Manager" },
    { ts: "2026-12-19 08:42", user: "Nadia El Fassi", role: "analyst", action: "DOSSIER_AUDITED", target: "SMOKE-DEMO-01", details: "3-way match completed (rules v1.2, risk=high)" }
  ]
};

// Utilities
function showToast(msg, kind = "ok") {
  const cls = kind === "err" ? "banner-err" : kind === "warn" ? "banner-warn" : "banner-ok";
  document.getElementById("toastArea").innerHTML = `<div class="banner ${cls}"><span>${msg}</span><button class="btn" onclick="this.parentElement.remove()">Dismiss</button></div>`;
}

function addLog(action, target, details) {
  const ts = new Date().toISOString().slice(0, 16).replace("T", " ");
  state.auditLogs.unshift({ ts, user: ROLES[state.role].name, role: state.role, action, target, details });
}

function riskPill(r) {
  if (r === "critical" || r === "high") return `<span class="pill pill-red">${r.toUpperCase()}</span>`;
  if (r === "medium") return `<span class="pill pill-amber">MEDIUM</span>`;
  return `<span class="pill pill-green">LOW</span>`;
}

function statusPill(s) {
  if (s.startsWith("Conforme")) return `<span class="pill pill-green">${s}</span>`;
  if (s.startsWith("À vérifier")) return `<span class="pill pill-amber">${s}</span>`;
  if (s.startsWith("Approved")) return `<span class="pill pill-blue">${s}</span>`;
  return `<span class="pill pill-red">${s}</span>`;
}

function openModal(html) {
  document.getElementById("modalContent").innerHTML = html;
  document.getElementById("modalBackdrop").classList.add("open");
}

function closeModal() {
  document.getElementById("modalBackdrop").classList.remove("open");
}

// Auth & Navigation
function handleLogin(e) {
  e.preventDefault();
  const email = document.getElementById("loginEmail").value.trim().toLowerCase();
  const role = email.includes("finance") ? "approver" : email.includes("admin") ? "admin" : "analyst";
  quickLogin(role);
}

function quickLogin(role) {
  document.getElementById("loginScreen").classList.add("hidden");
  document.getElementById("appShell").classList.remove("hidden");
  const rs = document.getElementById("roleSelect"); if (rs) rs.value = role;
  switchRole(role);
}

function logout() {
  document.getElementById("appShell").classList.add("hidden");
  document.getElementById("loginScreen").classList.remove("hidden");
}

function switchRole(role) {
  state.role = role;
  const r = ROLES[role];
  state.page = r.defaultPage;
  document.getElementById("userAvatar").textContent = r.initials;
  const topBtn = document.getElementById("btnTopPrimary");
  if (topBtn) topBtn.textContent = role === "admin" ? "+ Add User" : "+ New Dossier";
  renderSidebar();
  renderPage();
  showToast(`Signed in as ${r.name} (${role}).`);
}

function cycleRole() {
  const order = ["analyst", "approver", "admin"];
  const next = order[(order.indexOf(state.role) + 1) % order.length];
  const rs = document.getElementById("roleSelect"); if (rs) rs.value = next;
  switchRole(next);
}

function navigate(pageId) {
  state.page = pageId;
  renderSidebar();
  renderPage();
}

function onTopPrimaryClick() {
  if (state.role === "admin") openAddUserModal();
  else openUploadDossierModal();
}

function onSearchInput() {
  if (["dossiers", "approvals", "auditlog"].includes(state.page)) renderPage();
}

const SUBSECTIONS = {
  overview: ["Overview", "My Work", "Alerts"],
  dossiers: ["All", "In Progress", "À vérifier", "Escalated", "Completed"],
  approvals: ["Pending", "High Risk", "Critical Risk", "Escalated", "Verification"],
  workbench: ["OCR Review", "Field Corrections", "PDF Viewer"],
  contracts: ["Search Contracts", "Ask AI", "Contract Evidence"],
  rules: ["Price Tolerance", "Quantity Tolerance", "Rounding", "Version History"],
  health: ["Service Health", "Jobs Queue", "Error Logs", "Resources"],
  users: ["All Users", "Roles & Permissions", "Account Security"],
  referentials: ["Suppliers", "Contracts", "Indexing History"],
  auditlog: ["Audit Log", "Retention Policies", "Backup History"],
};

function setSubtab(tab) {
  state.subtab = tab;
  if (state.page === "dossiers") {
    const map = { "All": "all", "In Progress": "all", "À vérifier": "verify", "Escalated": "escalated", "Completed": "compliant" };
    state.filter = map[tab] || "all";
  }
  renderSidebar();
  renderPage();
}

function renderSidebar() {
  const r = ROLES[state.role];
  const sbNav = document.getElementById("sidebarNav");
  if (sbNav) {
    sbNav.innerHTML = r.nav.map(item => `
      <button class="nav-btn ${state.page === item.id ? "active" : ""}" title="${item.label}" onclick="navigate('${item.id}')">
        ${ICONS[item.icon] || ICONS.grid}
        ${item.dot ? `<span class="rail-dot"></span>` : ""}
      </button>
    `).join("");
  }
  const topNav = document.getElementById("topNavPill");
  const subs = SUBSECTIONS[state.page] || ["Overview"];
  if (!state.subtab || !subs.includes(state.subtab)) state.subtab = subs[0];
  if (topNav) {
    topNav.innerHTML = subs.map(tab => {
      const badge = (tab === "À vérifier" || tab === "Pending") ? `<span class="top-nav-badge">2</span>` : "";
      return `<button class="top-nav-item ${state.subtab === tab ? "active" : ""}" onclick="setSubtab('${tab}')">${tab}${badge}</button>`;
    }).join("");
  }
  const current = r.nav.find(x => x.id === state.page);
  document.getElementById("crumbLabel").textContent = current ? current.label : "Overview";
  const mName = document.getElementById("menuUserName");
  const mRole = document.getElementById("menuUserRole");
  const mImg = document.getElementById("topUserImg");
  if (mName) mName.textContent = r.name;
  if (mRole) mRole.textContent = state.role.charAt(0).toUpperCase() + state.role.slice(1);
  if (mImg) mImg.src = `https://api.dicebear.com/9.x/avataaars/svg?seed=${encodeURIComponent(r.name.split(" ")[0])}`;
}

function toggleTheme() {
  document.body.classList.toggle("dark");
}
function toggleUserMenu() {
  const el = document.getElementById("userMenuDropdown");
  if (el) el.classList.toggle("hidden");
}

// Page Dispatcher
function renderPage() {
  const mount = document.getElementById("pageMount");
  if (state.page === "overview") mount.innerHTML = renderOverview();
  else if (state.page === "dossiers" || state.page === "approvals") mount.innerHTML = renderDossiersPage(state.page === "approvals");
  else if (state.page === "workbench") mount.innerHTML = renderWorkbench();
  else if (state.page === "contracts") mount.innerHTML = renderContractsPage();
  else if (state.page === "rules") mount.innerHTML = renderRulesPage();
  else if (state.page === "health") mount.innerHTML = renderHealthPage();
  else if (state.page === "users") mount.innerHTML = renderUsersPage();
  else if (state.page === "referentials") mount.innerHTML = renderReferentialsPage();
  else if (state.page === "auditlog") mount.innerHTML = renderAuditLogPage();
}

// 1. Overview (Analyst & Approver)
function renderOverview() {
  const isApprover = state.role === "approver";
  const first = ROLES[state.role].name.split(" ")[0];
  const dots = Array.from({ length: 60 }, (_, i) => `<div class="dot ${i < 43 ? "on" : ""}"></div>`).join("");

  return `
    <div class="page-header">
      <div>
        <h1 class="page-title">Good morning, ${first}</h1>
        <p class="page-subtitle">109 test invoices indexed · <span class="alert-inline">${isApprover ? "2 high-risk dossiers require Finance Manager decision." : "2 escalated · 1 missing GRN."}</span></p>
      </div>
      <div style="display:flex; gap:8px;">
        <span class="pill pill-gray">Rules ${state.rulesVersion} · ±${state.tolerances.pricePct}% cap</span>
        <span class="pill pill-blue">Offline Local Mode</span>
      </div>
    </div>

    <div class="kpi-grid">
      <div class="card">
        <div class="kpi-label">${isApprover ? "Pending Escalations" : "Dossiers Processed"}</div>
        <div class="kpi-row"><div class="kpi-value tnum">${isApprover ? "2" : "109"}</div><svg width="78" height="26" viewBox="0 0 78 26"><polyline fill="none" stroke="#2563EB" stroke-width="2" points="2,20 16,17 30,19 44,12 58,10 76,4"/></svg></div>
        <span class="kpi-delta ${isApprover ? "delta-warn" : "delta-up"}">${isApprover ? "1 critical · 1 high" : "92.0% OCR accuracy"}</span>
      </div>
      <div class="card">
        <div class="kpi-label">${isApprover ? "Exposure Blocked" : "Pending Review"}</div>
        <div class="kpi-row"><div class="kpi-value tnum">${isApprover ? "15.5k" : "3"}</div><svg width="78" height="26" viewBox="0 0 78 26"><polyline fill="none" stroke="#D97706" stroke-width="2" points="2,18 16,16 30,15 44,12 58,9 76,6"/></svg></div>
        <span class="kpi-delta delta-warn">${isApprover ? "MAD + EUR variances" : "2 escalated · 1 missing GRN"}</span>
      </div>
      <div class="card">
        <div class="kpi-label">Median Audit Time</div>
        <div class="kpi-row"><div class="kpi-value tnum">2.02s</div><svg width="78" height="26" viewBox="0 0 78 26"><polyline fill="none" stroke="#2563EB" stroke-width="2" points="2,6 16,9 30,11 44,14 58,17 76,20"/></svg></div>
        <span class="kpi-delta delta-up">100% CPU OCR · 0 GB VRAM</span>
      </div>
      <div class="card">
        <div class="kpi-label">RAG Clause Recall@5</div>
        <div class="kpi-row"><div class="kpi-value tnum">100%</div><svg width="78" height="26" viewBox="0 0 78 26"><polyline fill="none" stroke="#16A34A" stroke-width="2" points="2,14 16,13 30,10 44,8 58,6 76,4"/></svg></div>
        <span class="kpi-delta delta-up">MRR 0.975 · 10 contracts</span>
      </div>
    </div>

    <div class="mid-grid">
      <div class="card">
        <div style="display:flex; justify-content:space-between; margin-bottom:10px;">
          <div><div class="card-title">Weekly Verification Volume</div><div class="card-sub">3-way matched invoices vs. straight-through compliance</div></div>
          <div style="font-size:11.5px; color:var(--text-muted);"><strong style="color:var(--text-primary);">— Total</strong> &nbsp; <strong style="color:var(--blue);">— Compliant</strong></div>
        </div>
        <svg width="100%" height="175" viewBox="0 0 640 175">
          <defs><linearGradient id="areaBlue" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#2563EB" stop-opacity="0.22"/><stop offset="100%" stop-color="#2563EB" stop-opacity="0.02"/></linearGradient></defs>
          <line x1="20" y1="145" x2="620" y2="145" stroke="#E2E8F0"/>
          <path d="M30,65 L125,38 L220,74 L315,82 L410,60 L505,118 L600,126" fill="none" stroke="#0F172A" stroke-width="2"/>
          <path d="M30,104 L125,92 L220,106 L315,110 L410,98 L505,130 L600,136 L600,145 L30,145 Z" fill="url(#areaBlue)"/>
          <path d="M30,104 L125,92 L220,106 L315,110 L410,98 L505,130 L600,136" fill="none" stroke="#2563EB" stroke-width="2.2"/>
          <g font-size="11" fill="#64748B" text-anchor="middle">
            <text x="30" y="164">Mon</text><text x="125" y="164">Tue</text><text x="220" y="164">Wed</text><text x="315" y="164">Thu</text><text x="410" y="164">Fri</text><text x="505" y="164">Sat</text><text x="600" y="164">Sun</text>
          </g>
        </svg>
      </div>

      <div class="card hero-blue">
        <div>
          <div class="card-title">Automated Verification</div>
          <div class="card-sub">71% cleared without manual math</div>
          <div class="tnum" style="font-size:32px; font-weight:700; margin-top:8px;">71% <span style="font-size:12px; font-weight:500; opacity:0.85;">straight-through</span></div>
          <div class="dot-matrix">${dots}</div>
        </div>
        <div class="hero-stats">
          <div class="hero-stat-row"><span>Cleared by 3-way match</span><strong>77</strong></div>
          <div class="hero-stat-row"><span>Escalated to Finance</span><strong>19</strong></div>
          <div class="hero-stat-row"><span>OCR field corrections</span><strong>13</strong></div>
          <div class="hero-stat-row"><span>Silent math errors</span><strong>0</strong></div>
        </div>
      </div>
    </div>

    ${isApprover ? `
    <div class="tri-grid">
      <div class="card"><div class="card-title">Discrepancies Resolved</div><div class="card-sub">Detected vs. closed this cycle</div>
        <svg width="100%" height="135" viewBox="0 0 320 135" style="margin-top:8px;">
          <g fill="#E2E8F0"><rect x="18" y="34" width="12" height="85" rx="3"/><rect x="60" y="20" width="12" height="99" rx="3"/><rect x="102" y="42" width="12" height="77" rx="3"/><rect x="144" y="48" width="12" height="71" rx="3"/><rect x="186" y="38" width="12" height="81" rx="3"/></g>
          <g fill="#2563EB"><rect x="32" y="46" width="12" height="73" rx="3"/><rect x="74" y="26" width="12" height="93" rx="3"/><rect x="116" y="34" width="12" height="85" rx="3"/><rect x="158" y="42" width="12" height="77" rx="3"/><rect x="200" y="52" width="12" height="67" rx="3"/></g>
        </svg>
      </div>
      <div class="card"><div class="card-title">Dossiers by Status</div><div class="card-sub">Queue distribution</div>
        <div style="display:flex; gap:6px; height:38px; margin:16px 0;"><div style="flex:64; background:#2563EB; border-radius:8px;"></div><div style="flex:21; background:#F59E0B; border-radius:8px;"></div><div style="flex:15; background:#CBD5E1; border-radius:8px;"></div></div>
        <div style="font-size:12.5px; display:grid; gap:6px;"><div style="display:flex; justify-content:space-between;"><span class="pill pill-blue">Compliant</span><strong>64%</strong></div><div style="display:flex; justify-content:space-between;"><span class="pill pill-amber">To Verify</span><strong>21%</strong></div><div style="display:flex; justify-content:space-between;"><span class="pill pill-red">Unjustified</span><strong>15%</strong></div></div>
      </div>
      <div class="card"><div class="card-title">Policy Compliance</div><div class="card-sub">Target 90%</div>
        <div style="text-align:center; margin:8px 0;"><svg width="170" height="96" viewBox="0 0 170 96"><path d="M20,85 A65,65 0 0,1 150,85" fill="none" stroke="#E2E8F0" stroke-width="12" stroke-linecap="round"/><path d="M20,85 A65,65 0 0,1 144,62" fill="none" stroke="#16A34A" stroke-width="12" stroke-linecap="round"/><text x="85" y="74" text-anchor="middle" font-size="22" font-weight="700" fill="#0F172A">94%</text></svg></div>
      </div>
    </div>` : ""}

    <div class="bot-grid">
      <div class="card">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
          <div class="card-title">${isApprover ? "Escalated Dossiers Awaiting Sign-Off" : "Recent Audit Dossiers"}</div>
          <button class="btn" onclick="navigate('${isApprover ? "approvals" : "dossiers"}')">Open Queue</button>
        </div>
        <table>
          <thead><tr><th>Dossier</th><th>Supplier</th><th>Contract</th><th>Status</th><th>Risk</th></tr></thead>
          <tbody>
            ${state.dossiers.map(d => `
              <tr class="clickable" onclick="openDossier('${d.id}')">
                <td><strong>${d.id}</strong></td><td>${d.supplier}</td><td>${d.contract}</td>
                <td>${statusPill(d.status)}</td><td>${riskPill(d.risk)}</td>
              </tr>`).join("")}
          </tbody>
        </table>
      </div>
      <div class="card">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
          <div class="card-title">Open invoices <span class="pill pill-gray" style="margin-left:6px;">9</span></div>
          <span class="pill pill-red">Overdue 1</span>
        </div>
        <table>
          <thead><tr><th>Client</th><th>Due</th><th>Status</th><th style="text-align:right;">Balance</th></tr></thead>
          <tbody>
            <tr><td><div class="client-cell"><div class="client-logo-badge" style="background:#FEE2E2;color:#DC2626;">AS</div><div><strong>Argan Services</strong><div class="card-sub">INV-1041</div></div></div></td><td>Dec 7</td><td><span class="pill pill-red">• Overdue</span></td><td style="text-align:right;"><strong>6,200 MAD</strong></td></tr>
            <tr><td><div class="client-cell"><div class="client-logo-badge" style="background:#EFF6FF;color:#2563EB;">NE</div><div><strong>Nord Équipement</strong><div class="card-sub">INV-1040</div></div></div></td><td>Dec 16</td><td><span class="pill pill-amber">• Part paid</span></td><td style="text-align:right;"><strong>8,400 MAD</strong></td></tr>
            <tr><td><div class="client-cell"><div class="client-logo-badge" style="background:#DCFCE7;color:#16A34A;">MP</div><div><strong>Médina Papeterie</strong><div class="card-sub">INV-1039</div></div></div></td><td>Dec 20</td><td><span class="pill pill-blue">• Open</span></td><td style="text-align:right;"><strong>6,200 MAD</strong></td></tr>
            <tr><td><div class="client-cell"><div class="client-logo-badge" style="background:#0F172A;color:#FFFFFF;">AC</div><div><strong>Atlas Composants</strong><div class="card-sub">INV-1042</div></div></div></td><td>Dec 23</td><td><span class="pill pill-blue">• Open</span></td><td style="text-align:right;"><strong>18,500 EUR</strong></td></tr>
          </tbody>
        </table>
      </div>
    </div>`;
}

// 2. Dossiers & Approvals Queue
function renderDossiersPage(onlyEscalated) {
  const sb = document.getElementById("searchBox");
  const q = (sb ? sb.value : "").toLowerCase();
  const list = state.dossiers.filter(d => {
    if (onlyEscalated && !(d.risk === "high" || d.risk === "critical")) return false;
    if (state.filter === "escalated" && !(d.risk === "high" || d.risk === "critical")) return false;
    if (state.filter === "verify" && d.status !== "À vérifier") return false;
    if (state.filter === "compliant" && !d.status.startsWith("Conforme")) return false;
    if (q && !(`${d.id} ${d.supplier} ${d.contract}`.toLowerCase().includes(q))) return false;
    return true;
  });

  return `
    <div class="page-header">
      <div>
        <h1 class="page-title">${onlyEscalated ? "Escalated Approvals Queue" : "Audit Dossiers"}</h1>
        <p class="page-subtitle">${onlyEscalated ? "High & Critical risk dossiers requiring Finance Manager sign-off." : "Click any dossier to inspect PDF bounding boxes, 3-way math, and contract quotes."}</p>
      </div>
      <div style="display:flex; gap:8px;">
        <button class="btn" onclick="state.filter='all'; renderPage()">All</button>
        <button class="btn" onclick="state.filter='verify'; renderPage()">À vérifier</button>
        <button class="btn" onclick="state.filter='escalated'; renderPage()">Escalated</button>
        <button class="btn" onclick="state.filter='compliant'; renderPage()">Compliant</button>
      </div>
    </div>
    <div class="card">
      <table>
        <thead><tr><th>Dossier ID</th><th>Supplier</th><th>Buyer</th><th>Amount</th><th>Contract</th><th>Status</th><th>Risk</th><th>Action</th></tr></thead>
        <tbody>
          ${list.map(d => `
            <tr class="clickable" onclick="openDossier('${d.id}')">
              <td><strong>${d.id}</strong></td><td>${d.supplier}</td><td>${d.buyer}</td><td class="tnum">${d.amount}</td>
              <td>${d.contract}</td><td>${statusPill(d.status)}</td><td>${riskPill(d.risk)}</td>
              <td><button class="btn btn-blue" onclick="event.stopPropagation(); openDossier('${d.id}')">${onlyEscalated ? "Review & Decide" : "Inspect"}</button></td>
            </tr>`).join("")}
        </tbody>
      </table>
    </div>`;
}

function openDossier(id) {
  state.activeDossierId = id;
  navigate("workbench");
}

// 3. Audit Workbench (Role-Aware)
function renderWorkbench() {
  const d = state.dossiers.find(x => x.id === state.activeDossierId) || state.dossiers[0];
  const isHigh = d.risk === "high" || d.risk === "critical";
  const isAdmin = state.role === "admin";
  const isAnalyst = state.role === "analyst";

  let banner = "";
  if (isAdmin) banner = `<div class="banner banner-warn">Segregation of Duties: System Admin has read-only access to financial approvals.</div>`;
  else if (isAnalyst && isHigh) banner = `<div class="banner banner-warn">Escalation Required (403 Guard): Only a Finance Manager (approver) can approve ${d.risk.toUpperCase()} risk dossiers.</div>`;
  else if (state.role === "approver" && d.escalatedBy) banner = `<div class="banner banner-ok">Analyst Handoff: Escalated by <strong>${d.escalatedBy}</strong> — "${d.escalationNote}" (Report v${d.reportVer})</div>`;

  let pdfHtml = "";
  if (state.activeDocTab === "invoice") {
    pdfHtml = `<div class="pdf-page"><div style="display:flex; justify-content:space-between; margin-bottom:14px;"><div><strong>${d.supplier}</strong><br><span style="color:var(--text-muted)">Supplier Invoice</span></div><div style="text-align:right;"><strong>${d.id}</strong><br><span style="color:var(--text-muted)">Ref: ${d.contract}</span></div></div>
      <table><thead><tr><th>Item</th><th>Qty</th><th>Unit Price</th><th>Total</th></tr></thead><tbody><tr><td>Industrial Component</td><td><span class="${d.invQty > d.grnQty ? "bbox-hl" : ""}">${d.invQty}</span></td><td><span class="${d.unitPrice > d.poPrice ? "bbox-hl" : ""}">${d.unitPrice.toFixed(2)}</span></td><td class="tnum"><strong>${(d.invQty * d.unitPrice).toFixed(2)}</strong></td></tr></tbody></table></div>`;
  } else if (state.activeDocTab === "grn") {
    pdfHtml = `<div class="pdf-page"><strong>Goods Received Note (GRN)</strong><p style="margin-top:10px; color:var(--text-secondary);">${d.missingGrn ? "No GRN attached yet. Upload the warehouse receipt to complete 3-way matching." : `Validated warehouse receipt: <span class="bbox-hl">${d.grnQty} units</span> received in good condition.`}</p></div>`;
  } else {
    pdfHtml = `<div class="pdf-page"><strong>Master Contract ${d.contract}</strong><div class="quote-box" style="margin-top:12px;">${d.findings[0] ? d.findings[0].quote : "Standard terms: 3% annual price cap, ±5% quantity tolerance, GRN-based invoicing."}</div></div>`;
  }

  return `
    <div class="page-header">
      <div>
        <h1 class="page-title">Dossier ${d.id}</h1>
        <p class="page-subtitle">${d.supplier} · ${d.buyer} · Contract ${d.contract} · Report v${d.reportVer}</p>
      </div>
      <div style="display:flex; gap:8px; align-items:center;">${riskPill(d.risk)} ${statusPill(d.status)}</div>
    </div>
    ${banner}
    <div class="workbench-grid">
      <div class="card">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
          <div class="card-title">PDF &amp; Clause Evidence</div>
          <div style="display:flex; gap:6px;">
            <button class="btn" onclick="state.activeDocTab='invoice'; renderPage()">Invoice</button>
            <button class="btn" onclick="state.activeDocTab='grn'; renderPage()">GRN</button>
            <button class="btn" onclick="state.activeDocTab='contract'; renderPage()">Contract</button>
          </div>
        </div>
        <div class="pdf-frame">${pdfHtml}</div>
      </div>

      <div style="display:grid; gap:14px;">
        <div class="card">
          <div class="card-title">Deterministic Findings &amp; Contract Citations</div>
          <div class="card-sub" style="margin-bottom:10px;">Click any quote to jump the left viewer to the Contract tab</div>
          ${d.findings.length ? d.findings.map(f => `
            <div class="finding-card">
              <div style="display:flex; justify-content:space-between;"><strong>${f.title}</strong><span class="pill pill-red">${f.type}</span></div>
              <div style="font-size:12px; color:var(--text-secondary); margin-top:4px;">${f.detail}</div>
              <div class="quote-box" onclick="state.activeDocTab='contract'; renderPage()">${f.quote}</div>
            </div>`).join("") : `<div class="banner banner-ok" style="margin-bottom:0;">All 3-way checks passed within contract tolerances.</div>`}
        </div>

        <div class="card">
          <div class="card-title">OCR Field Verification &amp; Missing Document Upload</div>
          <div class="form-grid">
            <div class="field-group"><label>Invoiced Unit Price</label><input id="editPrice" value="${d.unitPrice.toFixed(2)}" ${isAdmin ? "disabled" : ""} /></div>
            <div class="field-group"><label>Invoiced Quantity</label><input id="editQty" value="${d.invQty}" ${isAdmin ? "disabled" : ""} /></div>
          </div>
          <div style="display:flex; gap:8px; flex-wrap:wrap;">
            <button class="btn" ${isAdmin ? "disabled" : ""} onclick="recalculateDossier('${d.id}')">Save &amp; Re-run Match</button>
            <button class="btn" ${isAdmin ? "disabled" : ""} onclick="attachMissingGrn('${d.id}')">Upload Missing GRN</button>
          </div>
        </div>

        <div class="card">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div class="card-title">Human Decision &amp; Dispute Letter</div>
            <span class="pill pill-gray">Draft — Never Auto-Sent</span>
          </div>
          <div class="field-group" style="margin:10px 0;"><label>Audit Justification</label><textarea id="reviewComment" rows="2" placeholder="Record rationale for the immutable audit journal..."></textarea></div>
          <div style="display:flex; gap:8px; flex-wrap:wrap;">
            <button class="btn btn-blue" ${isAdmin || (isAnalyst && isHigh) ? "disabled" : ""} onclick="submitDecision('${d.id}', 'approved')">Approve Dossier</button>
            <button class="btn btn-danger" ${isAdmin ? "disabled" : ""} onclick="submitDecision('${d.id}', 'rejected')">Reject &amp; Dispute</button>
            <button class="btn" ${isAdmin ? "disabled" : ""} onclick="submitDecision('${d.id}', 'escalated')">Escalate to Finance</button>
            <button class="btn" ${isAdmin || (isAnalyst && isHigh) ? "disabled" : ""} onclick="downloadDisputeLetter('${d.id}')">Download Dispute (.txt)</button>
          </div>
        </div>
      </div>
    </div>`;
}

// 4. Contract Library & Ad-Hoc Q&A (/contracts)
function renderContractsPage() {
  const c = state.contracts.find(x => x.id === state.activeContractId) || state.contracts[0];
  return `
    <div class="page-header"><div><h1 class="page-title">Contract Library &amp; Hybrid RAG Q&amp;A</h1><p class="page-subtitle">Read-only contract inspection backed by pgvector + tsvector + RRF.</p></div></div>
    <div class="workbench-grid">
      <div class="card">
        <div class="card-title" style="margin-bottom:10px;">Indexed Master Contracts (${state.contracts.length})</div>
        <table><thead><tr><th>ID</th><th>Supplier</th><th>Lang</th><th>Currency</th><th>Clauses</th></tr></thead><tbody>
          ${state.contracts.map(x => `<tr class="clickable" onclick="state.activeContractId='${x.id}'; renderPage()"><td><strong>${x.id}</strong></td><td>${x.supplier}</td><td>${x.lang}</td><td>${x.currency}</td><td>${x.clauses}</td></tr>`).join("")}
        </tbody></table>
      </div>
      <div class="card">
        <div class="card-title">${c.id} — ${c.supplier}</div>
        <div class="card-sub" style="margin-bottom:12px;">Validity: ${c.validity} · ${c.clauses} indexed clauses</div>
        <div class="quote-box" style="margin-bottom:14px;">${c.sampleClause}</div>
        <div class="field-group"><label>Ask Contract (POST /contracts/${c.id}/ask)</label>
          <div style="display:flex; gap:8px;"><input id="ragAskInput" placeholder="e.g., What is the late delivery penalty?" /><button class="btn btn-blue" onclick="askContract('${c.id}')">Ask</button></div>
        </div>
        <div style="margin-top:12px; display:grid; gap:8px;">
          ${state.qaHistory.map(q => `<div class="finding-card"><strong>${q.q}</strong><div style="font-size:12px; color:var(--text-secondary); margin-top:4px;">${q.a}</div></div>`).join("")}
        </div>
      </div>
    </div>`;
}

// 5. Rules & Tolerances (/rules)
function renderRulesPage() {
  return `
    <div class="page-header"><div><h1 class="page-title">Business Rules &amp; Tolerances</h1><p class="page-subtitle">Changes create a new rules_version recorded in every subsequent audit report.</p></div></div>
    <div class="card" style="max-width:720px; margin-bottom:16px;">
      <div class="form-grid">
        <div class="field-group"><label>Price Tolerance (%)</label><input id="rulePrice" type="number" step="0.1" value="${state.tolerances.pricePct}" /></div>
        <div class="field-group"><label>Quantity Tolerance (%)</label><input id="ruleQty" type="number" step="0.1" value="${state.tolerances.qtyPct}" /></div>
        <div class="field-group"><label>Rounding Epsilon</label><input id="ruleEps" type="number" step="0.01" value="${state.tolerances.epsilon}" /></div>
        <div class="field-group"><label>Delivery Grace Days</label><input id="ruleGrace" type="number" value="${state.tolerances.graceDays}" /></div>
      </div>
      <button class="btn btn-primary" onclick="saveRules()">Save Tolerance Rules (${state.rulesVersion})</button>
    </div>
    <div class="card">
      <div class="card-title" style="margin-bottom:10px;">Rules Version History</div>
      <table><thead><tr><th>Version</th><th>Changed By</th><th>Timestamp</th><th>Parameters</th><th>Reason</th></tr></thead><tbody>
        ${state.rulesHistory.map(h => `<tr><td><strong>${h.version}</strong></td><td>${h.by}</td><td>${h.ts}</td><td>${h.params}</td><td>${h.reason}</td></tr>`).join("")}
      </tbody></table>
    </div>`;
}

// 6. Admin Pipeline Health (/admin/health)
function renderHealthPage() {
  return `
    <div class="page-header">
      <div><h1 class="page-title">Pipeline Health, Hardware &amp; Failed Jobs</h1><p class="page-subtitle">Local sovereign stack monitoring (4 GB VRAM / 16 GB RAM ceiling).</p></div>
      <span class="pill pill-green">100% Offline Local Mode — 0 External API Calls</span>
    </div>
    <div class="grid-3">
      <div class="card"><div class="card-title">doc_service (:8001)</div><div class="card-sub">RapidOCR PP-OCRv6 CPU · 92.0% acc</div><div style="margin-top:8px;"><span class="pill pill-green">Healthy · 2.02s</span></div></div>
      <div class="card"><div class="card-title">rag_service (:8000)</div><div class="card-sub">pgvector + tsvector + RRF</div><div style="margin-top:8px;"><span class="pill pill-green">Healthy · Recall@5 100%</span></div></div>
      <div class="card"><div class="card-title">reconciliation_service (:8002)</div><div class="card-sub">FastAPI + Decimal Engine</div><div style="margin-top:8px;"><span class="pill pill-green">Healthy · 55/55 tests</span></div></div>
    </div>
    <div class="grid-2" style="margin-bottom:16px;">
      <div class="card">
        <div class="card-title">GPU VRAM Budget (4.0 GB Ceiling)</div>
        <div class="card-sub">Ollama phi3.5:3.8b-q4 · Sequential lock active</div>
        <div style="margin-top:8px; font-weight:600;" class="tnum">2.9 / 4.0 GB (72%)</div>
        <div class="progress-track"><div class="progress-fill" style="width:72%;"></div></div>
      </div>
      <div class="card">
        <div class="card-title">System RAM Budget (16.0 GB Ceiling)</div>
        <div class="card-sub">PostgreSQL + Redis + MinIO + Celery (concurrency=1)</div>
        <div style="margin-top:8px; font-weight:600;" class="tnum">9.4 / 16.0 GB (58%)</div>
        <div class="progress-track"><div class="progress-fill" style="width:58%; background:var(--green);"></div></div>
      </div>
    </div>
    <div class="card">
      <div class="card-title" style="margin-bottom:10px;">Failed Jobs Queue (Erreur de traitement)</div>
      <table><thead><tr><th>Dossier ID</th><th>Failed Step</th><th>Error</th><th>Timestamp</th><th>Action</th></tr></thead><tbody>
        ${state.failedJobs.map((j, i) => `
          <tr>
            <td><strong>${j.id}</strong></td><td>${j.step}</td><td>${j.err}</td><td>${j.ts}</td>
            <td>${j.resolved ? `<span class="pill pill-green">Recovered</span>` : `<button class="btn btn-primary" onclick="retryJob(${i})">Retry Job</button>`}</td>
          </tr>`).join("")}
      </tbody></table>
    </div>`;
}

// 7. Admin Users & RBAC (/admin/users)
function renderUsersPage() {
  return `
    <div class="page-header">
      <div><h1 class="page-title">Users &amp; RBAC Management</h1><p class="page-subtitle">Segregation of duties: Admins manage accounts and roles without approving financial payouts.</p></div>
      <button class="btn btn-primary" onclick="openAddUserModal()">+ Add User</button>
    </div>
    <div class="card">
      <table><thead><tr><th>Full Name</th><th>Email</th><th>Role</th><th>Status</th><th>Last Login</th><th>Actions</th></tr></thead><tbody>
        ${state.users.map((u, i) => `
          <tr>
            <td><div class="client-cell"><img class="user-avatar-sm" src="https://api.dicebear.com/9.x/avataaars/svg?seed=${encodeURIComponent(u.name.split(" ")[0])}" alt="${u.name}" /><strong>${u.name}</strong></div></td><td>${u.email}</td><td><span class="pill pill-blue">${u.role}</span></td>
            <td><span class="pill ${u.active ? "pill-green" : "pill-gray"}">${u.active ? "Active" : "Disabled"}</span></td>
            <td>${u.lastLogin}</td>
            <td><button class="btn" onclick="state.users[${i}].active=!state.users[${i}].active; renderPage()">${u.active ? "Deactivate" : "Activate"}</button></td>
          </tr>`).join("")}
      </tbody></table>
    </div>`;
}

// 8. Admin Suppliers & Master Contracts (/admin/referentials)
function renderReferentialsPage() {
  return `
    <div class="page-header">
      <div><h1 class="page-title">Suppliers &amp; Master Contracts Registry</h1><p class="page-subtitle">Manage ICE/RC mappings and indexed contracts in rag_service.</p></div>
      <div style="display:flex; gap:8px;">
        <button class="btn ${state.referentialTab === "suppliers" ? "btn-primary" : ""}" onclick="state.referentialTab='suppliers'; renderPage()">Suppliers Mapping</button>
        <button class="btn ${state.referentialTab === "contracts" ? "btn-primary" : ""}" onclick="state.referentialTab='contracts'; renderPage()">Master Contracts (10)</button>
      </div>
    </div>
    <div class="card">
      ${state.referentialTab === "suppliers" ? `
        <table><thead><tr><th>Supplier ID</th><th>Name</th><th>ICE</th><th>RC</th><th>Currency</th><th>Linked Contract</th></tr></thead><tbody>
          ${state.suppliers.map(s => `<tr><td><strong>${s.id}</strong></td><td>${s.name}</td><td>${s.ice}</td><td>${s.rc}</td><td>${s.currency}</td><td><span class="pill pill-blue">${s.contract}</span></td></tr>`).join("")}
        </tbody></table>` : `
        <table><thead><tr><th>Contract ID</th><th>Supplier</th><th>Language</th><th>Currency</th><th>Clauses</th><th>Action</th></tr></thead><tbody>
          ${state.contracts.map(c => `<tr><td><strong>${c.id}</strong></td><td>${c.supplier}</td><td>${c.lang}</td><td>${c.currency}</td><td>${c.clauses}</td><td><button class="btn" onclick="showToast('Re-indexed ${c.id} in pgvector.')">Re-index</button></td></tr>`).join("")}
        </tbody></table>`}
    </div>`;
}

// 9. Audit Log (/audit-log)
function renderAuditLogPage() {
  const sb = document.getElementById("searchBox");
  const q = (sb ? sb.value : "").toLowerCase();
  const rows = state.auditLogs.filter(l => !q || `${l.action} ${l.target} ${l.user} ${l.details}`.toLowerCase().includes(q));
  return `
    <div class="page-header">
      <div><h1 class="page-title">Immutable Audit Journal</h1><p class="page-subtitle">Complete compliance trace of logins, field corrections, approvals, and rule changes.</p></div>
      <button class="btn" onclick="exportProofJson()">Export Compliance Log (.json)</button>
    </div>
    <div class="card">
      <table><thead><tr><th>Timestamp</th><th>User</th><th>Role</th><th>Action</th><th>Target</th><th>Details</th></tr></thead><tbody>
        ${rows.map(l => `<tr><td>${l.ts}</td><td>${l.user}</td><td><span class="pill pill-gray">${l.role}</span></td><td><strong>${l.action}</strong></td><td>${l.target}</td><td>${l.details}</td></tr>`).join("")}
      </tbody></table>
    </div>`;
}

// Actions & Modals
function openUploadDossierModal() {
  openModal(`
    <h2 style="font-size:17px; margin-bottom:10px;">New Audit Dossier</h2>
    <div class="field-group" style="margin-bottom:10px;"><label>Supplier</label>
      <select id="newSup">${state.suppliers.map(s => `<option value="${s.name}">${s.name} (${s.contract})</option>`).join("")}</select>
    </div>
    <div class="field-group" style="margin-bottom:14px;"><label>Invoice PDF (Required) + PO / GRN</label><input type="text" value="demo_invoice.pdf + PO + GRN" readonly /></div>
    <div style="display:flex; justify-content:flex-end; gap:8px;">
      <button class="btn" onclick="closeModal()">Cancel</button>
      <button class="btn btn-primary" onclick="createDemoDossier()">Create &amp; Run Audit</button>
    </div>`);
}

function createDemoDossier() {
  const supName = document.getElementById("newSup").value;
  const sup = state.suppliers.find(s => s.name === supName) || state.suppliers[0];
  const id = `DOSSIER-MA-${100 + state.dossiers.length}`;
  state.dossiers.unshift({
    id, supplier: sup.name, buyer: "Tanja Agro SA", amount: "6,240.00 " + sup.currency,
    contract: sup.contract, status: "À vérifier", risk: "medium", unitPrice: 38.90, poPrice: 38.90, invQty: 160, grnQty: 160, missingGrn: false, reportVer: 1, findings: []
  });
  addLog("DOSSIER_CREATED", id, `Created dossier for ${sup.name}`);
  closeModal();
  openDossier(id);
}

function openAddUserModal() {
  openModal(`
    <h2 style="font-size:17px; margin-bottom:10px;">Add User</h2>
    <div class="field-group" style="margin-bottom:10px;"><label>Full Name</label><input id="uName" value="Salma Berrada" /></div>
    <div class="field-group" style="margin-bottom:10px;"><label>Email</label><input id="uEmail" value="salma@omniaudit.local" /></div>
    <div class="field-group" style="margin-bottom:14px;"><label>Role</label><select id="uRole"><option value="analyst">analyst</option><option value="approver">approver</option><option value="admin">admin</option></select></div>
    <div style="display:flex; justify-content:flex-end; gap:8px;">
      <button class="btn" onclick="closeModal()">Cancel</button>
      <button class="btn btn-primary" onclick="saveNewUser()">Create User</button>
    </div>`);
}

function saveNewUser() {
  const name = document.getElementById("uName").value.trim();
  const email = document.getElementById("uEmail").value.trim();
  const role = document.getElementById("uRole").value;
  state.users.push({ name, email, role, active: true, lastLogin: "Never" });
  addLog("USER_CREATED", email, `Assigned role=${role}`);
  closeModal();
  renderPage();
  showToast(`Added user ${name} (${role}).`);
}

function recalculateDossier(id) {
  const d = state.dossiers.find(x => x.id === id);
  d.unitPrice = parseFloat(document.getElementById("editPrice").value) || d.unitPrice;
  d.invQty = parseInt(document.getElementById("editQty").value, 10) || d.invQty;
  d.reportVer += 1;
  if (d.unitPrice <= d.poPrice && d.invQty <= d.grnQty && !d.missingGrn) {
    d.risk = "low"; d.status = "Conforme — à approuver"; d.findings = [];
  }
  addLog("FIELD_CORRECTED", d.id, `Updated price=${d.unitPrice}, qty=${d.invQty} (Report v${d.reportVer})`);
  renderPage();
  showToast(`Recalculated ${d.id} with deterministic Decimal engine.`);
}

function attachMissingGrn(id) {
  const d = state.dossiers.find(x => x.id === id);
  d.missingGrn = false; d.grnQty = d.invQty; d.risk = "low"; d.status = "Conforme — à approuver"; d.findings = [];
  addLog("GRN_UPLOADED", d.id, `Attached GRN (${d.grnQty} units)`);
  renderPage();
  showToast(`GRN attached to ${d.id}; 3-way match is now compliant.`);
}

function submitDecision(id, decision) {
  const d = state.dossiers.find(x => x.id === id);
  const comment = document.getElementById("reviewComment").value.trim() || "Reviewed in workbench";
  if (decision === "approved" && state.role === "analyst" && (d.risk === "high" || d.risk === "critical")) {
    showToast("403 Forbidden: Finance Manager role required for high/critical risk.", "err");
    return;
  }
  d.status = decision === "approved" ? "Approved" : decision === "rejected" ? "Rejected — Dispute Issued" : "Escalated to Finance";
  if (decision === "escalated") { d.escalatedBy = ROLES[state.role].name; d.escalationNote = comment; }
  addLog(`DOSSIER_${decision.toUpperCase()}`, d.id, comment);
  renderPage();
  showToast(`${d.id} marked as ${d.status}.`);
}

function askContract(contractId) {
  const q = document.getElementById("ragAskInput").value.trim();
  if (!q) return;
  state.qaHistory.unshift({ q, a: `Grounded answer from ${contractId} (Page 2): Verified against indexed clauses. Human validation required.` });
  addLog("CONTRACT_ASK", contractId, q);
  renderPage();
}

function saveRules() {
  const num = parseInt(state.rulesVersion.split(".")[1], 10) + 1;
  state.rulesVersion = `v1.${num}`;
  state.tolerances.pricePct = document.getElementById("rulePrice").value;
  state.tolerances.qtyPct = document.getElementById("ruleQty").value;
  state.tolerances.epsilon = document.getElementById("ruleEps").value;
  state.tolerances.graceDays = document.getElementById("ruleGrace").value;
  state.rulesHistory.unshift({ version: state.rulesVersion, by: ROLES[state.role].name, ts: new Date().toISOString().slice(0, 16).replace("T", " "), params: `price=${state.tolerances.pricePct}%, qty=${state.tolerances.qtyPct}%`, reason: "Updated via Finance Governance" });
  addLog("TOLERANCE_UPDATED", state.rulesVersion, `price=${state.tolerances.pricePct}%`);
  renderPage();
  showToast(`Saved business rules ${state.rulesVersion}.`);
}

function retryJob(idx) {
  state.failedJobs[idx].resolved = true;
  addLog("JOB_RETRIED", state.failedJobs[idx].id, "Retried failed OCR extraction job");
  renderPage();
  showToast(`Queued ${state.failedJobs[idx].id} for retry.`);
}

function downloadDisputeLetter(id) {
  const d = state.dossiers.find(x => x.id === id);
  const txt = `DISPUTE NOTICE — ${d.id}\nSupplier: ${d.supplier}\nContract: ${d.contract}\nStatus: ${d.status}\n\nSummary:\n${d.findings.map(f => `- ${f.title}: ${f.detail}`).join("\n")}`;
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([txt], { type: "text/plain" }));
  a.download = `${d.id}_dispute_letter.txt`;
  a.click();
  addLog("DISPUTE_EXPORTED", d.id, "Downloaded supplier dispute letter");
}

function exportProofJson() {
  const d = state.dossiers.find(x => x.id === state.activeDossierId) || state.dossiers[0];
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([JSON.stringify({ dossier: d, rulesVersion: state.rulesVersion, auditLogs: state.auditLogs }, null, 2)], { type: "application/json" }));
  a.download = `${d.id}_audit_proof.json`;
  a.click();
  showToast(`Exported audit proof package for ${d.id}.`);
}

// Init
renderSidebar();
renderPage();
