const state = {
  language: "english",
  chatHistory: [],
};

const UI_COPY = {
  english: {
    "brand.tag": "Indian legal guidance, not legal advice",
    "nav.home": "Home",
    "nav.analyze": "Analyze",
    "nav.documents": "Documents",
    "nav.rights": "Rights",
    "nav.chat": "Chat",
    "nav.language": "Language",
    "hero.eyebrow": "Public-first legal clarity",
    "hero.title": "Defend rights. Understand the process. Move with confidence.",
    "hero.subtitle":
      "Built for people who need calm, structured legal guidance in India without getting lost in jargon. Analyze a problem, draft documents, explore rights, and rehearse difficult conversations.",
    "hero.primary": "Start Analysis",
    "hero.secondary": "Generate a Draft",
    "hero.pill1": "IPC + CrPC + Constitution knowledge base",
    "hero.pill2": "Case strength and risk insights",
    "hero.pill3": "Conversation simulator",
    "hero.panelTitle": "Live legal corpus",
    "hero.statusNote": "Works with structured local guidance even before you add an Anthropic API key.",
    "hero.step1": "Describe the issue simply.",
    "hero.step2": "Get a roadmap, risks, and evidence checklist.",
    "hero.step3": "Draft documents and rehearse the next conversation.",
    "belt.oneTitle": "Structured intake",
    "belt.oneBody": "Capture the issue, location, urgency, and documents in a calm guided flow.",
    "belt.twoTitle": "Plain-language legal view",
    "belt.twoBody": "Convert dense legal context into understandable rights, risks, and next steps.",
    "belt.threeTitle": "Action and documents",
    "belt.threeBody": "Draft notices, complaints, FIR requests, and roleplay your next official conversation.",
    "analyze.title": "Turn a confusing legal problem into a usable plan",
    "analyze.copy": "Share the facts in plain English. The app maps the issue to likely categories, rights, documents, process steps, and practical scripts.",
    "analyze.issueLabel": "What is your issue?",
    "analyze.locationLabel": "Location",
    "analyze.urgencyLabel": "Urgency",
    "analyze.documentsLabel": "Documents available",
    "analyze.detailsLabel": "Extra details",
    "analyze.submit": "Analyze My Situation",
    "docs.title": "Generate ready-to-edit legal drafts",
    "docs.copy": "Create FIR requests, complaints, legal notices, affidavits, RTI requests, and issue-specific drafts.",
    "docs.submit": "Generate Draft",
    "rights.title": "Explore legal rights and search the law corpus",
    "rights.copy": "Browse high-signal rights categories or search the IPC, CrPC, and Constitution datasets directly.",
    "rights.searchBtn": "Search Law",
    "chat.title": "Ask questions and rehearse difficult conversations",
    "chat.copy": "Use chat for quick clarity, then switch to conversation mode to practice talking to police, an employer, a landlord, or another office.",
    "chat.welcome": "Tell me what happened, where it happened, and how urgent it feels. I will turn that into a simple legal understanding and next steps.",
    "chat.send": "Ask Public Defender AI",
    "sim.submit": "Generate Conversation Script",
    "footer.note": "This website provides structured legal guidance, not legal advice. For arrests, violence, child safety, medical emergencies, or immediate deadlines, contact a local lawyer, legal aid service, or emergency authority as soon as possible.",
  },
  hindi: {
    "brand.tag": "Bharat ke liye kanooni margdarshan, legal advice nahin",
    "nav.home": "Home",
    "nav.analyze": "Vishleshan",
    "nav.documents": "Documents",
    "nav.rights": "Adhikar",
    "nav.chat": "Chat",
    "nav.language": "Bhasha",
    "hero.eyebrow": "Janata ke liye kanooni spashtata",
    "hero.title": "Adhikar samajhiye. Prakriya samajhiye. Vishwas ke saath aage badhiye.",
    "hero.subtitle": "Yeh workspace un logon ke liye bana hai jinko shaant, simple aur structured legal guidance chahiye.",
    "hero.primary": "Analysis shuru karein",
    "hero.secondary": "Draft banaiye",
    "hero.pill1": "IPC + CrPC + Constitution knowledge base",
    "hero.pill2": "Case strength aur risk insights",
    "hero.pill3": "Conversation simulator",
    "hero.panelTitle": "Live legal corpus",
    "hero.statusNote": "Anthropic API key ke bina bhi structured local guidance milti hai.",
    "hero.step1": "Issue ko simple shabdon mein batayein.",
    "hero.step2": "Roadmap, risks aur evidence checklist paaiye.",
    "hero.step3": "Documents draft kijiye aur agla conversation practice kijiye.",
    "belt.oneTitle": "Structured intake",
    "belt.oneBody": "Issue, location, urgency aur documents ko guided flow mein capture kijiye.",
    "belt.twoTitle": "Simple legal understanding",
    "belt.twoBody": "Kathin kanooni context ko samajhne layak rights aur next steps mein badaliye.",
    "belt.threeTitle": "Action aur documents",
    "belt.threeBody": "Notice, complaint, FIR request aur roleplay scripts paaiye.",
    "analyze.title": "Confusing legal problem ko usable plan mein badaliye",
    "analyze.copy": "Facts simple language mein share kijiye. App aapke issue ko rights, documents aur action plan se map karega.",
    "analyze.issueLabel": "Aapka issue kya hai?",
    "analyze.locationLabel": "Location",
    "analyze.urgencyLabel": "Urgency",
    "analyze.documentsLabel": "Kaun se documents hain?",
    "analyze.detailsLabel": "Extra details",
    "analyze.submit": "Mera issue analyze karein",
    "docs.title": "Editable legal drafts banaiye",
    "docs.copy": "FIR request, complaint, legal notice, affidavit, RTI aur aur bhi drafts banaiye.",
    "docs.submit": "Draft generate karein",
    "rights.title": "Adhikar dekhiye aur law corpus search kijiye",
    "rights.copy": "Rights categories browse kijiye ya IPC, CrPC aur Constitution mein direct search kijiye.",
    "rights.searchBtn": "Law search karein",
    "chat.title": "Sawal puchhiye aur mushkil conversations practice kijiye",
    "chat.copy": "Quick clarity ke liye chat use kijiye aur baad mein conversation mode mein practice kijiye.",
    "chat.welcome": "Batayein kya hua, kahan hua aur kitni urgency hai. Main ise simple legal understanding aur next steps mein badalunga.",
    "chat.send": "Public Defender AI se puchhiye",
    "sim.submit": "Conversation script banaiye",
    "footer.note": "Yeh website structured legal guidance deti hai, legal advice nahin. Arrest, hinsa, bachche ki suraksha, medical emergency ya immediate deadline ho to turant local lawyer, legal aid ya authority se sampark karein.",
  },
  kannada: {
    "brand.tag": "Bharatada kanoonu margadarshana, legal advice alla",
    "nav.home": "Home",
    "nav.analyze": "Vishleshane",
    "nav.documents": "Dakhalegalu",
    "nav.rights": "Hakkugalu",
    "nav.chat": "Chat",
    "nav.language": "Bhashe",
    "hero.eyebrow": "Janarigagi kanoonu spashtate",
    "hero.title": "Hakkugalanannu arithukolli. Prakriyeyanannu arithukolli. Dhairyadinda mundhe naDeyiri.",
    "hero.subtitle": "Idu shaanta, structured mattu sarala legal guidance beku endu bayasuvarigagi tayaarisida workspace.",
    "hero.primary": "Analysis prarambhisi",
    "hero.secondary": "Draft racisi",
    "hero.pill1": "IPC + CrPC + Constitution knowledge base",
    "hero.pill2": "Case strength mattu risk insights",
    "hero.pill3": "Conversation simulator",
    "hero.panelTitle": "Live legal corpus",
    "hero.statusNote": "Anthropic API key illadiddaru local structured guidance siguttade.",
    "hero.step1": "Samasyeyannu sarala padagalalli vivarisi.",
    "hero.step2": "Roadmap, riskgalu mattu evidence checklist paDeyiri.",
    "hero.step3": "Documents draft madi mattu mundina conversation practice madi.",
    "belt.oneTitle": "Structured intake",
    "belt.oneBody": "Issue, location, urgency mattu documents annu guided flow alli capture madi.",
    "belt.twoTitle": "Sarala kanoonu arivu",
    "belt.twoBody": "Gahana kanoonu context annu sulabha rights mattu next steps ge badalisi.",
    "belt.threeTitle": "Action mattu documents",
    "belt.threeBody": "Notice, complaint, FIR request mattu roleplay scripts paDeyiri.",
    "analyze.title": "Gondalada legal samasyeyannu usable plan ge badalisi",
    "analyze.copy": "Facts annu simple bhasheyalli kodi. App nimma issue annu rights, documents mattu action plan ge map madutte.",
    "analyze.issueLabel": "Nimma issue enu?",
    "analyze.locationLabel": "Sthala",
    "analyze.urgencyLabel": "Turtu sthiti",
    "analyze.documentsLabel": "Labhyaviruva documents",
    "analyze.detailsLabel": "Hecchina vivara",
    "analyze.submit": "Nanna issue analyze madi",
    "docs.title": "Editable legal drafts racisi",
    "docs.copy": "FIR request, complaint, legal notice, affidavit, RTI mattu bere drafts racisi.",
    "docs.submit": "Draft generate madi",
    "rights.title": "Hakkugalanannu nodi mattu law corpus search madi",
    "rights.copy": "Rights categories browse madi athava IPC, CrPC, Constitution nalli direct search madi.",
    "rights.searchBtn": "Law search madi",
    "chat.title": "Prashnegala keliri mattu kathina sambhashanegala practice madi",
    "chat.copy": "Quick clarity ge chat balasi, nantara conversation mode nalli practice madi.",
    "chat.welcome": "Yenayitu, elli ayitu, eshtu urgent anisutte endu heli. Nanu adannu simple legal understanding mattu next steps ge badalisuttene.",
    "chat.send": "Public Defender AI ge keli",
    "sim.submit": "Conversation script generate madi",
    "footer.note": "I website structured legal guidance kodutte, legal advice alla. Arrest, himse, makkaLa surakshe, medical emergency athava immediate deadline iddare tvaritavagi local lawyer, legal aid athava authority annu samparkisi.",
  },
};

