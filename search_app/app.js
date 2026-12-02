const SCIENCE_TOPICS = [
  {
    id: "stem-cells",
    icon: "🧫",
    title: "Stem Cells & Regenerative Medicine",
    docCount: "5 Docs",
    summary:
      "Covers how embryonic, cardiac, cranial suture, and cancer stem cells develop, migrate through biological niches, and repair tissues or drive tumor growth.",
    highlights: "Hematopoietic niches, ZFN genome editing, glioblastoma A20, skull sutures",
    queries: [
      "stem cell development",
      "reservoir of regenerative cells in skull joints for head skeleton repair",
      "zinc-finger nuclease genome editing in human ESCs",
      "dormant multipotent stem cells in the mammalian heart",
      "targeting A20 glioblastoma stem cell survival"
    ]
  },
  {
    id: "genetics",
    icon: "🧬",
    title: "Genetics, Epigenetics & DNA Repair",
    docCount: "7 Docs",
    summary:
      "Explores DNA methylation in blood cells, chromatin looping, telomere elongation via PML bodies, RNA retroposition, and DNA replication checkpoints.",
    highlights: "PBMC methylome, CTCF Igf2 imprinting, Chk1 origins, cotton DNA extraction",
    queries: [
      "PBMC methylome and allele-specific methylation",
      "CTCF chromatin conformation restricting enhancer access to Igf2",
      "PML nuclear bodies inducing telomere elongation",
      "Chk1 checkpoint kinase dormant DNA replication origins",
      "how plants yield pure genomic DNA for PCR"
    ]
  },
  {
    id: "immunology",
    icon: "🦠",
    title: "Immunology, Virology & Infectious Disease",
    docCount: "7 Docs",
    summary:
      "Examines immune suppression in bone marrow, viral transmission during pregnancy, mosquito infectivity, microRNA targeting, and sepsis survival.",
    highlights: "MDSC S100A9/CD33, HCV pregnancy, Herpesvirus miR-27, Angiopoietin-1",
    queries: [
      "MDSC expansion via S100A9 and CD33 pathway",
      "mother to fetus viral transmission due to altered maternal immune system",
      "herpesvirus noncoding RNA degrading host microRNA",
      "mosquito infectivity of O'Nyong-Nyong virus opal stop codon",
      "Angiopoietin-1 survival in sepsis organ dysfunction"
    ]
  },
  {
    id: "neuro-imaging",
    icon: "🧠",
    title: "Brain, Neuroscience & Medical Imaging",
    docCount: "4 Docs",
    summary:
      "Focuses on diffusion tensor MRI in premature infant brains, mTOR signaling in temporal lobe epilepsy, whole-body angiography, and kidney imaging.",
    highlights: "Newborn white matter MRI, mTOR epilepsy, atheroma MRI, podocyte tracking",
    queries: [
      "diffusion tensor magnetic resonance imaging newborn cerebral white matter",
      "mammalian target of rapamycin signaling pathway in temporal lobe epilepsy",
      "whole body MRI angiography for arterial plaque burden",
      "multiphoton imaging of kidney glomerular podocytes in vivo"
    ]
  },
  {
    id: "metabolism",
    icon: "❤️",
    title: "Metabolism, Vascular & Autoimmune Health",
    docCount: "3 Docs",
    summary:
      "Investigates how obesity damages blood flow in abdominal fat, triggers insulin resistance and diabetes, and how sacroiliac joints inflame in arthritis.",
    highlights: "Visceral arterioles, beta-cell insulin resistance, spondyloarthropathy",
    queries: [
      "how severe excess body weight damages blood flow in deep abdominal fat",
      "relationship between high body fat and failure of the body to respond to insulin",
      "sacroiliac joint inflammation in ankylosing spondylitis"
    ]
  },
  {
    id: "biostats",
    icon: "🧪",
    title: "Biostatistics, Diagnostics & Drug Discovery",
    docCount: "4 Docs",
    summary:
      "Covers Bayesian model complexity criteria, bedside diagnostic likelihood ratios, child growth curves, and fluorescence assays for drug screening.",
    highlights: "Deviance information criterion, likelihood ratios, HTRF TR-FRET, UK growth charts",
    queries: [
      "simplifying likelihood ratios for diagnostic decisions",
      "Bayesian measures of model complexity and fit",
      "microarray empirical Bayesian models for pneumococcal serotypes",
      "HTRF fluorescence technology for high-throughput drug screening",
      "stature and weight growth reference curves for UK children"
    ]
  }
];

let currentMode = "keyword";

const form = document.getElementById("search-form");
const toggleBtns = document.querySelectorAll(".toggle-btn");
const queryInput = document.getElementById("query-input");
const searchBtn = document.getElementById("search-btn");
const topicSelect = document.getElementById("topic-select");
const presetSelect = document.getElementById("preset-select");
const statusEl = document.getElementById("status");
const resultsEl = document.getElementById("results");
const carouselTrack = document.getElementById("carousel-track");

