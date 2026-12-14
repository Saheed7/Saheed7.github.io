"""Generates the static portfolio site into the folder given as argv[1]."""
import sys, os, html

OUT = sys.argv[1]
GH = "https://github.com/Saheed7"
MEDIUM = "https://medium.com/@kayodesaheed"
SCHOLAR = "https://scholar.google.com/citations?user=faYh6iIAAAAJ&amp;hl=en"
SITE_URL = "https://saheed7.github.io/"
NAME = "Kayode Yakub Saheed"
EMAIL = "kayodesaheed@gmail.com"

NAV = [("index.html", "Home"), ("about.html", "About"), ("services.html", "Services"),
       ("work.html", "Work"), ("writing.html", "Writing"), ("research.html", "Research")]

GH_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 .5a11.5 11.5 0 0 0-3.64 22.41c.58.1.79-.25.79-.56v-2c-3.2.7-3.88-1.37-3.88-1.37-.52-1.33-1.28-1.69-1.28-1.69-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.68 0-1.25.45-2.28 1.18-3.08-.12-.29-.51-1.46.11-3.04 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.77 0c2.2-1.49 3.17-1.18 3.17-1.18.62 1.58.23 2.75.11 3.04.74.8 1.18 1.83 1.18 3.08 0 4.41-2.69 5.38-5.25 5.67.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 12 .5z"/></svg>'


def esc(s):
    return html.escape(s, quote=False)


def page(fname, title, desc, body):
    links = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{t}</a>' for h, t in NAV)
    canon = SITE_URL + ("" if fname == "index.html" else fname)
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="A personal portfolio website for a machine learning and AI engineer, with pages for about, services, case studies, writing and research. It is a clean, light, multi-page site with a teal accent, project cards, credentials and a contact band. Similar to a developer or data scientist portfolio.">
<meta name="description" content="{desc}">
<meta name="author" content="{NAME}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE_URL}assets/img/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@112,600;112,700;112,800&amp;family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
<header class="nav">
  <div class="wrap">
    <a class="brand" href="index.html"><i>KYS</i>Kayode Yakub Saheed</a>
    <button class="navbtn" type="button" aria-label="Open menu" aria-expanded="false">&#9776;</button>
    <nav class="links" aria-label="Main">{links}</nav>
  </div>
</header>
<main>
{body}
</main>
<footer>
  <div class="wrap">
    <div>&copy; <span id="year">2026</span> {NAME}. Machine Learning and AI Engineer.</div>
    <nav aria-label="Footer">
      <a href="{GH}">GitHub</a>
      <a href="{MEDIUM}">Medium</a>
      <a href="{SCHOLAR}">Google Scholar</a>
      <a href="healthcare-ai.html">Healthcare AI</a>
      <a href="fintech-ai.html">FinTech and Insurance AI</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
    </nav>
  </div>
</footer>
<script src="assets/js/main.js"></script>
</body>
</html>
"""
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(doc)


# ---------------------------------------------------------------- shared blocks

CONTACT = f"""
<section class="band deep" id="contact">
  <div class="wrap cta">
    <div>
      <h2>{{heading}}</h2>
      <p class="lead mute" style="color:#b9d3d5">{{text}}</p>
    </div>
    <ul class="contact">
      <li><a href="mailto:{EMAIL}">Email <span>{EMAIL}</span></a></li>
      <li><a href="{GH}">GitHub <span>github.com/Saheed7</span></a></li>
      <li><a href="{MEDIUM}">Medium <span>medium.com/@kayodesaheed</span></a></li>
      <li><a href="{SCHOLAR}">Google Scholar <span>Publications and citations</span></a></li>
    </ul>
  </div>
