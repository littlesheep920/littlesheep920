<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.png" />
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.png" />
  <img src="assets/hero-dark.png" alt="littlesheep920 · 在心沿儿 — Detective Engineering Dossier" width="100%" />
</picture>

<br/>

<p>
<a href="#about">About 关于</a> · <a href="#projects">Projects 项目</a> · <a href="#architecture">Architecture 架构</a> · <a href="#tech-stack">Tech Stack 技术栈</a> · <a href="#activity">Activity 数据</a> · <a href="#contact">Contact 联系</a>
</p>

</div>

<br/>

<a id="about"></a>

## About · 关于我

<div align="center">
<table>
<tr>
<td width="34%" align="center" valign="middle">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/haibara-card-dark.png" />
  <source media="(prefers-color-scheme: light)" srcset="assets/haibara-card-light.png" />
  <img src="assets/haibara-card-light.png" width="245" alt="Haibara Ai Exhibit Card · 在心沿儿" />
</picture>

</td>
<td width="66%" valign="top">

```yaml
identity  : 在心沿儿 (littlesheep920)
education : Electronic Information Engineering · Tianjin University (天津大学)
focus     : AI Agent Engineering · Auditable LLM Systems · Python Full-Stack
building  : SuperCoder — AI capability governance & R&D orchestration
```

- **Auditable by default · 默认可审计** — Agents should plan, invoke tools, ground answers in retrieved evidence, and leave a replayable trace for every decision.
- **Contract-first & resilient · 契约驱动与降级韧性** — Freeze interface contracts alongside code, and design deterministic fallbacks when external LLM APIs are offline.
- **From notes to runnable tools · 从想法到可运行作品** — Turning research workflows and domain problems into maintainable backends, pipelines, and interactive interfaces.

</td>
</tr>
</table>
</div>

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/divider-light.svg" />
  <img src="assets/divider-light.svg" width="100%" alt="" />
</picture>

<a id="projects"></a>

## Featured Projects · 代表项目

<table width="100%">
<tr>
<td width="50%" valign="top">

### [<img src="https://img.shields.io/badge/01-1F4E8C?style=flat-square" alt="01" /> SuperCoder](https://github.com/littlesheep920/SuperCoder)

**AI Capability Governance & R&D Orchestration Platform**
面向企业研发流程的 AI 能力资产治理与智能编排平台

Unifies Prompt, Skill, MCP, and Tool registries with a 7-state lifecycle, hybrid BM25 + vector + rerank retrieval, sandboxed auto-evaluation, and 6 frozen architecture contract docs.

`Python 3.12` · `FastAPI` · `Vue 3` · `TypeScript` · `MySQL 8.0` · `MCP`

<img src="https://img.shields.io/github/stars/littlesheep920/SuperCoder?style=flat-square&color=B6891B&label=stars&labelColor=161B22" alt="SuperCoder stars" /> <img src="https://img.shields.io/github/last-commit/littlesheep920/SuperCoder?style=flat-square&color=1F4E8C&label=updated&labelColor=161B22" alt="SuperCoder updated" />

</td>
<td width="50%" valign="top">

### [<img src="https://img.shields.io/badge/02-1F4E8C?style=flat-square" alt="02" /> FTO-AGENT](https://github.com/littlesheep920/FTO-AGENT)

**Multi-Agent Patent Freedom-to-Operate System**
面向中国法域的 8-Agent 专利自由实施分析系统

Coordinates 8 specialized LangGraph sub-agents for patent retrieval fallback, legal status checks, item-by-item claim charting, and full offline rule-engine degradation when no LLM key is set.

`FastAPI` · `LangGraph` · `Tortoise ORM` · `Vue 3` · `MySQL`

