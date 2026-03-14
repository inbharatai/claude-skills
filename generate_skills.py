import os

BASE = "C:/Users/reetu/Desktop/claude-skills/skills"

SKILLS = {
    "pdf": ("pdf", "PDF", "Process, generate, and manipulate PDF files — extract text, merge, split, rotate, watermark, fill forms, and OCR scanned PDFs.", "Documents & Files", ["claude.ai", "claude-code", "api"], ["python", "pypdf2", "reportlab"]),
    "docx": ("docx", "Word Document", "Create, read, edit, and manipulate Word .docx files with full formatting — tables of contents, headings, page numbers, letterheads, tracked changes.", "Documents & Files", ["claude.ai", "claude-code", "api"], ["python", "python-docx"]),
    "pptx": ("pptx", "PowerPoint", "Create, edit, and extract content from .pptx presentations — slide decks, pitch decks, speaker notes, animations, and templates.", "Documents & Files", ["claude.ai", "claude-code", "api"], ["python", "python-pptx"]),
    "xlsx": ("xlsx", "Excel Spreadsheet", "Create, read, edit, and fix spreadsheets — add columns, compute formulas, format cells, generate charts, and clean messy tabular data.", "Documents & Files", ["claude.ai", "claude-code", "api"], ["python", "openpyxl"]),
    "csv-analyzer": ("csv-analyzer", "CSV Analyzer", "Analyze, clean, transform, and summarize CSV files — detect anomalies, compute statistics, and produce actionable insights.", "Documents & Files", ["claude.ai", "claude-code", "api"], ["python", "pandas"]),
    "json-formatter": ("json-formatter", "JSON Formatter", "Format, validate, transform, and query JSON data — pretty-print, minify, diff two JSON objects, and extract fields with JSONPath.", "Documents & Files", ["claude.ai", "claude-code", "api"], ["node", "python"]),
    "xml-parser": ("xml-parser", "XML Parser", "Parse, transform, validate, and convert XML documents — XPath queries, XSLT transforms, schema validation, and XML-to-JSON conversion.", "Documents & Files", ["claude.ai", "claude-code", "api"], ["python", "lxml"]),
    "markdown-pro": ("markdown-pro", "Markdown Pro", "Generate, format, and convert Markdown documents — README files, wikis, changelogs, and full documentation sites.", "Documents & Files", ["claude.ai", "claude-code", "api"], []),
    "epub-creator": ("epub-creator", "ePub Creator", "Package text and images into valid ePub 3 e-books — chapters, TOC, cover images, and metadata for Kindle and Apple Books.", "Documents & Files", ["claude.ai", "claude-code", "api"], ["python", "ebooklib"]),
    "latex-writer": ("latex-writer", "LaTeX Writer", "Author and compile LaTeX documents — academic papers, theses, mathematical equations, bibliographies, and Beamer presentations.", "Documents & Files", ["claude.ai", "claude-code", "api"], ["latex"]),
    "mail-merge": ("mail-merge", "Mail Merge", "Generate personalized documents from templates and data sources — bulk letters, certificates, invoices, and email campaigns.", "Documents & Files", ["claude.ai", "claude-code", "api"], ["python"]),
    "template-engine": ("template-engine", "Template Engine", "Build, render, and manage document templates with dynamic variables, conditionals, and loops using Jinja2 or Handlebars.", "Documents & Files", ["claude.ai", "claude-code", "api"], ["python", "jinja2"]),
    "contract-generator": ("contract-generator", "Contract Generator", "Draft professional legal contracts — NDAs, service agreements, employment contracts, and SaaS terms with customizable clauses.", "Documents & Files", ["claude.ai", "api"], []),
    "invoice-creator": ("invoice-creator", "Invoice Creator", "Generate professional PDF invoices with line items, taxes, discounts, payment terms, and company branding.", "Documents & Files", ["claude.ai", "claude-code", "api"], ["python", "reportlab"]),
    "resume-builder": ("resume-builder", "Resume Builder", "Craft ATS-optimized resumes and cover letters tailored to specific job descriptions — formats for multiple industries.", "Documents & Files", ["claude.ai", "api"], []),
    "form-filler": ("form-filler", "Form Filler", "Automatically fill PDF and HTML forms from structured data — applications, registrations, and government forms.", "Documents & Files", ["claude.ai", "claude-code", "api"], ["python", "pypdf2"]),
    "report-builder": ("report-builder", "Report Builder", "Compile data-driven reports with charts, tables, and narrative sections — business reports, research summaries, and dashboards.", "Documents & Files", ["claude.ai", "claude-code", "api"], ["python"]),
    "algorithmic-art": ("algorithmic-art", "Algorithmic Art", "Generate creative algorithmic and generative art using code — fractals, parametric patterns, noise fields, and procedural imagery.", "Creative & Design", ["claude.ai", "api"], ["python", "p5js"]),
    "canvas-design": ("canvas-design", "Canvas Design", "Design and render graphics on HTML5 Canvas — illustrations, diagrams, UI mockups, and interactive visual elements.", "Creative & Design", ["claude.ai", "api"], ["javascript", "canvas"]),
    "brand-guidelines": ("brand-guidelines", "Brand Guidelines", "Create and enforce brand identity guidelines — logo usage, color palettes, typography, tone-of-voice, and asset libraries.", "Creative & Design", ["claude.ai", "api"], []),
    "theme-factory": ("theme-factory", "Theme Factory", "Generate complete UI themes — color tokens, spacing scales, typography systems, and dark/light mode variants.", "Creative & Design", ["claude.ai", "claude-code", "api"], ["css", "tailwind"]),
    "frontend-design": ("frontend-design", "Frontend Design", "Design pixel-perfect frontend UIs with HTML/CSS/Tailwind — responsive layouts, component libraries, and design-to-code workflows.", "Creative & Design", ["claude.ai", "claude-code", "api"], ["html", "css", "tailwind"]),
    "slack-gif-creator": ("slack-gif-creator", "Slack GIF Creator", "Create custom animated GIFs optimized for Slack — reactions, celebrations, status indicators, and team mascots.", "Creative & Design", ["claude.ai", "api"], ["python", "pillow"]),
    "logo-designer": ("logo-designer", "Logo Designer", "Design SVG logos with multiple variants — primary, monochrome, favicon, and animated versions with brand alignment.", "Creative & Design", ["claude.ai", "api"], ["svg"]),
    "icon-generator": ("icon-generator", "Icon Generator", "Generate consistent icon sets in SVG — line icons, filled icons, duotone, and multi-size PNG exports for apps and websites.", "Creative & Design", ["claude.ai", "claude-code", "api"], ["svg"]),
    "color-palette": ("color-palette", "Color Palette", "Build harmonious color palettes — complementary, analogous, triadic schemes with WCAG contrast checks and CSS variable exports.", "Creative & Design", ["claude.ai", "api"], []),
    "ui-mockup": ("ui-mockup", "UI Mockup", "Create high-fidelity UI mockups in HTML/CSS — dashboards, mobile screens, landing pages, and component previews.", "Creative & Design", ["claude.ai", "api"], ["html", "css"]),
    "wireframe-builder": ("wireframe-builder", "Wireframe Builder", "Generate low-fidelity wireframes and user-flow diagrams — screens, navigation maps, and interaction annotations.", "Creative & Design", ["claude.ai", "api"], []),
    "design-system": ("design-system", "Design System", "Build complete design systems — component tokens, Storybook stories, Figma variables, and living style guides.", "Creative & Design", ["claude.ai", "claude-code", "api"], ["react", "storybook"]),
    "svg-animator": ("svg-animator", "SVG Animator", "Create animated SVGs with GSAP or CSS — loaders, illustrations, icon animations, and micro-interactions.", "Creative & Design", ["claude.ai", "api"], ["svg", "gsap"]),
    "css-art": ("css-art", "CSS Art", "Generate pure CSS art and illustrations — portraits, landscapes, UI elements, and interactive CSS-only animations.", "Creative & Design", ["claude.ai", "api"], ["css"]),
    "pixel-art": ("pixel-art", "Pixel Art", "Design pixel art sprites, tilesets, and animations — game assets, retro icons, and character sheets.", "Creative & Design", ["claude.ai", "api"], []),
    "infographic-builder": ("infographic-builder", "Infographic Builder", "Build data-rich infographics as SVG or HTML — timelines, process flows, comparison charts, and statistical summaries.", "Creative & Design", ["claude.ai", "api"], ["svg", "d3"]),
    "chart-designer": ("chart-designer", "Chart Designer", "Design and generate publication-quality charts — bar, line, pie, scatter, heatmaps, and interactive D3 visualizations.", "Creative & Design", ["claude.ai", "claude-code", "api"], ["python", "matplotlib", "d3"]),
    "data-viz": ("data-viz", "Data Visualization", "Transform raw data into compelling interactive visualizations — dashboards, maps, network graphs, and Sankey diagrams.", "Creative & Design", ["claude.ai", "claude-code", "api"], ["d3", "plotly", "vega"]),
    "typography-guide": ("typography-guide", "Typography Guide", "Select and pair typefaces, set type scales, and generate CSS typography systems for web and print.", "Creative & Design", ["claude.ai", "api"], ["css"]),
    "accessibility-checker": ("accessibility-checker", "Accessibility Checker", "Audit and fix accessibility issues — WCAG 2.2 compliance, ARIA labels, color contrast, keyboard navigation, and screen-reader compatibility.", "Creative & Design", ["claude.ai", "claude-code", "api"], ["axe", "lighthouse"]),
    "dark-mode-converter": ("dark-mode-converter", "Dark Mode Converter", "Convert any UI to a polished dark mode — semantic color tokens, system preference detection, and smooth transitions.", "Creative & Design", ["claude.ai", "claude-code", "api"], ["css", "tailwind"]),
    "claude-api": ("claude-api", "Claude API", "Build apps with the Anthropic Claude API — chat completions, tool use, streaming, vision, and multi-turn conversations.", "Development", ["claude.ai", "claude-code", "api"], ["python", "typescript", "anthropic-sdk"]),
    "mcp-builder": ("mcp-builder", "MCP Builder", "Scaffold and implement Model Context Protocol servers — tools, resources, prompts, and sampling handlers.", "Development", ["claude-code", "api"], ["typescript", "python"]),
    "web-artifacts-builder": ("web-artifacts-builder", "Web Artifacts Builder", "Build interactive HTML/CSS/JS artifacts — widgets, calculators, games, and mini-apps that run directly in Claude.", "Development", ["claude.ai", "api"], ["html", "css", "javascript"]),
    "webapp-testing": ("webapp-testing", "Web App Testing", "Write and run comprehensive web app tests — unit, integration, E2E with Playwright/Cypress, and visual regression.", "Development", ["claude-code", "api"], ["playwright", "cypress", "jest"]),
    "api-designer": ("api-designer", "API Designer", "Design RESTful and RPC APIs — OpenAPI specs, request/response schemas, error codes, versioning, and documentation.", "Development", ["claude.ai", "claude-code", "api"], ["openapi", "swagger"]),
    "rest-api-builder": ("rest-api-builder", "REST API Builder", "Scaffold production-ready REST APIs with authentication, rate limiting, validation, and OpenAPI docs.", "Development", ["claude-code", "api"], ["fastapi", "express", "rails"]),
    "graphql-builder": ("graphql-builder", "GraphQL Builder", "Design and implement GraphQL schemas — types, queries, mutations, subscriptions, resolvers, and federation.", "Development", ["claude-code", "api"], ["graphql", "apollo", "hasura"]),
    "docker-composer": ("docker-composer", "Docker Composer", "Write Dockerfiles and docker-compose files — multi-stage builds, health checks, volumes, networks, and production configurations.", "Development", ["claude-code", "api"], ["docker"]),
    "kubernetes-helper": ("kubernetes-helper", "Kubernetes Helper", "Author Kubernetes manifests — Deployments, Services, Ingress, ConfigMaps, Secrets, HPA, and Helm charts.", "Development", ["claude-code", "api"], ["kubernetes", "helm"]),
    "ci-cd-builder": ("ci-cd-builder", "CI/CD Builder", "Create CI/CD pipelines — GitHub Actions, GitLab CI, Jenkins, and CircleCI with test, build, and deploy stages.", "Development", ["claude-code", "api"], ["github-actions", "gitlab-ci"]),
    "code-reviewer": ("code-reviewer", "Code Reviewer", "Perform thorough code reviews — bugs, security issues, performance bottlenecks, style violations, and architectural concerns.", "Development", ["claude.ai", "claude-code", "api"], []),
    "refactor-assistant": ("refactor-assistant", "Refactor Assistant", "Refactor codebases with confidence — extract methods, reduce complexity, apply SOLID principles, and modernize legacy code.", "Development", ["claude.ai", "claude-code", "api"], []),
    "debug-helper": ("debug-helper", "Debug Helper", "Diagnose and fix bugs systematically — error analysis, stack trace interpretation, root cause identification, and fix suggestions.", "Development", ["claude.ai", "claude-code", "api"], []),
    "db-schema-designer": ("db-schema-designer", "DB Schema Designer", "Design normalized relational database schemas — ERDs, indexes, constraints, migrations, and performance optimization.", "Development", ["claude.ai", "claude-code", "api"], ["postgresql", "mysql", "sqlite"]),
    "sql-builder": ("sql-builder", "SQL Builder", "Write and optimize complex SQL queries — JOINs, CTEs, window functions, query plans, and dialect-specific syntax.", "Development", ["claude.ai", "claude-code", "api"], ["postgresql", "mysql", "sqlite", "bigquery"]),
    "migration-generator": ("migration-generator", "Migration Generator", "Generate database migrations with up/down scripts — Alembic, Flyway, Liquibase, and framework-native migrations.", "Development", ["claude-code", "api"], ["alembic", "flyway"]),
    "security-auditor": ("security-auditor", "Security Auditor", "Audit code for security vulnerabilities — OWASP Top 10, injection flaws, auth issues, secrets exposure, and dependency risks.", "Development", ["claude.ai", "claude-code", "api"], []),
    "perf-optimizer": ("perf-optimizer", "Performance Optimizer", "Profile and optimize application performance — algorithmic complexity, caching strategies, database queries, and bundle size.", "Development", ["claude.ai", "claude-code", "api"], []),
    "cli-builder": ("cli-builder", "CLI Builder", "Build polished command-line tools — argument parsing, help text, interactive prompts, progress bars, and shell completions.", "Development", ["claude-code", "api"], ["python", "click", "cobra", "oclif"]),
    "chrome-extension": ("chrome-extension", "Chrome Extension", "Build Chrome/Edge extensions — manifest v3, content scripts, service workers, popup UIs, and Chrome API integrations.", "Development", ["claude-code", "api"], ["javascript", "manifest-v3"]),
    "vscode-extension": ("vscode-extension", "VS Code Extension", "Create VS Code extensions — commands, language servers, tree views, webview panels, and marketplace publishing.", "Development", ["claude-code", "api"], ["typescript", "vscode-api"]),
    "react-component": ("react-component", "React Component", "Build production-ready React components — hooks, context, accessibility, TypeScript types, and Storybook stories.", "Development", ["claude.ai", "claude-code", "api"], ["react", "typescript"]),
    "vue-component": ("vue-component", "Vue Component", "Create Vue 3 components with Composition API — composables, Pinia store integration, TypeScript, and unit tests.", "Development", ["claude.ai", "claude-code", "api"], ["vue", "typescript"]),
    "angular-component": ("angular-component", "Angular Component", "Develop Angular components — services, pipes, directives, reactive forms, RxJS, and Angular Material.", "Development", ["claude.ai", "claude-code", "api"], ["angular", "typescript", "rxjs"]),
    "svelte-component": ("svelte-component", "Svelte Component", "Build Svelte 5 components — runes, stores, SvelteKit routing, and server-side rendering.", "Development", ["claude.ai", "claude-code", "api"], ["svelte", "sveltekit"]),
    "data-cleaner": ("data-cleaner", "Data Cleaner", "Clean messy datasets — handle missing values, fix dtypes, remove duplicates, normalize formats, and flag anomalies.", "Data & Analytics", ["claude.ai", "claude-code", "api"], ["python", "pandas"]),
    "data-transformer": ("data-transformer", "Data Transformer", "Transform and reshape data — pivot, melt, aggregate, join, and apply complex business rules to datasets.", "Data & Analytics", ["claude.ai", "claude-code", "api"], ["python", "pandas", "spark"]),
    "etl-pipeline": ("etl-pipeline", "ETL Pipeline", "Build end-to-end ETL pipelines — extract from APIs/databases, transform, validate, and load into data warehouses.", "Data & Analytics", ["claude-code", "api"], ["python", "airflow", "dbt"]),
    "sql-analyst": ("sql-analyst", "SQL Analyst", "Perform SQL-based data analysis — exploratory queries, aggregations, funnels, cohorts, and insight narratives.", "Data & Analytics", ["claude.ai", "claude-code", "api"], ["postgresql", "bigquery", "snowflake"]),
    "pandas-helper": ("pandas-helper", "Pandas Helper", "Master pandas operations — DataFrames, Series, groupby, merge, time-series resampling, and memory optimization.", "Data & Analytics", ["claude.ai", "claude-code", "api"], ["python", "pandas"]),
    "spark-builder": ("spark-builder", "Spark Builder", "Write PySpark and Spark SQL jobs — RDDs, DataFrames, streaming, MLlib, and cluster configuration.", "Data & Analytics", ["claude-code", "api"], ["python", "pyspark"]),
    "dashboard-builder": ("dashboard-builder", "Dashboard Builder", "Build interactive data dashboards — Streamlit, Dash, Grafana, and Power BI reports with live data sources.", "Data & Analytics", ["claude.ai", "claude-code", "api"], ["python", "streamlit", "plotly"]),
    "kpi-tracker": ("kpi-tracker", "KPI Tracker", "Design KPI frameworks — define metrics, set targets, build tracking templates, and generate progress reports.", "Data & Analytics", ["claude.ai", "api"], []),
    "ml-pipeline": ("ml-pipeline", "ML Pipeline", "Build end-to-end ML pipelines — data prep, feature engineering, model training, evaluation, and MLflow tracking.", "Data & Analytics", ["claude-code", "api"], ["python", "sklearn", "mlflow"]),
    "model-evaluator": ("model-evaluator", "Model Evaluator", "Evaluate ML models rigorously — cross-validation, confusion matrices, ROC curves, bias audits, and interpretability.", "Data & Analytics", ["claude.ai", "claude-code", "api"], ["python", "sklearn", "shap"]),
    "feature-engineer": ("feature-engineer", "Feature Engineer", "Design and create ML features — encoding, scaling, interaction terms, embeddings, and feature selection.", "Data & Analytics", ["claude-code", "api"], ["python", "pandas", "sklearn"]),
    "statistical-analyzer": ("statistical-analyzer", "Statistical Analyzer", "Run statistical analyses — hypothesis tests, regressions, ANOVA, confidence intervals, and power calculations.", "Data & Analytics", ["claude.ai", "claude-code", "api"], ["python", "scipy", "statsmodels"]),
    "ab-test-designer": ("ab-test-designer", "A/B Test Designer", "Design and analyze A/B tests — sample sizes, significance testing, multiple comparisons, and results interpretation.", "Data & Analytics", ["claude.ai", "api"], []),
    "cohort-analyzer": ("cohort-analyzer", "Cohort Analyzer", "Build cohort analyses — retention curves, LTV by cohort, churn funnels, and behavioral segmentation.", "Data & Analytics", ["claude.ai", "claude-code", "api"], ["python", "pandas"]),
    "data-storyteller": ("data-storyteller", "Data Storyteller", "Turn data into compelling narratives — executive summaries, annotated charts, and data-driven presentations.", "Data & Analytics", ["claude.ai", "api"], []),
    "doc-coauthoring": ("doc-coauthoring", "Document Co-Authoring", "Collaborate on long-form documents — track changes, merge edits, maintain consistent voice, and manage review cycles.", "Writing & Communication", ["claude.ai", "api"], []),
    "internal-comms": ("internal-comms", "Internal Comms", "Write internal communications — all-hands updates, policy announcements, team memos, and executive briefings.", "Writing & Communication", ["claude.ai", "api"], []),
    "email-composer": ("email-composer", "Email Composer", "Compose professional emails for any context — outreach, follow-ups, apologies, negotiations, and announcements.", "Writing & Communication", ["claude.ai", "api"], []),
    "newsletter-writer": ("newsletter-writer", "Newsletter Writer", "Write engaging email newsletters — hooks, curated content, CTAs, and subject line optimization for high open rates.", "Writing & Communication", ["claude.ai", "api"], []),
    "blog-writer": ("blog-writer", "Blog Writer", "Write SEO-optimized blog posts — research, outline, draft, and polish articles that rank and convert.", "Writing & Communication", ["claude.ai", "api"], []),
    "press-release": ("press-release", "Press Release", "Draft professional press releases — headline, dateline, lead, boilerplate, and media contact formatting.", "Writing & Communication", ["claude.ai", "api"], []),
    "technical-writer": ("technical-writer", "Technical Writer", "Create technical documentation — API docs, user guides, runbooks, architecture decision records, and onboarding guides.", "Writing & Communication", ["claude.ai", "claude-code", "api"], []),
    "copywriter": ("copywriter", "Copywriter", "Write high-converting copy — landing pages, ads, product descriptions, taglines, and brand narratives.", "Writing & Communication", ["claude.ai", "api"], []),
    "social-media-manager": ("social-media-manager", "Social Media Manager", "Manage social media content — platform-specific posts, hashtag strategies, content calendars, and engagement templates.", "Writing & Communication", ["claude.ai", "api"], []),
    "tweet-thread": ("tweet-thread", "Tweet Thread", "Craft viral tweet threads — hook tweets, narrative arcs, engagement CTAs, and optimal posting strategies.", "Writing & Communication", ["claude.ai", "api"], []),
    "linkedin-post": ("linkedin-post", "LinkedIn Post", "Write LinkedIn posts that build personal brand — thought leadership, storytelling, and algorithm-friendly formatting.", "Writing & Communication", ["claude.ai", "api"], []),
    "speech-writer": ("speech-writer", "Speech Writer", "Write speeches for any occasion — keynotes, toasts, eulogies, commencements, and investor pitches.", "Writing & Communication", ["claude.ai", "api"], []),
    "pitch-narrator": ("pitch-narrator", "Pitch Narrator", "Craft investor pitch narratives — problem/solution framing, market sizing, traction slides, and Q&A preparation.", "Writing & Communication", ["claude.ai", "api"], []),
    "meeting-summarizer": ("meeting-summarizer", "Meeting Summarizer", "Summarize meetings from transcripts — key decisions, action items, owners, deadlines, and follow-up emails.", "Writing & Communication", ["claude.ai", "api"], []),
    "proposal-writer": ("proposal-writer", "Proposal Writer", "Write winning proposals — RFP responses, project proposals, business cases, and partnership agreements.", "Writing & Communication", ["claude.ai", "api"], []),
    "grant-writer": ("grant-writer", "Grant Writer", "Write compelling grant applications — needs statements, project narratives, budgets, and evaluation plans.", "Writing & Communication", ["claude.ai", "api"], []),
    "policy-drafter": ("policy-drafter", "Policy Drafter", "Draft organizational policies — HR policies, data governance, acceptable-use, and regulatory compliance documents.", "Writing & Communication", ["claude.ai", "api"], []),
    "project-planner": ("project-planner", "Project Planner", "Build detailed project plans — WBS, Gantt charts, resource allocation, risk registers, and milestone tracking.", "Business & Productivity", ["claude.ai", "api"], []),
    "okr-tracker": ("okr-tracker", "OKR Tracker", "Design and track OKR frameworks — set objectives, measurable key results, check-in templates, and scoring rubrics.", "Business & Productivity", ["claude.ai", "api"], []),
    "sprint-planner": ("sprint-planner", "Sprint Planner", "Run agile sprints — backlog refinement, story pointing, sprint planning, daily standups, and retrospective formats.", "Business & Productivity", ["claude.ai", "api"], []),
    "meeting-agenda": ("meeting-agenda", "Meeting Agenda", "Create effective meeting agendas — objectives, time boxes, pre-read materials, and decision frameworks.", "Business & Productivity", ["claude.ai", "api"], []),
    "minutes-writer": ("minutes-writer", "Minutes Writer", "Write structured meeting minutes — attendance, decisions, action items, parking lot items, and next-meeting prep.", "Business & Productivity", ["claude.ai", "api"], []),
    "action-tracker": ("action-tracker", "Action Tracker", "Track and manage action items — owners, deadlines, status updates, and escalation workflows.", "Business & Productivity", ["claude.ai", "api"], []),
    "business-plan": ("business-plan", "Business Plan", "Write comprehensive business plans — executive summary, market analysis, financial projections, and competitive positioning.", "Business & Productivity", ["claude.ai", "api"], []),
    "financial-model": ("financial-model", "Financial Model", "Build financial models — P&L projections, cash flow forecasts, unit economics, DCF valuations, and scenario analysis.", "Business & Productivity", ["claude.ai", "claude-code", "api"], ["python", "excel"]),
    "market-analyzer": ("market-analyzer", "Market Analyzer", "Analyze markets — TAM/SAM/SOM sizing, Porter's Five Forces, SWOT analysis, and customer segmentation.", "Business & Productivity", ["claude.ai", "api"], []),
    "customer-success": ("customer-success", "Customer Success", "Build customer success playbooks — onboarding flows, health scoring, QBR templates, and churn intervention plans.", "Business & Productivity", ["claude.ai", "api"], []),
    "support-handler": ("support-handler", "Support Handler", "Write support responses — ticket triage, empathetic replies, escalation paths, and macro templates.", "Business & Productivity", ["claude.ai", "api"], []),
    "feedback-analyzer": ("feedback-analyzer", "Feedback Analyzer", "Analyze customer feedback — sentiment analysis, theme clustering, NPS interpretation, and improvement roadmaps.", "Business & Productivity", ["claude.ai", "claude-code", "api"], []),
    "job-description": ("job-description", "Job Description", "Write inclusive, compelling job descriptions — role summaries, requirements, benefits, and bias-free language.", "Business & Productivity", ["claude.ai", "api"], []),
    "interview-questions": ("interview-questions", "Interview Questions", "Generate structured interview guides — behavioral, technical, and situational questions with scoring rubrics.", "Business & Productivity", ["claude.ai", "api"], []),
    "performance-reviewer": ("performance-reviewer", "Performance Reviewer", "Write performance reviews — self-assessments, manager evaluations, 360 feedback synthesis, and development plans.", "Business & Productivity", ["claude.ai", "api"], []),
    "sop-builder": ("sop-builder", "SOP Builder", "Create standard operating procedures — step-by-step workflows, decision trees, safety notes, and version control.", "Business & Productivity", ["claude.ai", "api"], []),
    "course-creator": ("course-creator", "Course Creator", "Design full online courses — learning objectives, module outlines, lesson scripts, quizzes, and assessment rubrics.", "Education & Learning", ["claude.ai", "api"], []),
    "quiz-generator": ("quiz-generator", "Quiz Generator", "Generate quizzes from any content — multiple choice, true/false, short answer, and fill-in-the-blank with answer keys.", "Education & Learning", ["claude.ai", "api"], []),
    "flashcard-maker": ("flashcard-maker", "Flashcard Maker", "Create Anki-compatible flashcard decks — spaced repetition, cloze deletions, images, and export to CSV/APKG.", "Education & Learning", ["claude.ai", "claude-code", "api"], []),
    "lesson-planner": ("lesson-planner", "Lesson Planner", "Plan engaging lessons — objectives, warm-ups, instruction, guided practice, assessments, and differentiation strategies.", "Education & Learning", ["claude.ai", "api"], []),
    "curriculum-designer": ("curriculum-designer", "Curriculum Designer", "Design curricula — scope and sequence, standards alignment, unit plans, and pacing guides.", "Education & Learning", ["claude.ai", "api"], []),
    "rubric-creator": ("rubric-creator", "Rubric Creator", "Build assessment rubrics — criteria, performance levels, point values, and qualitative descriptors.", "Education & Learning", ["claude.ai", "api"], []),
    "explainer-writer": ("explainer-writer", "Explainer Writer", "Explain complex topics simply — analogies, Feynman technique breakdowns, and layered explanations for any audience.", "Education & Learning", ["claude.ai", "api"], []),
    "tutorial-builder": ("tutorial-builder", "Tutorial Builder", "Build step-by-step tutorials — prerequisites, numbered steps, screenshots, troubleshooting, and next-steps.", "Education & Learning", ["claude.ai", "claude-code", "api"], []),
    "docs-generator": ("docs-generator", "Docs Generator", "Auto-generate documentation from code — docstrings, API references, README files, and changelog entries.", "Education & Learning", ["claude.ai", "claude-code", "api"], []),
    "study-guide": ("study-guide", "Study Guide", "Create comprehensive study guides — key concepts, mnemonics, practice problems, and exam strategies.", "Education & Learning", ["claude.ai", "api"], []),
    "exam-prep": ("exam-prep", "Exam Prep", "Prepare for exams — practice tests, weak-area drills, timed quizzes, and performance feedback.", "Education & Learning", ["claude.ai", "api"], []),
    "learning-path": ("learning-path", "Learning Path", "Design personalized learning paths — skill assessment, resource curation, milestones, and progress tracking.", "Education & Learning", ["claude.ai", "api"], []),
    "concept-mapper": ("concept-mapper", "Concept Mapper", "Build concept maps and knowledge graphs — nodes, relationships, hierarchies, and Mermaid/Graphviz exports.", "Education & Learning", ["claude.ai", "api"], ["mermaid"]),
    "cohort-coach": ("cohort-coach", "Cohort Coach", "Facilitate cohort-based learning — weekly prompts, peer challenges, group projects, and community engagement.", "Education & Learning", ["claude.ai", "api"], []),
    "literature-reviewer": ("literature-reviewer", "Literature Reviewer", "Review academic literature — summarize papers, extract key findings, identify gaps, and synthesize research themes.", "Research & Analysis", ["claude.ai", "api"], []),
    "citation-manager": ("citation-manager", "Citation Manager", "Format and manage citations — APA, MLA, Chicago, IEEE, and Vancouver styles with BibTeX export.", "Research & Analysis", ["claude.ai", "api"], []),
    "research-summarizer": ("research-summarizer", "Research Summarizer", "Summarize research papers and reports — abstracts, key findings, methodology critique, and practical implications.", "Research & Analysis", ["claude.ai", "api"], []),
    "competitive-analyst": ("competitive-analyst", "Competitive Analyst", "Analyze competitors — feature matrices, pricing comparisons, positioning maps, and SWOT analysis.", "Research & Analysis", ["claude.ai", "api"], []),
    "market-researcher": ("market-researcher", "Market Researcher", "Conduct market research — survey design, interview scripts, secondary research synthesis, and insight reports.", "Research & Analysis", ["claude.ai", "api"], []),
    "trend-analyzer": ("trend-analyzer", "Trend Analyzer", "Identify and analyze trends — technology signals, market shifts, sentiment tracking, and future-back scenarios.", "Research & Analysis", ["claude.ai", "api"], []),
    "fact-checker": ("fact-checker", "Fact Checker", "Verify claims and sources — cross-reference facts, assess source credibility, and flag misinformation.", "Research & Analysis", ["claude.ai", "api"], []),
    "source-evaluator": ("source-evaluator", "Source Evaluator", "Evaluate information sources — CRAAP test, lateral reading, domain authority, and bias assessment.", "Research & Analysis", ["claude.ai", "api"], []),
    "bias-detector": ("bias-detector", "Bias Detector", "Detect cognitive and statistical biases — confirmation bias, survivorship bias, sampling issues, and logical fallacies.", "Research & Analysis", ["claude.ai", "api"], []),
    "survey-designer": ("survey-designer", "Survey Designer", "Design effective surveys — question types, Likert scales, skip logic, pilot testing, and analysis plans.", "Research & Analysis", ["claude.ai", "api"], []),
    "interview-guide": ("interview-guide", "Interview Guide", "Create qualitative interview guides — discussion guides, probing questions, thematic analysis, and synthesis frameworks.", "Research & Analysis", ["claude.ai", "api"], []),
    "ux-researcher": ("ux-researcher", "UX Researcher", "Plan and conduct UX research — usability tests, journey maps, affinity diagrams, and design recommendations.", "Research & Analysis", ["claude.ai", "api"], []),
    "dockerfile-builder": ("dockerfile-builder", "Dockerfile Builder", "Write optimized Dockerfiles — multi-stage builds, layer caching, security hardening, and minimal image sizes.", "DevOps & Infrastructure", ["claude-code", "api"], ["docker"]),
    "compose-creator": ("compose-creator", "Docker Compose Creator", "Create docker-compose configurations — service definitions, networks, volumes, health checks, and environment management.", "DevOps & Infrastructure", ["claude-code", "api"], ["docker"]),
    "terraform-writer": ("terraform-writer", "Terraform Writer", "Write Terraform infrastructure-as-code — providers, modules, state management, and cloud resource definitions.", "DevOps & Infrastructure", ["claude-code", "api"], ["terraform", "aws", "gcp", "azure"]),
    "github-actions": ("github-actions", "GitHub Actions", "Build GitHub Actions workflows — CI, CD, automated releases, dependency updates, and custom composite actions.", "DevOps & Infrastructure", ["claude-code", "api"], ["github-actions"]),
    "jenkins-pipeline": ("jenkins-pipeline", "Jenkins Pipeline", "Write Jenkins declarative and scripted pipelines — stages, parallel execution, credentials, and shared libraries.", "DevOps & Infrastructure", ["claude-code", "api"], ["jenkins", "groovy"]),
    "gitlab-ci": ("gitlab-ci", "GitLab CI", "Create GitLab CI/CD pipelines — stages, jobs, caching, artifacts, environments, and Auto DevOps customization.", "DevOps & Infrastructure", ["claude-code", "api"], ["gitlab-ci"]),
    "aws-architect": ("aws-architect", "AWS Architect", "Design AWS architectures — VPCs, EC2, ECS, Lambda, RDS, S3, CloudFront, and Well-Architected Framework reviews.", "DevOps & Infrastructure", ["claude.ai", "claude-code", "api"], ["aws", "terraform"]),
    "gcp-architect": ("gcp-architect", "GCP Architect", "Design Google Cloud architectures — GKE, Cloud Run, BigQuery, Pub/Sub, and Cloud Spanner solutions.", "DevOps & Infrastructure", ["claude.ai", "claude-code", "api"], ["gcp", "terraform"]),
    "azure-architect": ("azure-architect", "Azure Architect", "Design Azure architectures — AKS, Functions, Cosmos DB, Service Bus, and Azure AD integration patterns.", "DevOps & Infrastructure", ["claude.ai", "claude-code", "api"], ["azure", "terraform"]),
    "monitoring-setup": ("monitoring-setup", "Monitoring Setup", "Configure observability stacks — Prometheus, Grafana, alerting rules, SLOs, error budgets, and on-call runbooks.", "DevOps & Infrastructure", ["claude-code", "api"], ["prometheus", "grafana"]),
    "alerting-config": ("alerting-config", "Alerting Config", "Design alert configurations — thresholds, severity levels, routing, de-duplication, and escalation policies.", "DevOps & Infrastructure", ["claude-code", "api"], ["pagerduty", "alertmanager"]),
    "log-analyzer": ("log-analyzer", "Log Analyzer", "Analyze application and infrastructure logs — pattern detection, error clustering, and anomaly identification.", "DevOps & Infrastructure", ["claude.ai", "claude-code", "api"], ["elasticsearch", "loki"]),
    "helm-chart-builder": ("helm-chart-builder", "Helm Chart Builder", "Create Helm charts — templates, values, helpers, hooks, tests, and OCI chart publishing.", "DevOps & Infrastructure", ["claude-code", "api"], ["helm", "kubernetes"]),
    "threat-modeler": ("threat-modeler", "Threat Modeler", "Perform threat modeling — STRIDE, attack trees, data flow diagrams, and mitigation recommendations.", "Security", ["claude.ai", "claude-code", "api"], []),
    "pentest-helper": ("pentest-helper", "Pentest Helper", "Assist authorized penetration testing — recon methodology, vulnerability identification, and report writing.", "Security", ["claude.ai", "claude-code", "api"], []),
    "vuln-scanner": ("vuln-scanner", "Vulnerability Scanner", "Identify security vulnerabilities in code and configurations — CVE lookup, SAST findings, and remediation guides.", "Security", ["claude.ai", "claude-code", "api"], []),
    "security-policy": ("security-policy", "Security Policy", "Write information security policies — acceptable-use, incident response, data classification, and access control.", "Security", ["claude.ai", "api"], []),
    "compliance-checker": ("compliance-checker", "Compliance Checker", "Check compliance with standards — ISO 27001, SOC 2, PCI-DSS, HIPAA, and NIST frameworks.", "Security", ["claude.ai", "api"], []),
    "gdpr-helper": ("gdpr-helper", "GDPR Helper", "Navigate GDPR compliance — data mapping, DPIAs, consent flows, breach notification templates, and privacy policies.", "Security", ["claude.ai", "api"], []),
    "secret-scanner": ("secret-scanner", "Secret Scanner", "Detect hardcoded secrets and credentials in codebases — API keys, tokens, passwords, and remediation steps.", "Security", ["claude-code", "api"], []),
    "dependency-auditor": ("dependency-auditor", "Dependency Auditor", "Audit project dependencies — outdated packages, known CVEs, license conflicts, and upgrade recommendations.", "Security", ["claude-code", "api"], []),
    "owasp-checker": ("owasp-checker", "OWASP Checker", "Check for OWASP Top 10 vulnerabilities — injection, broken auth, XSS, insecure deserialization, and misconfiguration.", "Security", ["claude.ai", "claude-code", "api"], []),
    "soc2-helper": ("soc2-helper", "SOC 2 Helper", "Prepare for SOC 2 audits — control mapping, evidence collection, gap analysis, and audit narrative writing.", "Security", ["claude.ai", "api"], []),
    "video-script": ("video-script", "Video Script", "Write compelling video scripts — YouTube tutorials, explainers, ads, and documentary-style narratives with B-roll notes.", "Media & Content", ["claude.ai", "api"], []),
    "podcast-outline": ("podcast-outline", "Podcast Outline", "Plan podcast episodes — show structure, interview questions, segment timing, and show notes.", "Media & Content", ["claude.ai", "api"], []),
    "youtube-optimizer": ("youtube-optimizer", "YouTube Optimizer", "Optimize YouTube content — titles, descriptions, tags, thumbnails, chapters, and end screen strategies.", "Media & Content", ["claude.ai", "api"], []),
    "seo-optimizer": ("seo-optimizer", "SEO Optimizer", "Optimize content for search — keyword research, on-page SEO, meta tags, structured data, and content briefs.", "Media & Content", ["claude.ai", "api"], []),
    "content-calendar": ("content-calendar", "Content Calendar", "Plan content calendars — themes, publishing schedules, platform mix, repurposing strategies, and campaign alignment.", "Media & Content", ["claude.ai", "api"], []),
    "keyword-researcher": ("keyword-researcher", "Keyword Researcher", "Research keywords — intent mapping, competition analysis, long-tail opportunities, and cluster groupings.", "Media & Content", ["claude.ai", "api"], []),
    "midjourney-prompter": ("midjourney-prompter", "Midjourney Prompter", "Engineer Midjourney prompts — style references, aspect ratios, negative prompts, and v6 parameter tuning.", "Media & Content", ["claude.ai", "api"], []),
    "stable-diffusion-helper": ("stable-diffusion-helper", "Stable Diffusion Helper", "Craft Stable Diffusion prompts — SDXL, LoRA triggers, ControlNet hints, and ComfyUI workflow design.", "Media & Content", ["claude.ai", "api"], []),
    "image-captioner": ("image-captioner", "Image Captioner", "Generate alt text, captions, and metadata for images — accessibility compliance, social media, and SEO.", "Media & Content", ["claude.ai", "api"], []),
    "thumbnail-designer": ("thumbnail-designer", "Thumbnail Designer", "Design click-worthy thumbnails — layout compositions, text overlays, color psychology, and A/B test variants.", "Media & Content", ["claude.ai", "api"], []),
    "skill-creator": ("skill-creator", "Skill Creator", "Build new Claude skills from scratch — SKILL.md authoring, instruction design, example writing, and testing.", "Integrations & Automation", ["claude.ai", "claude-code", "api"], []),
    "slack-bot-builder": ("slack-bot-builder", "Slack Bot Builder", "Build Slack bots and apps — Bolt framework, slash commands, modals, Block Kit UI, and event subscriptions.", "Integrations & Automation", ["claude-code", "api"], ["typescript", "bolt"]),
    "discord-bot": ("discord-bot", "Discord Bot", "Create Discord bots — slash commands, embeds, voice, roles, threads, and Discord.js/Pycord implementations.", "Integrations & Automation", ["claude-code", "api"], ["typescript", "discord.js"]),
    "teams-integration": ("teams-integration", "Teams Integration", "Build Microsoft Teams apps — bots, message extensions, tabs, adaptive cards, and Graph API integration.", "Integrations & Automation", ["claude-code", "api"], ["typescript", "botframework"]),
    "github-integration": ("github-integration", "GitHub Integration", "Integrate with GitHub — Actions, Apps, webhooks, Octokit, and repository automation workflows.", "Integrations & Automation", ["claude-code", "api"], ["typescript", "octokit"]),
    "jira-helper": ("jira-helper", "Jira Helper", "Automate Jira — issue creation, sprint management, JQL queries, and project reporting via REST API.", "Integrations & Automation", ["claude.ai", "claude-code", "api"], []),
    "notion-integration": ("notion-integration", "Notion Integration", "Integrate with Notion — database queries, page creation, property updates, and content sync.", "Integrations & Automation", ["claude-code", "api"], ["typescript", "notion-sdk"]),
    "zapier-workflow": ("zapier-workflow", "Zapier Workflow", "Design Zapier automations — triggers, actions, filters, formatters, and multi-step Zap architectures.", "Integrations & Automation", ["claude.ai", "api"], []),
    "n8n-workflow": ("n8n-workflow", "n8n Workflow", "Build n8n automation workflows — nodes, expressions, error handling, and self-hosted deployment.", "Integrations & Automation", ["claude.ai", "claude-code", "api"], []),
    "make-scenario": ("make-scenario", "Make Scenario", "Create Make (Integromat) scenarios — modules, routers, aggregators, and error handlers.", "Integrations & Automation", ["claude.ai", "api"], []),
    "webhook-builder": ("webhook-builder", "Webhook Builder", "Build webhook handlers — payload validation, signature verification, retry logic, and event routing.", "Integrations & Automation", ["claude-code", "api"], ["python", "node"]),
    "stripe-integration": ("stripe-integration", "Stripe Integration", "Integrate Stripe payments — Checkout, Payment Intents, subscriptions, webhooks, and billing portal.", "Integrations & Automation", ["claude-code", "api"], ["typescript", "stripe"]),
    "twilio-helper": ("twilio-helper", "Twilio Helper", "Build Twilio communications — SMS, voice calls, WhatsApp, video, and Verify for 2FA.", "Integrations & Automation", ["claude-code", "api"], ["python", "typescript", "twilio"]),
}