const elements = {
  languageSelect: document.getElementById("languageSelect"),
  ipcCount: document.getElementById("ipcCount"),
  crpcCount: document.getElementById("crpcCount"),
  constitutionCount: document.getElementById("constitutionCount"),
  aiStatusBadge: document.getElementById("aiStatusBadge"),
  appModeNote: document.getElementById("appModeNote"),
  analysisForm: document.getElementById("analysisForm"),
  analysisResults: document.getElementById("analysisResults"),
  documentForm: document.getElementById("documentForm"),
  documentResults: document.getElementById("documentResults"),
  rightsResults: document.getElementById("rightsResults"),
  searchForm: document.getElementById("searchForm"),
  searchResults: document.getElementById("searchResults"),
  chatForm: document.getElementById("chatForm"),
  chatMessages: document.getElementById("chatMessages"),
  conversationForm: document.getElementById("conversationForm"),
  conversationResults: document.getElementById("conversationResults"),
};

function escapeHtml(value = "") {
  return value
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

function formatMultiline(value = "") {
  return escapeHtml(value).replaceAll("\n", "<br>");
}

function csvToList(value = "") {
  return value
    .split(",")
    .map((item) => item.trim())
    .filter(Boolean);
}

async function requestJSON(url, options = {}) {
  const response = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!response.ok) {
    const text = await response.text();
    throw new Error(text || "Request failed");
  }
  return response.json();
}