</section>"""


def contact(heading, text):
    return CONTACT.replace("{heading}", heading).replace("{text}", text)


HOW = [
    ("Agree the metric and the acceptance test",
     "Before any code, we write down the business number we are moving, today's baseline, and the test that proves the system works. Usually a golden evaluation set built with the people who own the outcome.",
     "Week 1"),
    ("Discover with the people who do the work",
     "I sit with the operators, analysts and clinicians who will use the system, audit the data that actually exists, and run an early security, privacy and compliance review so nothing blocks go-live later.",
     "Week 1 to 2"),
    ("Ship a thin end-to-end slice",
     "A working path from data to user inside your cloud, your repos and your identity provider, demoed on real data every week. Architecture choices are written down as short decision records.",
     "Weeks 2 to 4"),
    ("Evaluate on every change",
     "Offline evals, LLM-as-judge with human calibration, red-teaming for prompt injection and data leakage, and regression gates in CI. A release that lowers the agreed metric does not ship.",
     "Every sprint"),
    ("Deploy with guardrails and observability",
     "Containerised services with CI/CD, human-in-the-loop approvals where actions carry risk, tracing, drift and cost monitoring, and a tested rollback. Latency and cost per request are tracked like accuracy.",
     "Go-live"),
    ("Hand over, then improve",
     "Runbooks, model and system cards, dashboards and pairing sessions so your team owns it. After launch, the same evals and monitors drive the next round of improvements.",
     "After launch"),
]


def how_block():
    items = "".join(
        f'<li><h3>{t}</h3><p>{d}</p><span class="when">{w}</span></li>' for t, d, w in HOW)
    return f'<ol class="steps">{items}</ol>'


MODELS = [
    ("Full-time role", "Preferred", True,
     ["Machine Learning Engineer, AI Engineer, or Applied / Research Scientist",
      "Senior or staff level, US based",
      "Remote, hybrid or on-site",
      "Flexible start date"],
     "Talk about a role"),
    ("Contract or contract-to-hire", "3 to 6 months", False,
     ["Forward deployed inside your team to ship one system",
      "Discovery, build, deployment and handover",
      "Weekly demos against the agreed metric"],
     "Discuss a contract"),
    ("Focused build", "2 to 6 weeks, fixed scope", False,
     ["RAG or knowledge assistant, agent workflow, or MLOps pipeline",
      "Written scope, acceptance test and timeline up front",
      "Delivered in your cloud with CI/CD and docs"],
     "Scope a build"),
    ("Advisory and research", "Flexible", False,
     ["AI governance and risk reviews (NIST AI RMF, HIPAA, GDPR)",
      "Evaluation design and model audits",
      "Technical due diligence and research collaboration"],
     "Start a conversation"),
]


def models_block():
    out = []
    for t, term, best, items, cta in MODELS:
        lis = "".join(f"<li>{i}</li>" for i in items)
        out.append(f'<div class="card{" best" if best else ""}"><div class="term">{term}</div>'
                   f'<h3>{t}</h3><ul>{lis}</ul><a class="btn{" solid" if best else ""}" href="index.html#contact">{cta}</a></div>')
    return f'<div class="grid g4 models">{"".join(out)}</div>'


CREDS = [
    ("Claude Certified Architect", "Anthropic"),
    ("AWS Certified Machine Learning, Specialty", "Amazon Web Services"),
    ("AI Product Management", "Duke University"),
    ("IBM AI Product Manager", "IBM"),
    ("AWS Cloud Solutions Architect Professional Certificate", "Amazon Web Services"),
    ("Google Project Management: Professional Certificate", "Google"),
]


def creds_block():
    return '<ul class="creds">' + "".join(
        f"<li><b>{t}</b><span>{i}</span></li>" for t, i in CREDS) + "</ul>"


# ---------------------------------------------------------------- HOME

ICON = {
    "data": '<svg viewBox="0 0 24 24"><ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/></svg>',
    "search": '<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/></svg>',
    "agent": '<svg viewBox="0 0 24 24"><rect x="4" y="7" width="16" height="12" rx="3"/><path d="M12 3v4M9 12h.01M15 12h.01M9 16h6"/></svg>',
    "shield": '<svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg>',
    "rocket": '<svg viewBox="0 0 24 24"><path d="M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2"/><path d="M9 15l-3-3c1-4 5-9 14-9 0 9-5 13-9 14z"/><circle cx="15" cy="9" r="1.6"/></svg>',
    "chart": '<svg viewBox="0 0 24 24"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>',
    "cog": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/></svg>',
    "flask": '<svg viewBox="0 0 24 24"><path d="M9 3h6M10 3v6L4.5 19a1.5 1.5 0 0 0 1.3 2h12.4a1.5 1.5 0 0 0 1.3-2L14 9V3"/><path d="M7 15h10"/></svg>',
}

PIPE = [
    ("data", "Data and documents", "Ingestion, de-identification, feature and document pipelines"),
    ("search", "Retrieval and features", "Hybrid search, reranking, vector stores, feature stores"),
    ("agent", "Models and agents", "PyTorch, TensorFlow, LLMs, LangGraph and tool-using agents"),
    ("shield", "Evals and guardrails", "Golden sets, LLM judges, red-teaming, human approvals"),
    ("rocket", "Production", "Docker, Kubernetes, CI/CD, MLflow, monitoring on AWS and GCP"),
]

pipe = "".join(
    f'<li><span class="dot">{ICON[i]}</span><div><strong>{t}</strong><small>{s}</small></div></li>'
    for i, t, s in PIPE)

STALL = [
    ("Confident, wrong answers",
     "A model that sounds right but cannot show its source will not survive its first audit.",
     "I ground generation in retrieved evidence with citations and make the system refuse when the evidence is missing. My medical RAG service declines 90% of out-of-corpus questions instead of guessing."),
    ("It fails the security and compliance review",
     "Most pilots are built without the controls a regulated business needs, then stall at review.",
     "Privacy and security are designed in from day one: de-identification, PII redaction, access control, audit logs, and HIPAA and GDPR-aligned documentation. That comes from a decade of cybersecurity research."),
    ("Nobody owns it after go-live",
     "Models drift, costs creep, and the team that built it moves on.",
     "Every system ships with monitoring for drift, quality, latency and cost, a model registry and lineage, runbooks, and an owner on your side who has been trained to run it."),
    ("Nobody can say if it worked",
     "Without a baseline, an AI project cannot prove its value or justify the next budget.",
     "We agree the metric, the baseline and the acceptance test before the build, and every release is measured against them."),
]

stall = "".join(
    f'<div><h3>{t}</h3><p class="mute">{p}</p><p class="fix">{f}</p></div>' for t, p, f in STALL)

OUTS = [
    ("96.9%", "Retrieval hit rate at k=4", "Medical AI RAG System, 32 labelled questions"),
    ("97.95%", "Validation accuracy on kidney CT", "VGG16 classifier, 4 classes, about 12,400 scans"),
    ("14%", "Fewer 30-day readmissions supported", "SPC monitoring across 80,000 patients"),
    ("38%", "Higher in silico hit enrichment", "Generative molecular design, 30% lower screening cost"),
    ("4.2%", "Unsupported claims reaching output", "TrialSentinel, down from 12.4% without verification"),
    ("8", "Novel molecular targets identified", "GNN multi-omics atlas, 70% ex vivo concordance"),
]
outs = "".join(
    f'<div><b>{n}</b><span class="what">{w}</span><span class="src">{s}</span></div>' for n, w, s in OUTS)

home = f"""
<section class="band">
  <div class="wrap hero">
    <div>
      <h1>Kayode Yakub Saheed</h1>
      <p class="role">Machine Learning Engineer &middot; AI Engineer &middot; Research Scientist</p>
      <p class="lead">I build machine learning and generative AI systems that hold up in production. Over six years in data science, ML engineering, agentic AI and healthcare AI, I have taken models from raw data to monitored cloud services: the pipelines, the training, the evaluations, the guardrails and the deployment.</p>
      <p class="lead">I work in Python, PyTorch, TensorFlow and MLflow on AWS and GCP, with Docker, Kubernetes and CI/CD. As a published AI and cybersecurity researcher, I make sure what I ship is measured, secure and auditable, not only impressive in a demo.</p>
      <div class="btns">
        <a class="btn solid" href="work.html">See my work</a>
        <a class="btn" href="mailto:{EMAIL}">Email me</a>
        <a class="btn" href="{GH}">GitHub</a>
      </div>
      <div class="stats">
        <div><b>12+</b><span>AI and ML systems in production</span></div>
        <div><b>18+</b><span>Enterprise clients</span></div>
        <div><b>6 yrs</b><span>Data science, ML and AI engineering</span></div>
        <div><b>Top 2%</b><span>Cited researcher, Stanford / Elsevier</span></div>
      </div>
    </div>
    <div class="visual" aria-label="Kayode Yakub Saheed and how he takes a model to production">
      <div class="who">
        <div class="photo"><span>KYS</span><img src="assets/img/headshot.jpg" alt="Portrait of Kayode Yakub Saheed"></div>
        <div><b>Open to US roles</b><span>ML Engineer, AI Engineer, Applied Scientist. Remote, hybrid or on-site.</span></div>
      </div>
      <p class="pipehead">From data to production, the path every system I build follows</p>
      <ol class="pipe">{pipe}</ol>
    </div>
  </div>
</section>

<section class="band alt" style="padding-block:28px">
  <div class="wrap strip">
    <span class="lbl">Member of</span>
    <span class="chip">NVIDIA Developer Program</span>
    <span class="chip">GitHub Developer Program</span>
    <span class="chip">AMD Developer Program</span>
  </div>
</section>

@@DOMAINS@@

<section class="band">
  <div class="wrap">
    <div class="sec-head">
      <h2>Credentials</h2>
      <p class="lead">Certifications across AI architecture, cloud machine learning and AI product management.</p>
    </div>
    {creds_block()}
  </div>
</section>

<section class="band alt">
  <div class="wrap">
    <div class="sec-head">
      <h2>Where AI projects stall, and how I get them moving</h2>
      <p class="lead">Most AI pilots never reach production. The reasons are rarely the model. They are the four gaps below, and closing them is most of my job.</p>
    </div>
    <div class="stall">{stall}</div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="sec-head">
      <h2>How I work</h2>
      <p class="lead">A forward deployed way of working: embedded with your team, in your stack, measured against a number we agree on first.</p>
    </div>
    {how_block()}
  </div>
</section>

<section class="band deep">
  <div class="wrap">
    <div class="sec-head">
      <h2>Documented outcomes, measured across the portfolio</h2>
      <p class="lead mute">Each number comes from a held-out test, a labelled evaluation set or a production cohort, and is documented in the linked project.</p>
    </div>
    <div class="outs">{outs}</div>
  </div>
</section>

@@FEATURED@@

<section class="band">
  <div class="wrap">
    <div class="sec-head">
      <h2>Engagement models</h2>
      <p class="lead">I am looking for a US-based ML or AI engineering role, and I am also open to focused contract work for startups and enterprise teams.</p>
    </div>
    {models_block()}
  </div>
