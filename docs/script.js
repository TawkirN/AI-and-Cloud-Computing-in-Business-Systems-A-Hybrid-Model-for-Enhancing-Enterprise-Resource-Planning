const PASS_HASH = "5b484d8b2799daf74779ce686501847d4a08b5e917c1e8395e1da7f7e73bce0d";
const EMAIL_TEMPLATE = [
  "Subject: Password request for ERP accepted manuscript download",
  "",
  "Hello Md Anisur Rahman Chowdhury,",
  "I followed the GitHub profile, subscribed to the YouTube channel, and would like the password for the encrypted ERP accepted manuscript package.",
  "Name:",
  "Institution:",
  "Purpose of use:",
  "",
  "Regards,",
  "",
].join("\n");

const DATA_URL = "assets/data/research_data.json";

const ARCH_STEPS = {
  collection: {
    title: "Data collection and ERP metadata modeling",
    text:
      "The paper uses the ERP Module-Table Dependency Dataset to model module codes, dependency counts, table counts, and complexity-oriented features for prediction.",
    bullets: [
      "Repository-backed source: paper methodology section.",
      "Target is module-level dependency or optimization-relevant prediction.",
      "Problem framing centers on ERP inter-module relationships.",
    ],
  },
  preprocessing: {
    title: "Preprocessing pipeline",
    text:
      "Missing values are handled, categorical features are encoded, numerical values are normalized, and linked ERP records are turned into ordered sequences for the model.",
    bullets: [
      "Missing values: impute or drop when restoration is not possible.",
      "Encoding: one-hot or embeddings for categorical module features.",
      "Sequence construction: convert module links into temporal-style sequences.",
    ],
  },
  bilstm: {
    title: "BiLSTM sequence modeling",
    text:
      "Bidirectional LSTM layers capture dependencies from both earlier and later ERP modules, which is useful when module effects depend on broader context rather than a single local transition.",
    bullets: [
      "Forward and backward hidden states are concatenated.",
      "The model captures non-linear inter-module relationships.",
      "This is the core deep sequence layer in the proposed framework.",
    ],
  },
  attention: {
    title: "Attention-based interpretability",
    text:
      "An attention layer reweights hidden states so the model can focus on the ERP modules that matter most to the final prediction and expose their relative importance.",
    bullets: [
      "Module_5 receives the highest reported attention score: 0.17.",
      "Attention supports interpretability beyond aggregate accuracy.",
      "The module weighting aligns with risk and load-balancing discussions.",
    ],
  },
  cloud: {
    title: "Cloud ERP integration pathway",
    text:
      "The paper frames the trained model as a cloud-native microservice that can influence load management, resource scheduling, and fault tolerance in SaaS-style ERP deployments.",
    bullets: [
      "Dynamic resource allocation uses attention-weighted compute demand.",
      "Fault-prone dependency hubs can be surfaced earlier.",
      "The paper describes integration formally, not as a verified live deployment.",
    ],
  },
};

let researchData = null;
let trainingChart = null;
let performanceChart = null;
let attentionChart = null;
let radarChart = null;

function byId(id) {
  return document.getElementById(id);
}

function queryAll(selector) {
  return Array.from(document.querySelectorAll(selector));
}

async function sha256(value) {
  const data = new TextEncoder().encode(value);
  const hash = await crypto.subtle.digest("SHA-256", data);
  return Array.from(new Uint8Array(hash))
    .map((byte) => byte.toString(16).padStart(2, "0"))
    .join("");
}

function openGate() {
  const overlay = byId("download-gate");
  if (!overlay) return;
  overlay.classList.remove("is-hidden");
  document.body.classList.add("gate-locked");
  goToGateStep(1);
  syncGateButtons();
}

function closeGate() {
  const overlay = byId("download-gate");
  if (!overlay) return;
  overlay.classList.add("is-hidden");
  document.body.classList.remove("gate-locked");
}

function goToGateStep(step) {
  queryAll("[data-gate-step]").forEach((node) => {
    node.classList.add("is-hidden");
  });
  const active = document.querySelector(`[data-gate-step="${step}"]`);
  if (active) {
    active.classList.remove("is-hidden");
  }
  const error = byId("gate-error");
  if (error) {
    error.classList.add("is-hidden");
  }
}