function setLoading(element, loading) {
  if (!element) return;
  element.classList.toggle("loading", loading);
}

function applyTranslations() {
  const dictionary = UI_COPY[state.language] || UI_COPY.english;
  document.documentElement.lang = state.language === "english" ? "en" : state.language === "hindi" ? "hi" : "kn";
  document.querySelectorAll("[data-i18n]").forEach((node) => {
    const key = node.dataset.i18n;
    if (dictionary[key]) node.textContent = dictionary[key];
  });
}

function renderTags(items = []) {
  return `<div class="badge-row">${items.map((item) => `<span class="tag">${escapeHtml(item)}</span>`).join("")}</div>`;
}

function renderList(items = []) {
  return `<ul class="list">${items.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>`;
}

function renderReferences(items = []) {
  if (!items.length) return "<p class='inline-note'>No direct references found yet.</p>";
  return `<div class="reference-grid">${items
    .map(
      (item) => `
        <article class="law-card">
          <header>
            <strong>${escapeHtml(item.citation)}</strong>
            <span>${escapeHtml(item.source_label)}</span>
          </header>
          <p>${escapeHtml(item.title)}</p>
          <p>${escapeHtml(item.snippet)}</p>
        </article>
      `
    )
    .join("")}</div>`;
}

function renderAnalysis(data) {
  const actionSteps = data.step_by_step_action_plan
    .map(
      (step) => `
        <article class="timeline-step">
          <span>Step ${step.step}</span>
          <h3>${escapeHtml(step.title)}</h3>
          ${renderList(step.items)}
        </article>
      `
    )
    .join("");

  elements.analysisResults.innerHTML = `
    <div class="analysis-grid">
      <article class="summary-card">
        <p class="feature-kicker">Problem summary</p>
        <h3>${escapeHtml(data.problem_summary.legal_category)}</h3>
        <p>${escapeHtml(data.problem_summary.plain_summary)}</p>
        <p>${escapeHtml(data.problem_summary.simple_summary)}</p>
      </article>
      <article class="score-card">
        <p class="feature-kicker">Case strength</p>
        <div class="kpi">
          <strong>${escapeHtml(String(data.insights.case_strength_score))}</strong>
          <span>/100</span>
        </div>
        <p>${escapeHtml(data.insights.strength_label)}</p>
        ${renderTags(data.legal_understanding.possible_rights_involved)}
      </article>
    </div>

    <div class="analysis-grid">
      <article class="soft-card">
        <p class="feature-kicker">Legal understanding</p>
        <h3>Why this matters</h3>
        <p>${escapeHtml(data.legal_understanding.why_it_matters_legally)}</p>
        <h3>Possible outcomes</h3>
        ${renderList(data.legal_understanding.possible_outcomes)}
      </article>
      <article class="soft-card">
        <p class="feature-kicker">Risks and evidence</p>
        <h3>Risks involved</h3>
        ${renderList(data.legal_understanding.risks_involved)}
        <h3>Evidence checklist</h3>
        ${renderList(data.insights.evidence_checklist)}
      </article>
    </div>

    <div class="insight-grid">
      <article class="soft-card">
        <p class="feature-kicker">Action plan</p>
        ${actionSteps}
      </article>

      <article class="soft-card">
        <p class="feature-kicker">Insights</p>
        <h3>Risk analyzer</h3>
        ${renderList([
          `Best case: ${data.insights.risk_analyzer.best_case}`,
          `Moderate case: ${data.insights.risk_analyzer.moderate_case}`,
          `Worst case: ${data.insights.risk_analyzer.worst_case}`,
        ])}
        <h3>Timeline and cost</h3>
        ${renderList([data.insights.timeline_predictor, data.insights.estimated_costs])}
      </article>

      <article class="soft-card">
        <p class="feature-kicker">What to say</p>
        ${renderList(data.what_to_say_scripts)}
        <div class="split-list">
          <div>
            <h3>Do</h3>
            ${renderList(data.dos_and_donts.dos)}
          </div>
          <div>
            <h3>Do not</h3>
            ${renderList(data.dos_and_donts.donts)}
          </div>
        </div>
      </article>

      <article class="soft-card">
        <p class="feature-kicker">Smart suggestions</p>
        ${renderList(data.smart_suggestions)}
        <h3>Nearby help finder</h3>
        ${renderList(data.nearby_help_finder.map((item) => `${item.title}: ${item.description}`))}
      </article>
    </div>

    <div class="analysis-grid">
      <article class="soft-card">
        <p class="feature-kicker">Rights awareness</p>
        <h3>${escapeHtml(data.rights_awareness.title)}</h3>
        <p>${escapeHtml(data.rights_awareness.summary)}</p>
        ${renderList(data.rights_awareness.rights)}
      </article>
      <article class="soft-card">
        <p class="feature-kicker">Recommended drafts</p>
        ${renderTags(data.generated_documents.map((item) => item.label))}
        <p>${escapeHtml(data.emotional_support)}</p>
        <p class="inline-note">${escapeHtml(data.disclaimer)}</p>
      </article>
    </div>

    ${
      data.ai_companion
        ? `<article class="soft-card"><p class="feature-kicker">AI companion guidance</p><p>${formatMultiline(data.ai_companion)}</p></article>`
        : ""
    }

    <article class="soft-card">
      <p class="feature-kicker">Matched law references</p>
      ${renderReferences(data.matched_laws)}
    </article>
  `;
}