</section>
{contact("Hiring for ML or AI engineering?", "I am open to Machine Learning Engineer, AI Engineer and Applied Scientist roles in the United States. Send me the problem your team is working on, and I will reply with how I would approach it.")}
"""
HOME_ARGS = ("index.html", "Kayode Yakub Saheed | ML and AI Engineer",
     "Kayode Yakub Saheed, Machine Learning and AI Engineer with six years of experience in data science, MLOps, generative and agentic AI, healthcare AI and research.",
     )

# ---------------------------------------------------------------- ABOUT

INCL = [
    "A success metric, baseline and acceptance test agreed before any code",
    "An evaluation suite versioned with the code and run in CI on every change",
    "Security, privacy and compliance by design: HIPAA, GDPR and SOC 2-aligned controls",
    "Weekly demos on your real data, not slides",
    "Monitoring for drift, quality, latency and cost from day one",
    "Infrastructure as code and CI/CD, so every environment is reproducible",
    "Human-in-the-loop approval wherever the system can spend money or contact customers",
    "Runbooks, model cards and handover sessions, so your team owns it",
    "One accountable engineer from discovery to go-live",
    "Clear written trade-offs, including when generative AI is the wrong tool",
]
incl = "".join(f"<li>{i}</li>" for i in INCL)

ROLES = [
    ("chart", "Data Scientist", [
        "Frame business questions as measurable metrics, with baselines and success criteria agreed with stakeholders",
        "Design and analyse A/B tests and quasi-experiments; apply causal inference and uplift modelling to decisions",
        "Build predictive, risk and forecasting models (XGBoost, LightGBM, time series, survival analysis)",
        "Engineer features at scale with SQL, Python and Spark, and validate data quality before modelling",
        "Explain models with SHAP and audit them for fairness and bias, especially in clinical and financial settings",
        "Turn findings into dashboards and decision memos for executives in Power BI and Tableau",
        "Use LLMs to speed up analysis and labelling, with human review of every output that matters",
    ]),
    ("cog", "Machine Learning Engineer / MLOps", [
        "Own the path from notebook to production: reproducible, config-driven training and inference pipelines",
        "Track experiments and promote models through a registry with MLflow, with lineage for every artifact",
        "Build CI/CD and continuous training with GitHub Actions or Jenkins, with tests and evaluation gates",
        "Containerise and serve models with Docker, Kubernetes and FastAPI for real-time and batch workloads",
        "Monitor data drift, model quality, latency and cost with Prometheus, Grafana and alerting",
        "Optimise inference: quantisation, batching, GPU utilisation and right-sized cloud infrastructure",
        "Secure the supply chain: image scanning, secret management, least-privilege IAM, infrastructure as code",
    ]),
    ("agent", "AI Engineer (Generative and Agentic AI)", [
        "Design and ship LLM applications and multi-agent systems with LangGraph, Pydantic AI and MCP tools",
        "Build production RAG: hybrid search, reranking, query rewriting, corrective and self-reflective retrieval",
        "Create evaluation harnesses: golden datasets, LLM-as-judge calibrated against humans, regression gates",
        "Implement guardrails: prompt-injection defence, PII redaction, policy checks and human approvals",
        "Run LLMOps: tracing and observability with Langfuse or Logfire, prompt and model versioning",
        "Control cost and latency with model routing, caching and token budgets, tracked per request",
        "Govern AI systems against NIST AI RMF, HIPAA and GDPR, with audit trails for every agent action",
        "Fine-tune open-weight models with LoRA and QLoRA when prompting and retrieval are not enough",
    ]),
    ("flask", "Research Scientist", [
        "Set research agendas in trustworthy, explainable and secure AI, and turn them into funded, publishable work",
        "Develop new methods in adversarial robustness, federated learning, graph neural networks and XAI",
        "Run rigorous experiments: pre-registered tests, ablations, confidence intervals and inter-annotator agreement",
        "Build benchmarks and datasets for intrusion detection, healthcare and cyber-physical systems",
        "Publish in high-impact journals and conferences, and review for leading venues",
        "Translate research into prototypes product teams can adopt, and partner with clinicians and engineers",
        "Mentor students and junior engineers, and communicate results to technical and non-technical audiences",
    ]),
]
roles = "".join(
    f'<div class="card"><h3>{ICON[i]}{t}</h3><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>'
    for i, t, items in ROLES)

REC = [
    ("Top 2% cited researcher", "Stanford University / Elsevier ranking, 2024, 2025 and 2026", True),
    ("NVIDIA Developer Program", "Member", False),
    ("Google Developer Group", "Member", False),
    ("GitHub Developer Program", "Member", False),
]
rec = "".join(
    f'<div class="card{" star" if s else ""}"><b>{t}</b><span class="mute">{d}</span></div>' for t, d, s in REC)

about = f"""
<section class="band phero">
  <div class="wrap">
    <div class="crumb"><a href="index.html">Home</a> / About</div>
    <h1>From demo to production, forward deployed.</h1>
    <div class="grid g2" style="margin-top:28px;align-items:start">
      <div>
        <p class="lead">Most AI pilots never reach production. Not because the model is weak, but because nobody measured the right thing, nobody designed for the security review, and nobody planned who would run it after launch.</p>
        <p class="lead">I close that gap. For six years I have worked across data science, machine learning engineering and generative AI, shipping 12+ systems into production for 18+ enterprise clients in healthcare, finance, legal, retail and SaaS.</p>
      </div>
      <div>
        <p>What makes my work different is the combination of a research scientist's rigour and an engineer's ownership. I hold a B.S., M.S. and Ph.D. in Computer Science, and my research in AI and cybersecurity is among the top 2% most cited worldwide in the Stanford University / Elsevier ranking. That background shows up in practice: held-out tests before claims, threat models before deployment, and evaluation numbers that survive scrutiny.</p>
        <p>I also know when generative AI is the wrong tool. Sometimes a gradient-boosted model, a rules engine or a better data pipeline is cheaper, faster and more reliable, and I will say so.</p>
      </div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="sec-head">
      <h2>What every engagement includes</h2>
      <p class="lead">Whether I join as an employee or a contractor, these are the standards I bring to every system.</p>
    </div>
    <ul class="incl">{incl}</ul>
  </div>
</section>

<section class="band alt" id="roles">
  <div class="wrap">
    <div class="sec-head">
      <h2>Roles and responsibilities</h2>
      <p class="lead">What I do as a Data Scientist, Machine Learning Engineer, AI Engineer and Research Scientist, and what a team can expect from me in each role.</p>
    </div>
    <div class="grid g2 roles">{roles}</div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="sec-head"><h2>Recognition</h2></div>
    <div class="rec">{rec}</div>
  </div>
</section>

<section class="band alt">
  <div class="wrap">
    <div class="sec-head"><h2>Credentials</h2></div>
    {creds_block()}
  </div>
