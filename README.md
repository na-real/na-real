<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img alt="Vandita Mamgain — Full-Stack Systems & AI Engineering" src="./assets/hero-dark.svg" width="100%" />
</picture>

<br />
<br />

<a href="https://github.com/na-real?tab=repositories">
  <img src="https://img.shields.io/badge/Repositories-GitHub-0F172A?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Repositories" />
</a>
<a href="https://github.com/na-real/sentinel-ai">
  <img src="https://img.shields.io/badge/Featured-Sentinel_AI-BE123C?style=for-the-badge&logo=python&logoColor=white" alt="Sentinel AI Security Engine" />
</a>
<a href="https://github.com/na-real/Caliber">
  <img src="https://img.shields.io/badge/Featured-Caliber_3D-1D4ED8?style=for-the-badge&logo=typescript&logoColor=white" alt="Caliber Workbench" />
</a>
<a href="https://nexora-shimmering-voice-4094.fly.dev/">
  <img src="https://img.shields.io/badge/Live_App-NEXORA-4F46E5?style=for-the-badge&logo=openai&logoColor=white" alt="NEXORA Live App" />
</a>
<a href="https://flight-price-tracker-30xk.onrender.com/">
  <img src="https://img.shields.io/badge/Live_App-SkyTracker-0284C7?style=for-the-badge&logo=render&logoColor=white" alt="SkyTracker Live App" />
</a>
<a href="#-github-telemetry">
  <img src="https://img.shields.io/badge/Telemetry-Auto--Synced-059669?style=for-the-badge&logo=githubactions&logoColor=white" alt="Auto-Synced Telemetry" />
</a>

</div>

---

## 👋 About Me

I'm **Vandita Mamgain** (`@na-real`), a BTech Computer Science student focused on building **production-deployed web platforms, human-in-the-loop AI systems, and data-intensive analytics engineering**.

- 🧠 **Engineering Philosophy:** Build systems with a verified source of truth, defense-in-depth security, deterministic fallbacks, and automated CI gates.
- 🚀 **What I Ship:** Full-stack **Python (FastAPI · Flask)** and **TypeScript (React · Three.js)** applications, static-analysis & AppSec engines, PostgreSQL statistical pipelines, and security-hardened CI/CD workflows.
- 🌱 **Currently Exploring:** AppSec Automation, Distributed Systems, PostgreSQL Row-Level Security (RLS), and AI Agent Reliability.

---