<img src="https://img.shields.io/github/stars/littlesheep920/FTO-AGENT?style=flat-square&color=B6891B&label=stars&labelColor=161B22" alt="FTO-AGENT stars" /> <img src="https://img.shields.io/github/last-commit/littlesheep920/FTO-AGENT?style=flat-square&color=1F4E8C&label=updated&labelColor=161B22" alt="FTO-AGENT updated" />

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [<img src="https://img.shields.io/badge/03-1F4E8C?style=flat-square" alt="03" /> pdf-textbook-slides](https://github.com/littlesheep920/pdf-textbook-slides)

**Textbook PDF to Interactive Teaching Slides**
教辅教材 PDF（含扫描件）转 16:9 单文件讲题幻灯片

Transforms scanned or digital textbook PDFs into offline single-file HTML decks with progressive reveal, KaTeX equations, hand-drawn inline SVG diagrams, crop QA, and 16:9 PDF export.

`Python` · `PyMuPDF` · `KaTeX` · `Inline SVG` · `Headless Chrome`

<img src="https://img.shields.io/github/stars/littlesheep920/pdf-textbook-slides?style=flat-square&color=B6891B&label=stars&labelColor=161B22" alt="pdf-textbook-slides stars" /> <img src="https://img.shields.io/github/last-commit/littlesheep920/pdf-textbook-slides?style=flat-square&color=1F4E8C&label=updated&labelColor=161B22" alt="pdf-textbook-slides updated" />

</td>
<td width="50%" valign="top">

### [<img src="https://img.shields.io/badge/04-1F4E8C?style=flat-square" alt="04" /> ai-agent-learning](https://github.com/littlesheep920/ai-agent-learning)

**Modular RAG Question-Answering Lab**
模块化 RAG 知识问答与交互式检索实践

Clean retrieval-augmented generation pipeline covering document chunking, embedding generation, Chroma vector retrieval, and prompt assembly with both CLI and Gradio web interfaces.

`Python` · `LangChain` · `Chroma` · `GLM-4-Flash` · `Gradio`

<img src="https://img.shields.io/github/stars/littlesheep920/ai-agent-learning?style=flat-square&color=B6891B&label=stars&labelColor=161B22" alt="ai-agent-learning stars" /> <img src="https://img.shields.io/github/last-commit/littlesheep920/ai-agent-learning?style=flat-square&color=1F4E8C&label=updated&labelColor=161B22" alt="ai-agent-learning updated" />

</td>
</tr>
</table>

**More Public Work · 更多公开小作品**

- **[personal-digital-garden](https://github.com/littlesheep920/personal-digital-garden)** — Personal digital garden & editorial notes site with dual-theme styling (`HTML` · `CSS` · `JavaScript`)
- **[valorant-sens-tester](https://github.com/littlesheep920/valorant-sens-tester)** — FPS mouse tracking & clicking trainer for finding optimal sensitivity (`Python` · `Pygame`)

<br/>

<div align="center">

<a href="https://github.com/littlesheep920?tab=repositories">
  <img src="https://img.shields.io/badge/View%20All%20Repositories%20%C2%B7%20%E6%9F%A5%E7%9C%8B%E5%85%A8%E9%83%A8%E5%85%AC%E5%BC%80%E4%BB%93%E5%BA%93-1F4E8C?style=flat-square&logo=github&logoColor=white" alt="View all repositories" />
</a>

</div>

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/divider-light.svg" />
  <img src="assets/divider-light.svg" width="100%" alt="" />
</picture>

<a id="architecture"></a>

## Agent Architecture · 智能体架构

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/architecture-light.svg" />
  <img src="assets/architecture-light.svg" width="100%" alt="Agent Case Flow · 可审计智能体推理链路" />
</picture>

</div>

| Module<br/>模块 | Responsibility · 核心职责 | Engineering Practice · 工程实现 |
| :--- | :--- | :--- |
| **Planner**<br/><sub>任务规划</sub> | Decompose goals and route execution steps | ReAct loops, state routing, structured schemas |
| **Tool Use**<br/><sub>工具调用</sub> | Invoke external services and workspace tools | Typed function calling & stdio MCP servers |
| **Memory**<br/><sub>上下文记忆</sub> | Persist turn context and workflow state | Session checkpoints & database-backed logs |
| **Hybrid RAG**<br/><sub>混合检索</sub> | Ground outputs in verifiable citations | BM25 + vector recall (`Chroma` / `Qwen3`) + reranking |
| **Multi-Agent**<br/><sub>多智能体</sub> | Coordinate specialized reasoning roles | `LangGraph` state machines & deterministic fallbacks |
| **Eval & Audit**<br/><sub>评测留痕</sub> | Verify quality and record reproducible traces | Sandboxed test suites, scoring rubrics & trace logs |

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/divider-light.svg" />
  <img src="assets/divider-light.svg" width="100%" alt="" />
</picture>

<a id="tech-stack"></a>

## Tech Stack · 技术栈

| Layer · 层次 | Stack · 技术选型 | Primary Usage · 主要场景 |
| :--- | :--- | :--- |
| **Core & Backend**<br/><sub>核心后端</sub> | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white) ![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white) ![Tortoise ORM](https://img.shields.io/badge/Tortoise%20ORM-1F4E8C?style=flat-square) | Async APIs, domain contracts, task queues, PDF & pipeline scripts |
| **AI & Agents**<br/><sub>智能体与检索</sub> | ![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langgraph&logoColor=white) ![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square) ![MCP](https://img.shields.io/badge/MCP-161B22?style=flat-square&logo=modelcontextprotocol&logoColor=white) ![DeepSeek](https://img.shields.io/badge/DeepSeek-4D6BFE?style=flat-square) ![Chroma](https://img.shields.io/badge/Chroma-E2725B?style=flat-square) ![Gradio](https://img.shields.io/badge/Gradio-F97316?style=flat-square&logo=gradio&logoColor=white) | Multi-agent orchestration, MCP tool servers, hybrid search & RAG |
| **Frontend & UI**<br/><sub>前端与交互</sub> | ![Vue 3](https://img.shields.io/badge/Vue%203-42B883?style=flat-square&logo=vuedotjs&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white) ![Vite](https://img.shields.io/badge/Vite-646CFF?style=flat-square&logo=vite&logoColor=white) ![HTML5](https://img.shields.io/badge/HTML5%20%26%20CSS3-E34F26?style=flat-square&logo=html5&logoColor=white) | Agent consoles, visual dossier views, single-file slide decks |
| **Data & Infra**<br/><sub>数据与工程</sub> | ![MySQL](https://img.shields.io/badge/MySQL%208.0-4479A1?style=flat-square&logo=mysql&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Nginx](https://img.shields.io/badge/Nginx-009639?style=flat-square&logo=nginx&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white) ![Linux](https://img.shields.io/badge/Linux-333A45?style=flat-square&logo=linux&logoColor=white) | Relational storage, multi-service compose, CI telemetry automation |

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/divider-light.svg" />
  <img src="assets/divider-light.svg" width="100%" alt="" />
</picture>

<a id="activity"></a>

## GitHub Activity · 开源活跃档案

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/stats-light.svg" />
  <img src="assets/stats-light.svg" width="100%" alt="Case Telemetry · 开源活跃档案" />
</picture>

<br/><br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/littlesheep920/littlesheep920/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/littlesheep920/littlesheep920/output/github-contribution-grid-snake.svg" />
  <img alt="Contribution Snake Animation" src="https://raw.githubusercontent.com/littlesheep920/littlesheep920/output/github-contribution-grid-snake.svg" />
</picture>

<br/>

<details>
<summary><strong>3D Isometric Contribution Graph · 展开 3D 贡献地形图</strong></summary>

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="profile-3d-contrib/profile-night-view.svg" />
  <source media="(prefers-color-scheme: light)" srcset="profile-3d-contrib/profile-green.svg" />
  <img width="100%" src="profile-3d-contrib/profile-green.svg" alt="3D Contribution Graph" />
</picture>

</details>

</div>

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/divider-light.svg" />
  <img src="assets/divider-light.svg" width="100%" alt="" />
</picture>

<a id="contact"></a>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.png" />
  <source media="(prefers-color-scheme: light)" srcset="assets/footer-light.png" />
  <img src="assets/footer-dark.png" width="100%" alt="Keep Observing — Every step leaves evidence" />
</picture>

<br/><br/>

<a href="mailto:3023234119@tju.edu.cn">
  <img src="https://img.shields.io/badge/EMAIL-3023234119%40tju.edu.cn-1F4E8C?style=flat-square&logo=gmail&logoColor=white" alt="Email" />
</a>
<a href="https://github.com/littlesheep920">
  <img src="https://img.shields.io/badge/GITHUB-littlesheep920-161B22?style=flat-square&logo=github&logoColor=white" alt="GitHub" />
</a>

<br/><br/>

<sub>Designed & maintained with self-hosted GitHub GraphQL telemetry · <a href="https://github.com/Platane/snk">snk</a> · <a href="https://github.com/yoshi389111/github-profile-3d-contrib">github-profile-3d-contrib</a></sub>

</div>