</section>
"""
page("about.html", "About | Kayode Yakub Saheed",
     "About Kayode Yakub Saheed: ML and AI engineer and top 2% cited researcher who takes AI from demo to production.",
     about)

# ---------------------------------------------------------------- SERVICES

SOLVED = [
    ("Generative AI and LLM products",
     "LLM products on Claude, GPT, Gemini, Llama and open-weight models, grounded in your data, with evaluations on every release and cost tracked per request."),
    ("RAG and knowledge systems",
     "Hybrid search, reranking, HyDE, corrective and self-reflective RAG, Text2SQL and page-level citations, with refusal when the evidence is missing."),
    ("Multi-agent systems",
     "Agent teams on LangGraph, Pydantic AI and CrewAI with typed tools, MCP integrations, step and cost limits, and human approval for actions that carry risk."),
    ("Cloud AI, MLOps and LLMOps",
     "Deployment on AWS, GCP and Azure with Docker, Kubernetes, Terraform and CI/CD, MLflow registries, evaluation gates, tracing, drift and FinOps monitoring."),
    ("Classical ML and forecasting",
     "Gradient-boosted models, time-series forecasting, risk scoring and statistical process control, for problems where an LLM would be slower, costlier or less reliable."),
    ("n8n and intelligent automation",
     "Workflow automation with AI decision steps, connected to email, calendars, CRMs, Notion and Telegram, with clear hand-offs to people."),
    ("Computer vision",
     "Image classification and detection with transfer learning (VGG16, ResNet, YOLO), from medical CT scans to visual inspection, served behind an API."),
    ("Recommendation systems",
     "Product and content recommendations, conversational shopping assistants and ranking models, measured by conversion and served at low latency."),
]
solved = "".join(f'<div class="card"><h3>{t}</h3><p class="mute">{d}</p></div>' for t, d in SOLVED)

SECT = [
    ("Healthcare and MedTech", "Grounded clinical RAG, CT imaging, clinical-trial auditing, readmission monitoring and multi-omics research, built with HIPAA and GDPR controls."),
    ("Banking, FinTech and Insurance", "Governed accounts-payable agents with fraud and risk scoring, claims support copilots, revenue operations and fraud analytics."),
    ("LegalTech", "Contract analysis and regulatory question answering with clause-level citations and compliance checks."),
    ("Retail and E-commerce", "Conversational shopping assistants, recommendations and demand forecasting integrated into existing platforms."),
    ("Manufacturing", "Anomaly and intrusion detection for industrial control systems, SCADA and IIoT telemetry, plus predictive maintenance and visual inspection."),
    ("Enterprise SaaS", "Knowledge navigators, support copilots, and LLMOps and FinOps control planes for teams running many models."),
]
sect = "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in SECT)

TECH = [
    ("Generative and agentic AI", [
        ("LLMs", "Claude, GPT, Gemini, Llama, Qwen, Groq-hosted models"),
        ("Frameworks", "LangGraph, LangChain, Pydantic AI, CrewAI, MCP, LiteLLM"),
        ("Retrieval", "Pinecone, Qdrant, FAISS, Weaviate, OpenSearch, hybrid search, reranking"),
        ("Evals and safety", "Golden sets, LLM-as-judge, RAGAS, Presidio PII redaction, guardrails"),
        ("Voice", "Pipecat, LiveKit, Deepgram, real-time speech pipelines"),
    ]),
    ("Machine learning and data science", [
        ("Deep learning", "PyTorch, TensorFlow, Keras, CNNs, graph neural networks, diffusion models"),
        ("Classical ML", "scikit-learn, XGBoost, LightGBM, time series, SPC"),
        ("Explainability", "SHAP, fairness and bias audits"),
        ("Data", "Python, SQL, pandas, Spark, R / Bioconductor, PostgreSQL"),
        ("Analytics", "Power BI, Tableau, Streamlit, Gradio"),
    ]),
    ("MLOps, LLMOps and cloud", [
        ("AWS", "Bedrock, SageMaker, ECS / Fargate, EC2, ECR, S3, RDS, EventBridge, Cost Explorer"),
        ("GCP and Azure", "Vertex AI, Cloud Run, BigQuery, Azure OpenAI"),
        ("Delivery", "Docker, Kubernetes, Terraform, GitHub Actions, Jenkins"),
        ("Tracking", "MLflow, DagsHub, Langfuse, Logfire, LangSmith"),
        ("Monitoring", "Prometheus, Grafana, drift and cost dashboards"),
    ]),
    ("Security and governance", [
        ("Identity", "Keycloak, SPIRE workload identity, Infisical secrets"),
        ("Data governance", "OpenMetadata, de-identification, lineage"),
        ("Supply chain", "Trivy image scanning, gitleaks, non-root containers"),
        ("Frameworks", "NIST AI RMF, HIPAA, GDPR, SOC 2 controls"),
        ("Research", "Adversarial ML, federated learning, intrusion detection"),
    ]),
]
tech = "".join(
    f'<div class="card"><h3>{g}</h3>' + "".join(f'<div class="row"><b>{a}</b><span>{b}</span></div>' for a, b in rows) + "</div>"
    for g, rows in TECH)

services = f"""
<section class="band phero">
  <div class="wrap">
    <div class="crumb"><a href="index.html">Home</a> / Services</div>
    <h1>Production AI, built inside your team.</h1>
    <p class="lead">I design and ship production AI for enterprises across the USA, UK and Canada, working forward deployed in your cloud and your tools. Every engagement is measured against a baseline agreed before the build.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="sec-head">
      <h2>Problems I've solved, end to end</h2>
      <p class="lead">From the first data audit to a monitored system in production.</p>
    </div>
    <div class="grid g4">{solved}</div>
  </div>
</section>

<section class="band alt">
  <div class="wrap">
    <div class="sec-head">
      <h2>Sectors I have shipped in</h2>
    </div>
    <div class="grid g3 sectors">{sect}</div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="sec-head">
      <h2>How I work</h2>
      <p class="lead">Forward deployed, sprint by sprint, with evaluation and governance built in rather than bolted on.</p>
    </div>
    {how_block()}
  </div>
</section>

<section class="band alt">
  <div class="wrap">
    <div class="sec-head">
      <h2>Technical depth</h2>
      <p class="lead">The stack I use in production, drawn from the systems on my <a href="work.html">work page</a>.</p>
    </div>
    <div class="techs">{tech}</div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="sec-head">
      <h2>Engagement models</h2>
    </div>
    {models_block()}
  </div>