function renderDocument(data) {
  const nextSteps = data.recommended_next_steps
    .map(
      (step) => `
        <article class="timeline-step">
          <span>Step ${step.step}</span>
          <h3>${escapeHtml(step.title)}</h3>
          ${renderList(step.items)}
        </article>
      `
    )
    .join("");

  elements.documentResults.innerHTML = `
    <article class="paper-card">
      <p class="feature-kicker">Generated draft</p>
      <h3>${escapeHtml(data.title)}</h3>
      <pre>${escapeHtml(data.draft)}</pre>
    </article>
    <article class="soft-card">
      <p class="feature-kicker">Recommended next steps</p>
      ${nextSteps}
      <p class="inline-note">${escapeHtml(data.disclaimer)}</p>
    </article>
  `;
}

function renderRights(data) {
  elements.rightsResults.innerHTML = `
    <article class="soft-card">
      <p class="feature-kicker">Rights category</p>
      <h3>${escapeHtml(data.title)}</h3>
      <p>${escapeHtml(data.summary)}</p>
      <h3>Key rights</h3>
      ${renderList(data.rights)}
      <h3>Immediate steps</h3>
      ${renderList(data.steps)}
      <p class="inline-note">${escapeHtml(data.disclaimer)}</p>
    </article>
    <article class="soft-card">
      <p class="feature-kicker">Primary references</p>
      ${renderReferences(data.references)}
    </article>
  `;
}