function gateStepOneReady() {
  const git = byId("gate-github");
  const yt = byId("gate-youtube");
  return Boolean(git && git.checked && yt && yt.checked);
}

function gateStepTwoReady() {
  const req = byId("gate-request");
  return Boolean(req && req.checked);
}

function continueGate(step) {
  if (step === 2 && !gateStepOneReady()) return;
  if (step === 3 && !gateStepTwoReady()) return;
  goToGateStep(step);
}

async function unlockDownloads() {
  const input = byId("gate-password");
  const error = byId("gate-error");
  if (!input) return;
  const hash = await sha256(input.value.trim());
  if (hash === PASS_HASH) {
    goToGateStep(4);
    input.value = "";
    return;
  }
  if (error) {
    error.classList.remove("is-hidden");
  }
  input.value = "";
}

function syncGateButtons() {
  const step1 = byId("gate-next-1");
  const step2 = byId("gate-next-2");
  if (step1) {
    step1.disabled = !gateStepOneReady();
  }
  if (step2) {
    step2.disabled = !gateStepTwoReady();
  }
}

async function copyEmailTemplate(button) {
  const scopedTemplate = button?.previousElementSibling?.classList?.contains("email-template")
    ? button.previousElementSibling.textContent
    : "";
  const templateToCopy = (scopedTemplate || EMAIL_TEMPLATE).trimEnd();

  try {
    await navigator.clipboard.writeText(templateToCopy);
    if (!button) return;
    const previous = button.textContent;
    button.textContent = "Copied";
    setTimeout(() => {
      button.textContent = previous;
    }, 1500);
  } catch {
    window.prompt("Copy the email template:", templateToCopy);
  }
}

function toggleNav() {
  const links = byId("navLinks");
  if (!links) return;
  links.classList.toggle("is-open");
}

function closeNav() {
  const links = byId("navLinks");
  if (!links) return;
  links.classList.remove("is-open");
}

function updateScrollProgress() {
  const bar = byId("scrollProgress");
  if (!bar) return;
  const max = document.documentElement.scrollHeight - window.innerHeight;
  const pct = max > 0 ? (window.scrollY / max) * 100 : 0;
  bar.style.width = `${pct}%`;
}

function updateCompactNav() {
  const nav = byId("siteNav");
  if (!nav) return;
  nav.classList.toggle("is-compact", window.scrollY > 50);
}

function updateBackToTop() {
  const button = byId("backToTop");
  if (!button) return;
  button.classList.toggle("is-visible", window.scrollY > 480);
}

function initScrollSpy() {
  const sections = queryAll("section[id], header[id]");
  const links = queryAll(".nav-links a[href^='#']");
  if (!sections.length || !links.length) return;
  const pairs = links
    .map((link) => {
      const id = link.getAttribute("href").slice(1);
      return { link, target: byId(id) };
    })
    .filter((pair) => pair.target);

  function apply() {
    const offset = window.scrollY + 140;
    let current = pairs[0];
    pairs.forEach((pair) => {
      if (pair.target.offsetTop <= offset) {
        current = pair;
      }
    });
    pairs.forEach((pair) => pair.link.classList.remove("is-active"));
    if (current) current.link.classList.add("is-active");
  }

  window.addEventListener("scroll", apply, { passive: true });
  apply();
}

function initReveal() {
  const nodes = queryAll(".reveal");
  if (!nodes.length || !("IntersectionObserver" in window)) return;
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
        }
      });
    },
    { threshold: 0.16 }
  );
  nodes.forEach((node) => observer.observe(node));
}

function animateNumber(el, targetValue, suffix) {
  const start = performance.now();
  const duration = 1200;
  const numeric = Number(targetValue);
  const decimals = String(targetValue).includes(".") ? 1 : 0;

  function step(now) {
    const ratio = Math.min((now - start) / duration, 1);
    const eased = 1 - Math.pow(1 - ratio, 3);
    const value = (numeric * eased).toFixed(decimals);
    el.textContent = `${value}${suffix}`;
    if (ratio < 1) {
      requestAnimationFrame(step);
    }
  }

  requestAnimationFrame(step);
}