</section>
{contact("Have a workflow worth fixing?", "Tell me what you want to move: hours saved, errors avoided, revenue gained or risk reduced. I will reply with a short written plan of how I would measure it and build it.")}
"""
page("services.html", "Services | Kayode Yakub Saheed",
     "Production AI services: generative AI, RAG, multi-agent systems, MLOps and LLMOps, classical ML, automation, computer vision and recommendation systems.",
     services)

# ---------------------------------------------------------------- WORK

# (cat, title, label, text, metrics, stack, links, also_in)
P = []
def add(cat, title, label, text, stack, metrics=(), links=(), also=()):
    P.append(dict(cat=cat, title=title, label=label, text=text, stack=stack, metrics=metrics, links=links, also=also))

# Agentic RAG
add("rag", "Enterprise Knowledge Navigator", "Agentic RAG",
    "A multi-agent retrieval pipeline that lets employees ask questions across policies, wikis and reports in plain language, using metadata tagging and vector-enhanced retrieval to return cited answers.",
    ["LangGraph", "OpenAI GPT", "Pinecone", "AWS S3"])
add("rag", "AI Compliance Copilot", "Regulatory QA",
    "Parses regulatory reports and checks them against GDPR, HIPAA and SOC 2 requirements, flagging risks, redacting PII and drafting gap summaries for compliance reviewers.",
    ["LangChain", "OpenSearch", "AWS Bedrock"])
add("rag", "Enterprise RAG on AWS", "Production RAG with human approvals",
    "Built and deployed a production-oriented enterprise RAG system with document ingestion, intelligent retrieval, persistent conversation memory, AI guardrails, human-in-the-loop approvals and observability. Deployed end to end with Docker, GitHub Actions CI/CD, Amazon ECR and AWS EC2.",
    ["FastAPI", "LangGraph", "AWS Bedrock", "Pinecone", "PostgreSQL", "GlassFlow", "Amazon S3", "Docker", "GitHub Actions"])
add("rag", "LLM Agents for E-Commerce", "Forward deployed engineering",
    "Modernised an existing e-commerce monolith with an AI conversational shopping assistant. Took the enterprise codebase through discovery, a standalone proof of concept with safety guardrails, and full production integration, then deployed the unified FastAPI app on Google Cloud Run with evaluations, Logfire observability and automated CI/CD.",
    ["Pydantic AI", "Groq", "FastAPI", "Google Cloud Run", "Logfire", "CI/CD"], also=("recsys",))
add("rag", "Enterprise Advanced RAG with Hybrid Search", "Kubernetes IT operations",
    "A production-grade RAG system for Kubernetes IT operations. Started from a baseline RAG, then added hybrid search, reranking, HyDE, corrective RAG, Self-RAG and Text2SQL with human approval, all measured by an evaluation harness and protected by a 9-layer guardrails pipeline.",
    ["LangGraph", "FastAPI", "Qdrant", "PostgreSQL", "Redis", "Text2SQL"])
add("rag", "AI Governance Platform", "Multi-agent governance",
    "A complete, end-to-end AI governance system built on open-source tools around a multi-agent chatbot. It enforces seven governance layers: identity for humans and AI agents, data, model, policy, agent runtime, operations, and compliance.",
    ["Open-source stack", "Multi-agent chatbot", "7 governance layers"])

# FinTech
add("fintech", "Revenue Operations Platform", "Pipeline automation",
    "A multi-agent pipeline that scores, enriches and routes inbound leads, then triggers follow-ups against live CRM data.",
    ["CrewAI", "n8n", "Azure OpenAI"])
add("fintech", "Custodian: Accounts Payable AI Agents", "Banking, with advanced governance",
    "A governed multi-agent finance-ops platform: agents read invoices, score them for fraud and risk, route approvals and auto-pay the safe ones. Six governance layers wrap the agent runtime (identity, data, model, policy, agent runtime and operations), so every agent action is auditable after the fact. A full Docker stack calling real LLMs, not a mocked demo.",
    ["Keycloak", "SPIRE", "Infisical", "OpenMetadata", "Presidio", "LiteLLM", "MLflow", "Langfuse", "Prometheus", "Grafana", "OpenAI", "Groq"])
add("fintech", "Insurance Claims Support Agent", "Copilot with memory and tools",
    "An intelligent copilot for insurance claims support that remembers past interactions, retrieves relevant policy and claim information, and calls external tools before recommending a next step, so agents give faster, personalised answers.",
    ["LLM agents", "Long-term memory", "Tool calling", "Retrieval"])

# Healthcare
add("health", "MedIQ Insights", "Clinical decision support",
    "A HIPAA-compliant generative AI platform for hospitals that analyses patient history, lab reports and symptoms through hybrid agentic RAG to support clinical decisions.",
    ["Claude", "Vertex AI", "Weaviate"])
add("health", "Medical AI RAG System", "Grounded answers with page-level citations",
    "A RAG service that answers medical questions only from an indexed reference corpus, returns page-level citations with every answer, and refuses when the corpus has no answer. Built end to end: ingestion, FAISS retrieval, grounded generation, a hardened container, security scanning, CI on GitHub Actions, CD on Jenkins to a private AWS ECR, and a live demo.",
    ["LangChain", "FAISS", "Llama 3.1 8B", "FastAPI", "Gradio", "Docker", "Jenkins", "Trivy", "AWS ECR / S3"],
    metrics=[("96.9%", "Hit rate at k=4"), ("0.807", "MRR at k=4"), ("90%", "Out-of-corpus questions refused"), ("0", "High or critical CVEs")],
    links=[("Code", GH + "/medical-ai-rag-system"), ("Live demo", "https://huggingface.co/spaces/Kayodenet/medical-ai-rag-system")])
add("health", "TrialSentinel", "Multi-agent auditing of clinical-trial transparency",
    "Triangulates ClinicalTrials.gov, PubMed and openFDA adverse-event data to surface unreported trial results and post-market safety signals. Deterministic rules decide what can be verified, LLM agents reason only where rules cannot, and every claim must cite its evidence. A layered verifier was evaluated on a pre-registered held-out test of 242 labelled claims.",
    ["Python", "Async API clients", "LangGraph", "LLM judge", "Pharmacovigilance statistics", "gitleaks"],
    metrics=[("4.2%", "Unsupported claims reaching output, from 12.4%"), ("3.6x", "Trial-to-paper link recall vs registry only"), ("0.98", "Inter-annotator agreement (kappa)")],
    links=[("Code", GH + "/trialsentinel")])
add("health", "Privacy-Preserving Generative AI for Biomimetic Active Design", "Generative molecular design",
    "Architected a graph-based generative AI and diffusion pipeline in PyTorch, trained on 250K curated molecular structures, to design new biomimetic actives optimised at once for target affinity, low cytotoxicity and biodegradability. Trained multi-task structure-activity models with SHAP explainability and safety guardrails.",
    ["PyTorch", "Graph generative models", "Diffusion", "SHAP"],
    metrics=[("38%", "Higher in silico hit enrichment"), ("30%", "Lower in vitro screening cost")])
add("health", "HIPAA / GDPR-Compliant Multi-Omics Atlas", "Cutaneous barrier and inflammation pathways",
    "Built a secure, cloud-native multi-omics pipeline harmonising 180K bulk and single-cell RNA-seq, spatial transcriptomics and proteomics profiles under strict HIPAA and GDPR access controls and de-identification. Developed graph neural network models of skin barrier integrity and oxidative stress resilience.",
    ["GCP", "Python", "R / Bioconductor", "Graph neural networks"],
    metrics=[("8", "Novel molecular targets identified"), ("70%", "Concordance in ex vivo assays")])
add("health", "Healthcare Assistant with Appointment Booking", "Generative AI for patients and doctors",
    "A health assistant on Gemini 1.5 Pro, RAG and LangChain that gives doctors and patients medical information, symptom guidance, treatment options and preventive advice. It guides a patient from greeting to specialty choice, specialist match, date and time, review and confirmation, handles free-form language, redirects off-topic messages, never double-books a doctor, and saves every booking with a unique ID.",
    ["Gemini 1.5 Pro", "RAG", "LangChain"])
add("health", "Clinical Outcomes and Quality Monitoring with SPC", "Statistical process control analytics",
    "Designed and deployed an automated statistical process control workflow in Python and SQL across 80,000 patients, structured to Epic EHR and Epic Cosmos schemas, to monitor hospital-acquired complications, 30-day readmissions and length of stay. Partnered with physicians and quality officers on risk-adjusted metrics and Power BI dashboards that catch process drift early, with full HIPAA-compliant documentation and validation logs.",
    ["Python", "SQL", "Power BI", "Epic EHR schemas", "SPC"],
    metrics=[("14%", "Fewer readmissions supported"), ("80,000", "Patients monitored")])
add("health", "Kidney Tumor Detection System", "Computer vision with MLOps",
    "Classifies kidney CT scans as cyst, normal, stone or tumour using VGG16 transfer learning, inside a production MLOps pipeline: config-driven training, MLflow experiment tracking on DagsHub, a FastAPI and Gradio service, Docker, and automated CI/CD to AWS ECR and EC2.",
    ["TensorFlow", "VGG16", "MLflow", "DagsHub", "FastAPI", "Docker", "GitHub Actions", "AWS ECR / EC2"],
    metrics=[("97.95%", "Validation accuracy"), ("97.18%", "Macro F1"), ("12.4K", "CT images, 4 classes")],
    links=[("Code", GH + "/VGG16-Based-Kidney-Tumor-Detection-System")])

# Voice AI
add("voice", "Voice AI Agent", "Autonomous tier-1 support",
    "A real-time voice agent that handles tier-1 support calls end to end and hands off to a person when the caller's intent is out of scope.",
    ["LiveKit", "Deepgram", "LangGraph"])
add("voice", "Pipecat AI Interview Coach", "Real-time voice practice",
    "A full-stack, real-time interview practice coach. Users talk to an AI interviewer, receive structured feedback on their answers, and interact with an animated avatar.",
    ["Pipecat", "Real-time voice", "Full-stack web"])
add("voice", "Real-Time Voice AI Agent with RAG", "Low-latency spoken retrieval",
    "A production-ready voice agent that combines retrieval-augmented generation with low-latency speech processing, so people can hold natural conversations with an assistant that looks up answers in a custom vector knowledge base.",
    ["RAG", "Vector database", "Speech-to-text", "Text-to-speech"])
add("voice", "Multi-Agent Personal Assistant", "Email, calendar, research and travel",
    "A multi-agent personal assistant where specialised agents collaborate on email, calendar scheduling, research and travel planning. Integrated with real-world APIs and available through web, Telegram and voice, built on n8n.",
    ["n8n", "Multi-agent", "Telegram", "Voice"])

# LegalTech
add("legal", "LegalDoc AI", "Intelligent contract analysis",
    "Agentic RAG for contract review that extracts and analyses clauses and cites the source text behind every finding, so reviewers can verify rather than trust.",
    ["LangChain", "FAISS", "Gemma 3 27B"])

# Automation
add("auto", "RetailGPT Copilot", "Recommendations and forecasting",
    "An enterprise copilot that analyses real-time shopper behaviour to drive product recommendations and inventory forecasting, using RLHF-tuned models.",
    ["AWS Bedrock", "RLHF", "LangChain"], also=("recsys",))
add("auto", "Autonomous Support Desk", "Multi-channel AI",
    "Resolves support requests autonomously across seven channels and escalates to a person when confidence falls below an agreed threshold.",
    ["LangGraph", "Pinecone", "FastAPI"])
add("auto", "Notion ReAct Planner Agent", "Reasoning-driven daily planning",
    "A daily planning system powered by a ReAct (reason and act) agent integrated with Notion. Instead of fixed rules, the agent alternates between reasoning about what to do next and calling tools such as the Notion API, breaking instructions like planning a day, adding notes or managing schedules into reliable steps.",
    ["ReAct agent", "Notion API", "Tool calling"])
add("auto", "ARIES: Automated Candidate Interview and Evaluation", "Agentic recruitment",
    "An autonomous recruitment agent for the top of the hiring funnel. Rather than static keyword matching, it picks up on candidate nuance, makes real-time decisions during the interview, and synthesises everything into a final recommendation for the hiring team.",
    ["Agentic AI", "LLM evaluation", "Structured scoring"])

# MLOps
add("mlops", "LLMOps Control Plane", "Model governance",
    "Brings several production models under one control plane with drift detection, evaluation gates and audit-ready lineage for SOC 2 review.",
    ["MLflow", "LangSmith", "ZenML"])
add("mlops", "AI FinOps Control Plane", "Cloud and model unit economics on AWS",
    "Built and deployed an enterprise AI FinOps control plane: automated cloud-cost ingestion, model-level unit economics, showback and chargeback, GPU economics and forecast-aware budget governance. Implemented cost-aware model routing on latency, quality, cost and telemetry constraints, with persistent decision auditing and modelled cost-avoidance analysis.",
    ["AWS ECS / Fargate", "RDS PostgreSQL", "Cost Explorer", "EventBridge", "Terraform", "FastAPI", "Streamlit"])

CATS = [("rag", "Agentic RAG"), ("fintech", "FinTech"), ("health", "Healthcare"), ("voice", "Voice AI"),
        ("legal", "LegalTech"), ("auto", "Automation"), ("mlops", "MLOps"), ("recsys", "Recommendation Systems")]


def card(p):
    mets = ""
    if p["metrics"]:
        mets = '<div class="metrics">' + "".join(f"<div><b>{n}</b><span>{l}</span></div>" for n, l in p["metrics"]) + "</div>"
    stack = '<ul class="stack">' + "".join(f"<li>{esc(s)}</li>" for s in p["stack"]) + "</ul>"
    links = ""
    if p["links"]:
        links = '<div class="plinks">' + "".join(f'<a href="{u}">{t}</a>' for t, u in p["links"]) + "</div>"
    return (f'<article class="card proj"><h3>{esc(p["title"])}</h3><div class="label">{esc(p["label"])}</div>'
            f'<p>{esc(p["text"])}</p>{mets}{stack}{links}</article>')


groups = []
for key, name in CATS:
    items = [p for p in P if p["cat"] == key or key in p["also"]]
    dup = "true" if key == "recsys" else "false"
    n = len(items)
    groups.append(
        f'<section class="group" data-cat="{key}" data-dup="{dup}" aria-labelledby="g-{key}">'
        f'<div class="group-head"><h2 id="g-{key}">{name}</h2><span>{n} project{"s" if n != 1 else ""}</span></div>'
        f'<div class="grid g3">{"".join(card(p) for p in items)}</div>'
        f'<a class="ghline" href="{GH}">{GH_ICON}More {name} code on GitHub: github.com/Saheed7</a></section>')

filters = '<button type="button" data-cat="all" aria-pressed="true">All projects</button>' + "".join(
    f'<button type="button" data-cat="{k}" aria-pressed="false">{n}</button>' for k, n in CATS)

work = f"""
<section class="band phero">
  <div class="wrap">
    <div class="crumb"><a href="index.html">Home</a> / Work</div>
    <h1>Enterprise AI in production</h1>
    <p class="lead">Case studies across agentic RAG, FinTech, healthcare, voice AI, LegalTech, automation, MLOps and recommendation systems. Where a project has a public repository or demo, it is linked on the card.</p>
  </div>