function renderSearch(data) {
  if (!data.results.length) {
    elements.searchResults.innerHTML = `
      <p class="empty-title">No matches found</p>
      <p>Try broader words like arrest, equality, eviction, police, salary, complaint, or fraud.</p>
    `;
    return;
  }
  elements.searchResults.innerHTML = `
    <div class="search-grid">
      ${data.results
        .map(
          (item) => `
            <article class="law-card">
              <header>
                <strong>${escapeHtml(item.citation)}</strong>
                <span>${escapeHtml(item.source_label)}</span>
              </header>
              <p><strong>${escapeHtml(item.title)}</strong></p>
              <p>${escapeHtml(item.snippet)}</p>
            </article>
          `
        )
        .join("")}
    </div>
  `;
}

function appendMessage(role, content, citations = []) {
  const article = document.createElement("article");
  article.className = `message ${role === "assistant" ? "assistant-message" : "user-message"}`;
  article.innerHTML = `
    <span class="message-role">${role === "assistant" ? "Public Defender AI" : "You"}</span>
    <p>${formatMultiline(content)}</p>
    ${
      citations.length
        ? `<div class="badge-row">${citations
            .slice(0, 3)
            .map((item) => `<span class="tag">${escapeHtml(item.citation)}</span>`)
            .join("")}</div>`
        : ""
    }
  `;
  elements.chatMessages.appendChild(article);
  elements.chatMessages.scrollTop = elements.chatMessages.scrollHeight;
}