function initCounters() {
  const counters = queryAll("[data-counter]");
  if (!counters.length || !("IntersectionObserver" in window)) return;
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        const el = entry.target;
        if (el.dataset.counted === "true") return;
        el.dataset.counted = "true";
        animateNumber(el, el.dataset.counter, el.dataset.suffix || "");
      });
    },
    { threshold: 0.45 }
  );
  counters.forEach((counter) => observer.observe(counter));
}

async function loadResearchData() {
  try {
    const response = await fetch(DATA_URL);
    if (!response.ok) throw new Error(`Failed to load ${DATA_URL}`);
    researchData = await response.json();
    return researchData;
  } catch (error) {
    console.error(error);
    return null;
  }
}

function populateDerivedNarrative(data) {
  const bestBaseline = data.baseline_metrics
    .filter((item) => item.model !== "BiLSTM-Attention")
    .sort((a, b) => b.accuracy - a.accuracy)[0];
  const delta = (91.2 - bestBaseline.accuracy).toFixed(1);
  const deltaNode = byId("bestBaselineDelta");
  if (deltaNode) deltaNode.textContent = `${delta}%`;

  const topAttention = data.attention_scores
    .slice()
    .sort((a, b) => b.attention_score - a.attention_score)[0];
  const topAttentionNode = byId("topAttentionModule");
  if (topAttentionNode) {
    topAttentionNode.textContent = `${topAttention.module} (${topAttention.attention_score.toFixed(2)})`;
  }

  const metadataNode = byId("metadataNote");
  if (metadataNode) {
    metadataNode.textContent = data.metadata.publication.metadata_note;
  }
}

function initArchitectureExplorer() {
  const buttons = queryAll("[data-arch-step]");
  const titleNode = byId("archDetailTitle");
  const textNode = byId("archDetailText");
  const listNode = byId("archDetailList");
  if (!buttons.length || !titleNode || !textNode || !listNode) return;

  function render(stepKey) {
    const payload = ARCH_STEPS[stepKey];
    if (!payload) return;
    buttons.forEach((button) => {
      button.classList.toggle("is-active", button.dataset.archStep === stepKey);
    });
    titleNode.textContent = payload.title;
    textNode.textContent = payload.text;
    listNode.innerHTML = payload.bullets.map((item) => `<li>${item}</li>`).join("");
  }

  buttons.forEach((button) => {
    button.addEventListener("click", () => render(button.dataset.archStep));
  });

  render(buttons[0].dataset.archStep);
}

function chartFont() {
  return {
    family: "Sora, Segoe UI, sans-serif",
  };
}

function sharedChartOptions() {
  return {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        labels: {
          color: "#102433",
          font: chartFont(),
        },
      },
      tooltip: {
        backgroundColor: "rgba(11, 27, 41, 0.94)",
        titleFont: chartFont(),
        bodyFont: chartFont(),
      },
    },
    scales: {
      x: {
        ticks: {
          color: "#53687a",
          font: chartFont(),
        },
        grid: {
          color: "rgba(16, 59, 93, 0.06)",
        },
      },
      y: {
        ticks: {
          color: "#53687a",
          font: chartFont(),
        },
        grid: {
          color: "rgba(16, 59, 93, 0.08)",
        },
      },
    },
  };
}

function initPerformanceChart(data) {
  const canvas = byId("performanceChart");
  if (!canvas || typeof Chart === "undefined") return;
  const labels = data.baseline_metrics.map((item) => item.model.replace("Gated Recurrent Unit", "GRU"));
  performanceChart = new Chart(canvas, {
    type: "bar",
    data: {
      labels,
      datasets: [
        {
          label: "Accuracy",
          data: data.baseline_metrics.map((item) => item.accuracy),
          backgroundColor: "rgba(16, 59, 93, 0.82)",
          borderRadius: 10,
        },
        {
          label: "Precision",
          data: data.baseline_metrics.map((item) => item.precision),
          backgroundColor: "rgba(23, 126, 137, 0.72)",
          borderRadius: 10,
        },
        {
          label: "Recall",
          data: data.baseline_metrics.map((item) => item.recall),
          backgroundColor: "rgba(217, 119, 6, 0.72)",
          borderRadius: 10,
        },
        {
          label: "F1-score",
          data: data.baseline_metrics.map((item) => item.f1_score),
          backgroundColor: "rgba(181, 82, 92, 0.72)",
          borderRadius: 10,
        },
      ],
    },
    options: {
      ...sharedChartOptions(),
      scales: {
        ...sharedChartOptions().scales,
        y: {
          ...sharedChartOptions().scales.y,
          min: 75,
          max: 95,
          title: {
            display: true,
            text: "Score (%)",
            color: "#102433",
            font: chartFont(),
          },
        },
      },
    },
  });
}