</section>
<section class="band" id="projects">
  <div class="wrap">
    <div class="filters" role="toolbar" aria-label="Filter projects by category">{filters}</div>
    {"".join(groups)}
  </div>
</section>
"""
page("work.html", "Work | Kayode Yakub Saheed",
     "Case studies in agentic RAG, FinTech, healthcare AI, voice AI, LegalTech, automation, MLOps and recommendation systems.",
     work)

# ---------------------------------------------------------------- WRITING

ARTS = [
    ("Your Fraud Model Has a New Adversary: AI Agents That Learn Its Blind Spots",
     "How adaptive AI agents probe fraud models for weaknesses, and what defenders should change.",
     MEDIUM + "/your-fraud-model-has-a-new-adversary-ai-agents-that-learn-its-blind-spots-7f7af191f0c3"),
    ("My CI Pipeline Was Green and Production Was Broken",
     "Lessons on the gap between passing tests and a working ML service in production.",
     MEDIUM + "/my-ci-pipeline-was-green-and-production-was-broken-23feb675caf2"),
    ("My Model Reported 97% Accuracy on Data It Had Already Seen",
     "Finding and fixing data leakage before it turns into a misleading result.",
     MEDIUM + "/my-model-reported-97-accuracy-on-data-it-had-already-seen-f0edd40a4897"),
]
arts = "".join(
    f'<a class="art" href="{u}"><div><h3>{esc(t)}</h3><p>{esc(d)}</p></div><span class="go">Read on Medium</span></a>'
    for t, d, u in ARTS)

writing = f"""
<section class="band phero">
  <div class="wrap">
    <div class="crumb"><a href="index.html">Home</a> / Writing</div>
    <h1>Articles on building with LLMs</h1>
    <p class="lead">Technical articles on RAG, agents, LLM architecture, and framework choices, published on Medium.</p>
  </div>