function renderConversation(data) {
  elements.conversationResults.innerHTML = `
    <article class="soft-card">
      <p class="feature-kicker">Scenario</p>
      <h3>${escapeHtml(data.scenario)} conversation</h3>
      <p>Goal: ${escapeHtml(data.goal)}</p>
      <div class="documents-grid">
        ${data.script
          .map(
            (line) => `
              <article class="script-line">
                <strong>${escapeHtml(line.speaker)}</strong>
                <p>${escapeHtml(line.line)}</p>
              </article>
            `
          )
          .join("")}
      </div>
    </article>
    <article class="soft-card">
      <p class="feature-kicker">Coaching notes</p>
      ${data.coach_note ? `<p>${formatMultiline(data.coach_note)}</p>` : ""}
      <h3>Tips</h3>
      ${renderList(data.tips)}
      <p class="inline-note">${escapeHtml(data.disclaimer)}</p>
    </article>
  `;
}

function showView(viewId) {
  const targetId = viewId || "home";
  document.body.dataset.view = targetId;

  document.querySelectorAll(".view-section").forEach((section) => {
    section.classList.toggle("active", section.id === targetId);
  });

  document.querySelectorAll("[data-nav]").forEach((link) => {
    link.classList.toggle("active", link.getAttribute("href") === `#${targetId}`);
  });

  window.scrollTo({ top: 0, behavior: "smooth" });
}

function navigateToView(targetHash) {
  const targetId = (targetHash || "#home").replace("#", "") || "home";
  if (window.location.hash !== `#${targetId}`) {
    window.history.pushState(null, "", `#${targetId}`);
  }
  showView(targetId);
}

async function loadHealth() {
  try {
    const data = await requestJSON("/api/health");
    elements.ipcCount.textContent = data.counts.ipc;
    elements.crpcCount.textContent = data.counts.crpc;
    elements.constitutionCount.textContent = data.counts.constitution;
    elements.aiStatusBadge.textContent = data.ai_enabled ? "Anthropic connected" : "Local mode";
    elements.appModeNote.textContent = data.ai_enabled
      ? `Anthropic enabled with ${data.model}. Local legal corpus still grounds the responses.`
      : "Works with structured local guidance even before you add an Anthropic API key.";
  } catch (error) {
    elements.aiStatusBadge.textContent = "Offline";
    elements.appModeNote.textContent = "Health check failed. The UI is still available, but the server may not be running.";
  }
}

function initializeNavigation() {
  document.querySelectorAll("[data-scroll]").forEach((button) => {
    button.addEventListener("click", () => {
      navigateToView(button.dataset.scroll || "#home");
    });
  });

  document.querySelectorAll("[data-nav]").forEach((link) => {
    link.addEventListener("click", (event) => {
      event.preventDefault();
      const href = link.getAttribute("href") || "#home";
      navigateToView(href);
    });
  });

  window.addEventListener("hashchange", () => {
    showView((window.location.hash || "#home").slice(1));
  });

  showView((window.location.hash || "#home").slice(1));
}

async function loadRights(category = "arrest") {
  document.querySelectorAll("[data-rights]").forEach((button) => {
    button.classList.toggle("active", button.dataset.rights === category);
  });
  elements.rightsResults.innerHTML = "<p>Loading rights...</p>";
  try {
    const data = await requestJSON(`/api/rights/${encodeURIComponent(category)}?language=${state.language}`);
    renderRights(data);
  } catch (error) {
    elements.rightsResults.innerHTML = `<p>${escapeHtml(error.message)}</p>`;
  }
}

elements.languageSelect.addEventListener("change", async (event) => {
  state.language = event.target.value;
  applyTranslations();
  await loadRights(document.querySelector("[data-rights].active")?.dataset.rights || "arrest");
});

elements.analysisForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const payload = {
    issue: document.getElementById("issueInput").value.trim(),
    location: document.getElementById("locationInput").value.trim() || "India",
    urgency: document.getElementById("urgencyInput").value,
    documents: csvToList(document.getElementById("documentsInput").value),
    extra_details: document.getElementById("detailsInput").value.trim(),
    preferred_language: state.language,
  };
  if (!payload.issue) return;
  setLoading(elements.analysisResults, true);
  elements.analysisResults.innerHTML = "<p>Analyzing your situation...</p>";
  try {
    const data = await requestJSON("/api/analyze", { method: "POST", body: JSON.stringify(payload) });
    renderAnalysis(data);
  } catch (error) {
    elements.analysisResults.innerHTML = `<p>${escapeHtml(error.message)}</p>`;
  } finally {
    setLoading(elements.analysisResults, false);
  }
});