// Initialize Topic Dropdown & Rotating Cards
function initUI() {
  SCIENCE_TOPICS.forEach((topic) => {
    const option = document.createElement("option");
    option.value = topic.id;
    option.textContent = `${topic.title} (${topic.docCount})`;
    topicSelect.appendChild(option);
  });

  // Duplicate cards twice for a seamless infinite horizontal loop
  const cardsData = [...SCIENCE_TOPICS, ...SCIENCE_TOPICS];
  cardsData.forEach((topic) => {
    carouselTrack.appendChild(createTopicCard(topic));
  });
}

function createTopicCard(topic) {
  const card = document.createElement("article");
  card.className = "topic-card";
  card.title = `Click to browse "${topic.title}" queries`;

  card.innerHTML = `
    <div class="card-top">
      <div class="card-icon">${topic.icon}</div>
      <span class="card-count">${topic.docCount}</span>
    </div>
    <h3 class="card-title">${topic.title}</h3>
    <p class="card-summary">${topic.summary}</p>
    <div class="card-scope"><strong>Covered scope:</strong> ${topic.highlights}</div>
  `;

  card.addEventListener("click", () => {
    topicSelect.value = topic.id;
    populatePresetQueries(topic.id);
    topicSelect.scrollIntoView({ behavior: "smooth", block: "center" });
  });

  return card;
}

// Toggle between Keyword Search & Semantic Search
toggleBtns.forEach((btn) => {
  btn.addEventListener("click", () => {
    toggleBtns.forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    currentMode = btn.dataset.mode;

    if (queryInput.value.trim()) {
      runSearch(queryInput.value.trim(), currentMode);
    }
  });
});

// Topic dropdown changes "Search for me" dropdown
topicSelect.addEventListener("change", () => {
  populatePresetQueries(topicSelect.value);
});

function populatePresetQueries(topicId) {
  presetSelect.innerHTML = "";

  if (!topicId) {
    presetSelect.disabled = true;
    const def = document.createElement("option");
    def.value = "";
    def.textContent = "-- Pick a topic first --";
    presetSelect.appendChild(def);
    return;
  }

  const topic = SCIENCE_TOPICS.find((t) => t.id === topicId);
  if (!topic) return;

  presetSelect.disabled = false;
  const promptOpt = document.createElement("option");
  promptOpt.value = "";
  promptOpt.textContent = `-- Choose a ${topic.title} query --`;
  presetSelect.appendChild(promptOpt);

  topic.queries.forEach((q) => {
    const opt = document.createElement("option");
    opt.value = q;
    opt.textContent = q;
    presetSelect.appendChild(opt);
  });
}

// Selecting a "Search for me" query automatically fills input & runs search
presetSelect.addEventListener("change", () => {
  const chosenQuery = presetSelect.value;
  if (!chosenQuery) return;
  queryInput.value = chosenQuery;
  runSearch(chosenQuery, currentMode);
});

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const query = queryInput.value.trim();
  if (!query) return;
  runSearch(query, currentMode);
});

async function runSearch(query, mode) {
  searchBtn.disabled = true;
  statusEl.textContent = "Searching...";
  resultsEl.innerHTML = "";

  try {
    const params = new URLSearchParams({ query, mode, top_k: "3" });
    const response = await fetch(`/api/search?${params.toString()}`);

    if (!response.ok) {
      throw new Error(`Request failed (${response.status})`);
    }

    const data = await response.json();
    renderResults(data.results, mode);
  } catch (err) {
    statusEl.textContent = `Error: ${err.message}`;
  } finally {
    searchBtn.disabled = false;
  }
}

function renderResults(results, mode) {
  const modeLabel = mode === "semantic" ? "Semantic Search" : "Keyword Search (TF-IDF)";

  if (!results || results.length === 0) {
    statusEl.textContent = `No results found (${modeLabel}).`;
    return;
  }

  statusEl.textContent = `Showing top ${results.length} results using ${modeLabel}:`;

  results.forEach((item, index) => {
    const card = document.createElement("article");
    card.className = "result-item";

    const meta = document.createElement("div");
    meta.className = "result-meta";
    meta.textContent = `Rank ${index + 1} | Doc ID: ${item.doc_id} | Score: ${item.score.toFixed(4)}`;

    const title = document.createElement("h2");
    title.className = "result-title";
    title.textContent = item.title || "(Untitled)";

    const text = document.createElement("p");
    text.className = "result-text";
    text.textContent = item.text || "";

    card.appendChild(meta);
    card.appendChild(title);
    card.appendChild(text);
    resultsEl.appendChild(card);
  });
}

initUI();