</section>
<section class="band">
  <div class="wrap">
    <div>{arts}</div>
    <div class="btns"><a class="btn solid" href="{MEDIUM}">Read all articles on Medium</a></div>
  </div>
</section>
"""
page("writing.html", "Writing | Kayode Yakub Saheed",
     "Technical articles on RAG, agents, LLM architecture and framework choices by Kayode Yakub Saheed.",
     writing)

# ---------------------------------------------------------------- RESEARCH

THRUST = [
    ("Explainable and Equitable AI for Healthcare",
     "I apply trustworthy AI principles to biomedical and healthcare problems, with emphasis on explainability, fairness, robustness, and health-equity-aware machine learning.",
     ["Clinical Trial Investigation", "Medical imaging AI and model explainability",
      "Fairness and bias mitigation in clinical AI", "Responsible deployment of healthcare AI/ML"]),
    ("Secure and Resilient Autonomous Systems",
     "I study how attacks against perception, communication, and control layers can compromise autonomous and connected vehicles, and I develop defenses that preserve safety and operational integrity under adversarial conditions.",
     ["Connected and autonomous vehicle security", "Sensor and perception attacks",
      "In-vehicle network defense", "Runtime resilience and adversarial autonomy"]),
    ("Trustworthy AI for Safety-Critical CPS",
     "I develop methods for making AI-enabled cyber-physical systems more robust, explainable, and auditable when deployed in environments where failures can affect safety, security, or public trust.",
     ["Adversarially robust AI/ML", "Runtime monitoring and AI assurance",
      "Explainable AI for safety-critical decisions", "Security-aware learning systems"]),
    ("Secure Edge Intelligence and Distributed CPS",
     "I investigate secure and efficient intelligence at the edge, including resource-constrained AI, federated learning, IoT/IIoT security, and distributed cyber-physical infrastructures.",
     ["Edge AI and resource-constrained reasoning", "IoT and industrial IoT security",
      "Federated and privacy-preserving learning", "Distributed intelligent infrastructure"]),
]
thrust = "".join(
    f'<div class="card"><h3>{t}</h3><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>'
    for t, d, items in THRUST)

AREAS = ["Multimodal AI", "Explainable AI (XAI)", "Human–AI collaboration", "Responsible and equitable AI",
         "Randomized evaluations of AI-assisted decisions", "Adversarially robust ML",
         "Autonomous and connected vehicle security", "Cyber-physical and embedded systems security",
         "Privacy-preserving ML", "Secure edge intelligence", "Intelligent threat detection"]
areas = "".join(f'<span class="tag">{a}</span>' for a in AREAS)

research = f"""
<section class="band phero">
  <div class="wrap">
    <div class="crumb"><a href="index.html">Home</a> / Research</div>
    <h1>Research</h1>
    <p class="lead">Trustworthy, explainable, secure and human-centered AI, from healthcare to safety-critical cyber-physical systems.</p>
    <div class="btns">
      <a class="btn solid" href="{SCHOLAR}">Publications on Google Scholar</a>
      <span class="tag hot" style="align-self:center;margin:0">Top 2% cited researcher, Stanford / Elsevier 2024 to 2026</span>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap grid g2" style="align-items:start">
    <div class="prose">
      <p>My research lies at the intersection of Artificial Intelligence (AI), Machine Learning (ML), and Cybersecurity, with an overarching goal of developing intelligent systems that are trustworthy, explainable, secure, resilient, and human-centered. I am particularly interested in the design, development, evaluation, and deployment of AI systems that augment human decision-making, enhance operational efficiency, and address complex real-world challenges.</p>
      <p>My work encompasses multimodal AI, explainable AI (XAI), human–AI collaboration, responsible and equitable AI, and randomized experimental evaluations of AI-assisted decision-making, with particular applications in healthcare and other safety-critical domains.</p>
    </div>
    <div class="prose">
      <p>A complementary direction of my research focuses on advancing the security, resilience, and trustworthiness of intelligent cyber-physical systems (CPS). My research explores adversarially robust machine learning, autonomous and connected vehicle security, cyber-physical and embedded systems security, privacy-preserving machine learning, secure edge intelligence, and intelligent threat detection. I investigate fundamental vulnerabilities and failure modes of AI-enabled systems under adversarial and uncertain conditions, developing resilient system architectures, adaptive learning frameworks, and runtime defense mechanisms that preserve operational integrity across autonomous, distributed, and resource-constrained environments.</p>
      <p>My broader research vision is to bridge the gap between fundamental AI research and practical innovation by translating advances in machine learning, cybersecurity, and intelligent computing into scalable, reliable, and socially responsible solutions that deliver measurable scientific, societal, and industrial impact.</p>
    </div>
  </div>
  <div class="wrap" style="margin-top:24px"><div class="areas">{areas}</div></div>
</section>

<section class="band alt">
  <div class="wrap">
    <div class="sec-head"><h2>Research thrusts</h2></div>
    <div class="thrust">{thrust}</div>
  </div>
</section>

<section class="band deep">
  <div class="wrap cta">
    <div>
      <h2>Publications and citations</h2>
      <p class="lead mute">Please check my research page and publications on Google Scholar for more details.</p>
    </div>
    <ul class="contact">
      <li><a href="{SCHOLAR}">Google Scholar <span>Full publication list</span></a></li>
      <li><a href="{GH}">GitHub <span>github.com/Saheed7</span></a></li>
    </ul>
  </div>
</section>
"""
page("research.html", "Research | Kayode Yakub Saheed",
     "Research in trustworthy, explainable and secure AI for healthcare and cyber-physical systems by Kayode Yakub Saheed.",
     research)


# ---------------------------------------------------------------- DOMAIN PAGES + HOME
BY = {p["title"]: p for p in P}


def cards(titles):
    return '<div class="grid g3">' + "".join(card(BY[t]) for t in titles) + "</div>"


def domain_page(fname, title, desc, crumb, h1, lead, figs, bring, titles, extra, ctah, ctat):
    figs_html = ""
    if figs:
        figs_html = ('<section class="band deep"><div class="wrap"><div class="outs">' + "".join(
            f'<div><b>{n}</b><span class="what">{w}</span><span class="src">{s_}</span></div>' for n, w, s_ in figs)
            + "</div></div></section>")
    body = f"""
<section class="band phero">
  <div class="wrap">
    <div class="crumb"><a href="index.html">Home</a> / {crumb}</div>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    <div class="btns">
      <a class="btn solid" href="mailto:{EMAIL}">Email me</a>
      <a class="btn" href="#projects">See the projects</a>
      <a class="btn" href="{GH}">GitHub</a>
    </div>
  </div>
</section>
{figs_html}
<section class="band">
  <div class="wrap">
    <div class="sec-head"><h2>What I bring to your team</h2></div>
    <ul class="incl">{"".join(f"<li>{b}</li>" for b in bring)}</ul>
  </div>