## 🚀 Flagship Shipped Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🛡️ Sentinel AI — Static Analysis &amp; Security Review Engine</h3>
      <p>
        <em>Modular AppSec Engine with Fail-Closed API &amp; SARIF 2.1.0 Reporting.</em><br />
        A security-first Python static analysis platform (<code>sec-review</code>) engineered around a <strong>Core Engine + Thin Adapters</strong> architecture (<code>ingest → parse → rules → report</code>).
      </p>
      <ul>
        <li><strong>AST &amp; Secret Analysis:</strong> Parse-once Python AST layer with deterministic sink and secret detectors, safe file discovery, and untrusted-code boundary guards.</li>
        <li><strong>Fail-Closed Thin Adapters:</strong> FastAPI service (<code>X-API-Key</code> fail-closed auth, <code>SEC_REVIEW_ALLOWED_ROOTS</code> traversal/symlink/junction guards, 1 MiB streaming body caps, sliding-window rate limits) + CLI with Text, JSON <code>1.0.0</code>, and <strong>SARIF 2.1.0</strong> outputs.</li>
        <li><strong>Supply-Chain &amp; DevSecOps CI:</strong> Ruff + <code>pytest</code> matrix across Python <code>3.11</code>–<code>3.13</code> (Ubuntu &amp; Windows), plus Gitleaks, Bandit, <code>pip-audit</code>, CycloneDX SBOM, self-SARIF scans, and SHA-pinned GitHub Actions.</li>
      </ul>
      <p>
        <code>Python 3.11+</code> · <code>FastAPI</code> · <code>Pydantic v2</code> · <code>Uvicorn</code> · <code>AST</code> · <code>SARIF 2.1.0</code> · <code>Pytest</code> · <code>DevSecOps CI</code>
      </p>
      <p>
        <a href="https://github.com/na-real/sentinel-ai">📂 <strong>Source Code &amp; Security Docs</strong></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>📊 Caliber — Marketing, Payments &amp; A/B Experimentation Workbench</h3>
      <p>
        <em>Rigorous Experimentation, Payment Intelligence &amp; 3D Visual Analytics.</em><br />
        An end-to-end fintech analytics platform uniting a <strong>SciPy statistical inference engine</strong>, an interactive <strong>3D Three.js</strong> workbench, <strong>20 analytical SQL queries</strong> (SQLite + PostgreSQL DDL), a hardened <strong>Flask REST API</strong>, and automated weekly executive digests.
      </p>
      <ul>
        <li><strong>Statistical &amp; Payment Rigor:</strong> Two-proportion z-tests, Wilson score 95% CIs, Welch's t-tests, Benjamini-Hochberg FDR, Sample Ratio Mismatch (SRM) &amp; Simpson's Paradox audits, plus payment retry &amp; failure recovery analytics.</li>
        <li><strong>Interactive 3D Workbench &amp; BI:</strong> React + TypeScript + Three.js architectural stage (Experiment Towers, 3D Conversion Funnel, Lift Terrain), live SQL Explorer, Power Lab, and Tableau/Power BI star-schema exports.</li>
        <li><strong>API Hardening &amp; Verification:</strong> Minimal health contract, CORS allowlist, security headers &amp; CSP, bounded pagination, read-only SQLite URI access, and <code>pytest</code> security regression coverage.</li>
      </ul>
      <p>
        <code>TypeScript</code> · <code>React</code> · <code>Three.js</code> · <code>Python</code> · <code>SciPy</code> · <code>Flask</code> · <code>PostgreSQL</code> · <code>SQL</code>
      </p>
      <p>
        <a href="https://github.com/na-real/Caliber">📂 <strong>Source Code &amp; Architecture</strong></a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🧠 NEXORA — AI Career Intelligence Platform</h3>
      <p>
        <em>Your Career. Your Next Chapter.</em><br />
        A security-first AI resume builder, cover letter generator, and career intelligence platform built around <strong>zero fabrication</strong> and <strong>approval-first tailoring</strong>.
      </p>
      <ul>
        <li><strong>Human-in-the-Loop AI:</strong> Side-by-side tailoring diffs with linked JD evidence — approve, reject, or edit before creating a new versioned snapshot.</li>
        <li><strong>End-to-End Career Suite:</strong> 5 ATS-readable templates, PDF (ReportLab) &amp; DOCX export, ATS compatibility scoring, and skill-gap roadmaps.</li>
        <li><strong>Production Engineering:</strong> Argon2id auth, CSRF &amp; rate limiting, strict user isolation, and deterministic Demo Mode when no API key is set.</li>
      </ul>
      <p>
        <code>Python</code> · <code>Flask</code> · <code>SQLAlchemy</code> · <code>OpenAI SDK</code> · <code>ReportLab</code> · <code>Fly.io</code>
      </p>
      <p>
        <a href="https://nexora-shimmering-voice-4094.fly.dev/">🔗 <strong>Live Deployment</strong></a> &nbsp;•&nbsp;
        <a href="https://github.com/na-real/nexora">📂 <strong>Source Code</strong></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>✈️ SkyTracker — Flight Price Intelligence</h3>
      <p>
        <em>Real-Time Fare Discovery &amp; Automated Price Radar.</em><br />
        A full-stack flight price tracking platform combining live carrier comparisons, historical price chronicles, and scheduled drop alerts.
      </p>
      <ul>
        <li><strong>Multi-Source Search:</strong> One-way, round-trip, and multi-city search with canonical IATA resolution and city aliases.</li>
        <li><strong>Autonomous Price Radar:</strong> 6-hour Render cron monitoring with confirmed price-drop detection and TLS SMTP email alerts.</li>
        <li><strong>Craft &amp; Quality:</strong> WebGL celestial dark aesthetic, parameterized SQL, anti-bot honeypots, plus pytest &amp; Node.js test suites with CI.</li>
      </ul>
      <p>
        <code>Python</code> · <code>Flask</code> · <code>PostgreSQL</code> · <code>JavaScript</code> · <code>WebGL</code> · <code>Render</code>
      </p>
      <p>
        <a href="https://flight-price-tracker-30xk.onrender.com/">🔗 <strong>Live Deployment</strong></a> &nbsp;•&nbsp;
        <a href="https://github.com/na-real/flight-price-tracker">📂 <strong>Source Code</strong></a>
      </p>
    </td>
  </tr>
</table>

---

## 🛠️ Tech Stack & Engineering Toolkit

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py,ts,js,cpp,java,html,css,react,nextjs,tailwind,vite,threejs,flask,postgres,sqlite,supabase,docker,git,github,githubactions,vscode&perline=7&theme=dark" />
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=py,ts,js,cpp,java,html,css,react,nextjs,tailwind,vite,threejs,flask,postgres,sqlite,supabase,docker,git,github,githubactions,vscode&perline=7&theme=light" />
  <img alt="Tech Stack Icons" src="https://skillicons.dev/icons?i=py,ts,js,cpp,java,html,css,react,nextjs,tailwind,vite,threejs,flask,postgres,sqlite,supabase,docker,git,github,githubactions,vscode&perline=7&theme=dark" />