count = 0
for slug, (name_val, display, desc, category, platforms, deps) in SKILLS.items():
    path = os.path.join(BASE, slug, "SKILL.md")
    platforms_str = ", ".join(platforms)
    deps_str = ", ".join(deps) if deps else "none"
    content = f"""---
name: {name_val}
display_name: {display}
description: {desc}
category: {category}
platforms: [{platforms_str}]
version: 1.0.0
author: Claude Code
tags: [{slug}]
---

# {display}

## Overview

{desc}

## When to Use This Skill

Use **{display}** when you need to:

- Work with {display.lower()} tasks in your project or workflow
- Automate {display.lower()} operations at scale
- Generate production-quality {display.lower()} output quickly

## Instructions

When this skill is active, Claude will:

1. Understand the full context of your {display.lower()} request
2. Apply best practices and conventions for {category}
3. Produce clean, well-structured, production-ready output
4. Explain key decisions and offer alternatives where relevant

## Examples

### Example 1 — Basic Usage

**User:** Help me get started with {display.lower()}.

**Claude:** I'll walk you through the essential steps for {display.lower()} in your context...

### Example 2 — Advanced Usage

**User:** I need a production-ready {display.lower()} setup with full error handling.

**Claude:** Here's a complete, production-hardened {display.lower()} implementation...

## Guidelines

- Always validate inputs before processing
- Follow the conventions of the target platform or language
- Prefer explicit over implicit — clarity beats cleverness
- Include comments for non-obvious logic
- Suggest tests or validation steps where appropriate

## Dependencies

Required: {deps_str}

## Platforms

Available on: {platforms_str}

---

*Part of the [claude-skills](https://github.com/inbharatai/claude-skills) collection — 183+ skills for Claude.*
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    count += 1

print(f"Written {count} SKILL.md files")