</section>
<section class="band alt" id="projects">
  <div class="wrap">
    <div class="sec-head"><h2>Relevant projects</h2></div>
    {cards(titles)}
    <a class="ghline" href="{GH}">{GH_ICON}See the code on GitHub: github.com/Saheed7</a>
  </div>
</section>
{extra}
{contact(ctah, ctat)}
"""
    page(fname, title, desc, body)


domain_page(
    "healthcare-ai.html", "Healthcare AI | Kayode Yakub Saheed",
    "Kayode Yakub Saheed builds healthcare AI: grounded clinical RAG, medical imaging, clinical-trial auditing, quality monitoring and multi-omics, with HIPAA and GDPR controls.",
    "Healthcare AI", "Healthcare AI that clinicians can check",
    "I build machine learning and generative AI for clinical, research and hospital operations teams: grounded clinical question answering, medical imaging, clinical-trial auditing, quality monitoring and multi-omics discovery. HIPAA and GDPR controls are designed in from the first sprint, and every result is tested against labelled data before anyone relies on it.",
    [("96.9%", "Retrieval hit rate at k=4", "Medical AI RAG System, with 90% of out-of-corpus questions refused"),
     ("97.95%", "Validation accuracy on kidney CT", "VGG16 classifier across about 12,400 scans"),
     ("14%", "Fewer 30-day readmissions supported", "SPC monitoring across 80,000 patients")],
    ["Clinical RAG that answers only from approved sources, cites the page, and refuses when the evidence is missing",
     "Medical imaging models with transfer learning, experiment tracking and a deployable API",
     "Outcome analytics on EHR-structured data (Epic EHR and Epic Cosmos schemas): readmissions, complications, length of stay",
     "Statistical process control and risk-adjusted metrics built with physicians and quality officers",
     "De-identification, access control, validation logs and HIPAA and GDPR documentation",
     "Clinician-in-the-loop evaluation: labelled sets, inter-annotator agreement, pre-registered held-out tests",
     "Clinical-trial and pharmacovigilance data: ClinicalTrials.gov, PubMed, openFDA FAERS, PRR and ROR signals",
     "Research in explainable, fair and equitable healthcare AI, among the top 2% most cited"],
    ["Medical AI RAG System", "TrialSentinel", "Kidney Tumor Detection System",
     "Clinical Outcomes and Quality Monitoring with SPC", "MedIQ Insights", "Healthcare Assistant with Appointment Booking",
     "Privacy-Preserving Generative AI for Biomimetic Active Design", "HIPAA / GDPR-Compliant Multi-Omics Atlas",
     "AI Compliance Copilot"],
    f"""<section class="band"><div class="wrap cta" style="grid-template-columns:minmax(0,1fr) auto">
  <div><h2>Research behind the work</h2><p class="lead">My research thrust in explainable and equitable AI for healthcare covers clinical-trial investigation, medical imaging explainability, bias mitigation and responsible deployment.</p></div>
  <div class="btns" style="margin:0"><a class="btn solid" href="research.html">Research</a><a class="btn" href="{SCHOLAR}">Google Scholar</a></div>
</div></section>""",
    "Building AI for patients, clinicians or life sciences?",
    "I am open to Machine Learning Engineer, AI Engineer and Applied Scientist roles in healthcare, MedTech and life sciences..")

domain_page(
    "fintech-ai.html", "FinTech and Insurance AI | Kayode Yakub Saheed",
    "Kayode Yakub Saheed builds governed AI agents and machine learning for banking, FinTech and insurance: accounts payable, fraud and risk scoring, claims support and compliance.",
    "FinTech and Insurance AI", "AI for banking, FinTech and insurance, with an audit trail",
    "I build governed AI agents and machine learning for finance operations, claims and risk. My systems read documents, score fraud and risk, route approvals, and pay or escalate, while leaving an audit trail that a compliance or model risk team can follow after the fact.",
    [],
    ["Multi-agent finance operations with human approval, spending limits and safe auto-pay paths",
     "Fraud and risk scoring with gradient-boosted models and anomaly detection, explained with SHAP",
     "Identity for people and for AI agents (Keycloak, SPIRE), secrets management and least-privilege access",
     "Data lineage and PII redaction (OpenMetadata, Presidio) so sensitive data stays where it belongs",
     "Model registry, tracing and monitoring (MLflow, Langfuse, Prometheus, Grafana) for every model and agent",
     "Model documentation, validation evidence and audit logs of the kind model risk management (SR 11-7) reviews expect",
     "Compliance question answering against GDPR and SOC 2 controls",
     "Adversarial ML expertise from a decade of security research: how attackers probe fraud models, and how to defend them"],
    ["Custodian: Accounts Payable AI Agents", "Insurance Claims Support Agent", "Revenue Operations Platform",
     "AI Governance Platform", "AI Compliance Copilot", "AI FinOps Control Plane"],
    f"""<section class="band"><div class="wrap cta" style="grid-template-columns:minmax(0,1fr) auto">
  <div><h2>Writing on fraud and adversarial AI</h2><p class="lead">Your Fraud Model Has a New Adversary: AI Agents That Learn Its Blind Spots.</p></div>
  <div class="btns" style="margin:0"><a class="btn solid" href="{ARTS[0][2]}">Read on Medium</a><a class="btn" href="writing.html">All writing</a></div>
</div></section>""",
    "Building AI for finance or insurance?",
    "I am open to Machine Learning Engineer, AI Engineer and Applied Scientist roles in banking, FinTech and insurance..")

DOMAINS = f"""
<section class="band">
  <div class="wrap">
    <div class="sec-head">
      <h2>Two industries I go deep in</h2>
      <p class="lead">Most of my production work sits in two regulated industries. Each has its own page with the relevant projects.</p>
    </div>
    <div class="grid g2 domains">
      <a class="card dom" href="healthcare-ai.html">
        <h3>Healthcare and MedTech</h3>
        <ul><li>Clinical RAG with page-level citations</li><li>Medical imaging and clinical outcome analytics</li><li>Clinical-trial auditing and multi-omics discovery</li></ul>
        <span class="go">Healthcare AI work</span>
      </a>
      <a class="card dom" href="fintech-ai.html">
        <h3>Banking, FinTech and Insurance</h3>
        <ul><li>Governed accounts-payable and claims agents</li><li>Fraud and risk scoring with explanations</li><li>Audit trails for compliance and model risk teams</li></ul>
        <span class="go">FinTech and Insurance AI work</span>
      </a>
    </div>
  </div>
</section>"""

FEATURED = f"""
<section class="band alt">
  <div class="wrap">
    <div class="sec-head">
      <h2>Featured work</h2>
      <p class="lead">Three systems with public code, measured results and a live deployment path.</p>
    </div>
    {cards(["Medical AI RAG System", "Custodian: Accounts Payable AI Agents", "Kidney Tumor Detection System"])}
    <div class="btns"><a class="btn solid" href="work.html">See all {len(P)} projects</a></div>
  </div>
</section>"""

page(HOME_ARGS[0], HOME_ARGS[1], HOME_ARGS[2], home.replace("@@DOMAINS@@", DOMAINS).replace("@@FEATURED@@", FEATURED))

# ---------------------------------------------------------------- 404
page("404.html", "Page not found | Kayode Yakub Saheed", "Page not found.",
     '<section class="band phero"><div class="wrap"><h1>Page not found</h1><p class="lead">That page does not exist. Try the <a href="index.html">home page</a> or my <a href="work.html">work</a>.</p></div></section>')

print("built", len(P), "projects")