</picture>

</div>

| Domain | Technologies & Practices |
| :--- | :--- |
| **Languages** | `Python`, `TypeScript`, `JavaScript`, `SQL`, `C++`, `Java` |
| **Frontend & 3D** | `React`, `Vite`, `Three.js`, `WebGL`, `Tailwind CSS`, `HTML5 / CSS3`, `Next.js` *(exploring)* |
| **Backend, AI & Data** | `FastAPI`, `Flask`, `Pydantic v2`, `SQLAlchemy`, `Gunicorn`, `OpenAI SDK`, `SciPy`, `pandas`, `NumPy`, `REST APIs` |
| **Databases & Cloud** | `PostgreSQL (RLS)`, `SQLite`, `Supabase`, `Docker`, `Fly.io`, `Render`, `Render Cron Jobs` |
| **Security & DevSecOps** | `Argon2id`, `Fail-Closed Auth`, `SARIF 2.1.0`, `CSRF & Rate Limiting`, `Bandit`, `Semgrep`, `Gitleaks`, `pip-audit`, `CycloneDX SBOM`, `pytest`, `GitHub Actions CI` |

---

## 📊 GitHub Telemetry

> Auto-updated twice daily via [`.github/workflows/update-profile.yml`](./.github/workflows/update-profile.yml) and [`scripts/update_profile.py`](./scripts/update_profile.py) — rendered directly to adaptive SVGs with zero external stats-server downtime.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/stats-light.svg" />
  <img alt="GitHub Engineering Telemetry" src="./assets/stats-dark.svg" width="100%" />
</picture>

</div>

---

## 📂 Repository Index

<!-- PROJECTS:START -->
| Repository | Type | Primary Stack | Live / Reference | Last Updated |
| :--- | :---: | :---: | :---: | :---: |
| [**na-real**](https://github.com/na-real/na-real) | `Original` | `Python` | — | `2027-01-01` |
| [**web3d-studio**](https://github.com/na-real/web3d-studio) | `Original` | `JavaScript` | — | `2026-12-31` |
| [**sentinel-ai**](https://github.com/na-real/sentinel-ai) | `Original` | `Python` | — | `2026-12-23` |
| [**flight-price-tracker**](https://github.com/na-real/flight-price-tracker) | `Original` | `Python` | [Live Demo](https://flight-price-tracker-30xk.onrender.com) | `2026-12-22` |
| [**Caliber**](https://github.com/na-real/Caliber) | `Original` | `TypeScript` | — | `2026-12-21` |
| [**nexora**](https://github.com/na-real/nexora) | `Original` | `Python` | [Live Demo](https://nexora-shimmering-voice-4094.fly.dev/) | `2026-12-15` |
| [**pre-commit-hooks-safety**](https://github.com/na-real/pre-commit-hooks-safety) | `OSS Fork` | `—` | — | `2026-12-12` |
| [**sysguard**](https://github.com/na-real/sysguard) | `OSS Fork` | `—` | — | `2026-12-11` |
| [**first-contributions**](https://github.com/na-real/first-contributions) | `OSS Fork` | `—` | [Live Demo](https://firstcontributions.github.io) | `2026-12-11` |
<!-- PROJECTS:END -->

---

## ⚡ Recent GitHub Activity

<!-- ACTIVITY:START -->
- `2026-12-31` — Pushed **1 commit** to [na-real/web3d-studio](https://github.com/na-real/web3d-studio)
- `2026-12-31` — Pushed **1 commit** to [na-real/web3d-studio](https://github.com/na-real/web3d-studio)
- `2026-12-30` — Pushed **1 commit** to [na-real/web3d-studio](https://github.com/na-real/web3d-studio)
- `2026-12-30` — Created branch in [na-real/web3d-studio](https://github.com/na-real/web3d-studio)
- `2026-12-30` — Pushed **1 commit** to [na-real/na-real](https://github.com/na-real/na-real)
- `2026-12-23` — Pushed **1 commit** to [na-real/sentinel-ai](https://github.com/na-real/sentinel-ai)
<!-- ACTIVITY:END -->

---

## 🤝 Open Source & Collaboration

- Contributed `uv.lock` dependency-scanning support to [`Lucas-C/pre-commit-hooks-safety`](https://github.com/Lucas-C/pre-commit-hooks-safety/pull/70) (PR #70) and exploring Linux health/security tooling ([`sysguard`](https://github.com/na-real/sysguard)).
- Open to **Software Engineering, AppSec, and AI Engineering internships**, full-stack collaborations, and open-source projects.

<div align="center">

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
  <img alt="Build real systems. Ship with care. Verify everything." src="./assets/footer-dark.svg" width="100%" />
</picture>

</div>