function initAttentionChart(data) {
  const canvas = byId("attentionChart");
  if (!canvas || typeof Chart === "undefined") return;
  attentionChart = new Chart(canvas, {
    type: "doughnut",
    data: {
      labels: data.attention_scores.map((item) => item.module),
      datasets: [
        {
          data: data.attention_scores.map((item) => item.attention_score),
          backgroundColor: [
            "#5f7fa8",
            "#86b6f2",
            "#b7c2d1",
            "#f0a63b",
            "#17395c",
            "#5dbb8b",
            "#8c7ba8",
            "#c26a3d",
            "#757e89",
            "#b7791f",
          ],
          borderWidth: 2,
          borderColor: "#fffdfa",
        },
      ],
    },
    options: {
      ...sharedChartOptions(),
      cutout: "58%",
      scales: {},
    },
  });
}

function initRadarChart(data) {
  const canvas = byId("radarChart");
  if (!canvas || typeof Chart === "undefined") return;
  const rf = data.baseline_metrics.find((item) => item.model === "Random Forest");
  const gru = data.baseline_metrics.find((item) => item.model === "Gated Recurrent Unit");
  const proposed = data.baseline_metrics.find((item) => item.model === "BiLSTM-Attention");
  radarChart = new Chart(canvas, {
    type: "radar",
    data: {
      labels: ["Precision", "Recall", "F1-score", "Accuracy"],
      datasets: [
        {
          label: "Random Forest",
          data: [rf.precision, rf.recall, rf.f1_score, rf.accuracy],
          borderColor: "rgba(23, 126, 137, 0.86)",
          backgroundColor: "rgba(23, 126, 137, 0.14)",
        },
        {
          label: "GRU",
          data: [gru.precision, gru.recall, gru.f1_score, gru.accuracy],
          borderColor: "rgba(217, 119, 6, 0.86)",
          backgroundColor: "rgba(217, 119, 6, 0.14)",
        },
        {
          label: "BiLSTM-Attention",
          data: [proposed.precision, proposed.recall, proposed.f1_score, proposed.accuracy],
          borderColor: "rgba(16, 59, 93, 0.94)",
          backgroundColor: "rgba(16, 59, 93, 0.14)",
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: sharedChartOptions().plugins,
      scales: {
        r: {
          min: 75,
          max: 95,
          ticks: {
            color: "#53687a",
            backdropColor: "transparent",
            font: chartFont(),
          },
          pointLabels: {
            color: "#102433",
            font: chartFont(),
          },
          grid: {
            color: "rgba(16, 59, 93, 0.08)",
          },
          angleLines: {
            color: "rgba(16, 59, 93, 0.08)",
          },
        },
      },
    },
  });
}

function trainingDataset(data, mode) {
  const labels = data.training_curves.data.map((row) => row.epoch);
  if (mode === "loss") {
    return {
      labels,
      datasets: [
        {
          label: "Training loss",
          data: data.training_curves.data.map((row) => row.training_loss),
          borderColor: "#b5525c",
          backgroundColor: "rgba(181, 82, 92, 0.14)",
          tension: 0.24,
          fill: false,
        },
        {
          label: "Validation loss",
          data: data.training_curves.data.map((row) => row.validation_loss),
          borderColor: "#d97706",
          backgroundColor: "rgba(217, 119, 6, 0.14)",
          tension: 0.24,
          fill: false,
        },
      ],
      suggestedMin: 0.15,
      suggestedMax: 0.95,
      axisLabel: "Loss",
    };
  }
  return {
    labels,
    datasets: [
      {
        label: "Training accuracy",
        data: data.training_curves.data.map((row) => row.training_accuracy),
        borderColor: "#103b5d",
        backgroundColor: "rgba(16, 59, 93, 0.14)",
        tension: 0.24,
        fill: false,
      },
      {
        label: "Validation accuracy",
        data: data.training_curves.data.map((row) => row.validation_accuracy),
        borderColor: "#177e89",
        backgroundColor: "rgba(23, 126, 137, 0.14)",
        tension: 0.24,
        fill: false,
      },
    ],
    suggestedMin: 78,
    suggestedMax: 97,
    axisLabel: "Accuracy (%)",
  };
}

function renderTrainingChart(data, mode) {
  const canvas = byId("trainingChart");
  if (!canvas || typeof Chart === "undefined") return;
  const payload = trainingDataset(data, mode);

  if (trainingChart) {
    trainingChart.destroy();
  }

  trainingChart = new Chart(canvas, {
    type: "line",
    data: {
      labels: payload.labels,
      datasets: payload.datasets,
    },
    options: {
      ...sharedChartOptions(),
      scales: {
        ...sharedChartOptions().scales,
        x: {
          ...sharedChartOptions().scales.x,
          title: {
            display: true,
            text: "Epoch",
            color: "#102433",
            font: chartFont(),
          },
        },
        y: {
          ...sharedChartOptions().scales.y,
          suggestedMin: payload.suggestedMin,
          suggestedMax: payload.suggestedMax,
          title: {
            display: true,
            text: payload.axisLabel,
            color: "#102433",
            font: chartFont(),
          },
        },
      },
    },
  });
}

function initTrainingToggle(data) {
  const buttons = queryAll("[data-training-mode]");
  if (!buttons.length) return;

  function apply(mode) {
    buttons.forEach((button) => {
      button.classList.toggle("is-active", button.dataset.trainingMode === mode);
    });
    renderTrainingChart(data, mode);
  }

  buttons.forEach((button) => {
    button.addEventListener("click", () => apply(button.dataset.trainingMode));
  });

  apply("accuracy");
}

async function initDataDrivenUI() {
  const data = await loadResearchData();
  if (!data) return;
  populateDerivedNarrative(data);
  initArchitectureExplorer();
  initPerformanceChart(data);
  initAttentionChart(data);
  initRadarChart(data);
  initTrainingToggle(data);
}

function initShell() {
  const navToggle = byId("navToggle");
  if (navToggle) navToggle.addEventListener("click", toggleNav);
  queryAll(".nav-links a").forEach((link) => link.addEventListener("click", closeNav));
  queryAll("[data-open-gate]").forEach((button) => button.addEventListener("click", openGate));
  queryAll("[data-close-gate]").forEach((button) => button.addEventListener("click", closeGate));
  ["gate-github", "gate-youtube", "gate-request"].forEach((id) => {
    const input = byId(id);
    if (input) {
      input.addEventListener("change", syncGateButtons);
    }
  });

  const gatePassword = byId("gate-password");
  if (gatePassword) {
    gatePassword.addEventListener("keydown", (event) => {
      if (event.key === "Enter") {
        event.preventDefault();
        unlockDownloads();
      }
    });
  }

  const gateOverlay = byId("download-gate");
  if (gateOverlay) {
    gateOverlay.addEventListener("click", (event) => {
      if (event.target === gateOverlay) {
        closeGate();
      }
    });
  }

  updateScrollProgress();
  updateCompactNav();
  updateBackToTop();
  initScrollSpy();
  initReveal();
  initCounters();
  syncGateButtons();
  window.addEventListener("scroll", updateScrollProgress, { passive: true });
  window.addEventListener("scroll", updateCompactNav, { passive: true });
  window.addEventListener("scroll", updateBackToTop, { passive: true });
  window.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      closeGate();
    }
  });

  const backToTop = byId("backToTop");
  if (backToTop) {
    backToTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));
  }
}

window.addEventListener("DOMContentLoaded", async () => {
  initShell();
  await initDataDrivenUI();
});