elements.documentForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const payload = {
    document_type: document.getElementById("documentType").value,
    user_name: document.getElementById("userNameInput").value.trim() || "[Your Name]",
    respondent_name: document.getElementById("respondentInput").value.trim() || "[Other Party Name]",
    location: document.getElementById("documentLocationInput").value.trim() || "India",
    issue: document.getElementById("documentIssueInput").value.trim(),
    facts: document.getElementById("documentFactsInput").value.trim(),
    relief_sought: document.getElementById("documentReliefInput").value.trim(),
    documents: csvToList(document.getElementById("documentDocsInput").value),
    preferred_language: state.language,
    urgency: "medium",
    document_details: {},
  };
  if (!payload.issue || !payload.facts) return;
  setLoading(elements.documentResults, true);
  elements.documentResults.innerHTML = "<p>Generating your draft...</p>";
  try {
    const data = await requestJSON("/api/generate-document", { method: "POST", body: JSON.stringify(payload) });
    renderDocument(data);
  } catch (error) {
    elements.documentResults.innerHTML = `<p>${escapeHtml(error.message)}</p>`;
  } finally {
    setLoading(elements.documentResults, false);
  }
});

document.querySelectorAll("[data-rights]").forEach((button) => {
  button.addEventListener("click", async () => {
    await loadRights(button.dataset.rights);
  });
});

elements.searchForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const query = document.getElementById("lawSearchInput").value.trim();
  const source = document.getElementById("lawSourceSelect").value;
  if (!query) return;
  setLoading(elements.searchResults, true);
  elements.searchResults.innerHTML = "<p>Searching the legal corpus...</p>";
  try {
    const params = new URLSearchParams({ query });
    if (source) params.set("source", source);
    const data = await requestJSON(`/api/search?${params.toString()}`);
    renderSearch(data);
  } catch (error) {
    elements.searchResults.innerHTML = `<p>${escapeHtml(error.message)}</p>`;
  } finally {
    setLoading(elements.searchResults, false);
  }
});

elements.chatForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const message = document.getElementById("chatMessageInput").value.trim();
  if (!message) return;

  const payload = {
    message,
    issue: message,
    location: document.getElementById("chatLocationInput").value.trim() || "India",
    urgency: document.getElementById("chatUrgencyInput").value,
    documents: csvToList(document.getElementById("chatDocumentsInput").value),
    preferred_language: state.language,
    history: state.chatHistory,
  };

  appendMessage("user", message);
  document.getElementById("chatMessageInput").value = "";

  try {
    const data = await requestJSON("/api/chat", { method: "POST", body: JSON.stringify(payload) });
    state.chatHistory.push({ role: "user", content: message });
    state.chatHistory.push({ role: "assistant", content: data.reply });
    appendMessage("assistant", data.reply, data.citations);
  } catch (error) {
    appendMessage("assistant", `There was a problem: ${error.message}`);
  }
});

elements.conversationForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const payload = {
    issue: document.getElementById("conversationIssueInput").value.trim(),
    location: document.getElementById("conversationLocationInput").value.trim() || "India",
    urgency: document.getElementById("conversationUrgencyInput").value,
    documents: csvToList(document.getElementById("conversationDocumentsInput").value),
    preferred_language: state.language,
    counterpart: document.getElementById("counterpartInput").value,
    goal: document.getElementById("goalInput").value.trim() || "understand next steps",
    tone: "calm",
  };
  if (!payload.issue) return;
  setLoading(elements.conversationResults, true);
  elements.conversationResults.innerHTML = "<p>Preparing your script...</p>";
  try {
    const data = await requestJSON("/api/simulate-conversation", { method: "POST", body: JSON.stringify(payload) });
    renderConversation(data);
  } catch (error) {
    elements.conversationResults.innerHTML = `<p>${escapeHtml(error.message)}</p>`;
  } finally {
    setLoading(elements.conversationResults, false);
  }
});

async function init() {
  applyTranslations();
  initializeNavigation();
  await loadHealth();
  await loadRights("arrest");
}

init();
