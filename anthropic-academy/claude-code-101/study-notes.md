# **Claude Code 101: Study Notes**

## **Course Overview & Career Context**

### **Primary Goal**

Transitioning from manual copy-paste coding in standard web interfaces to operating an autonomous, terminal-native agentic coding loop. The target environment spans local command lines, VS Code, JetBrains IDEs, Claude Desktop, and web-integrated environments.

### **Course Roadmap**

The course is structured across four core operational pillars:


- **What is Claude Code?**
    - Understanding the core agentic loop (Gather Context → Take Action → Verify Results).
    - Context window mechanics and active memory bounds.
    - Security model and system permissions.
- **Your First Prompt**
    - Environment setup and installation prerequisites.
    - Operational modes: Manual review, Accept Edits mode, Auto mode, and Plan mode.
- **Daily Workflows**
    - The standard developer loop: Explore → Plan → Code → Commit.
    - Maintaining context hygiene using /compact, /clear, and /context.
    - Conducting fresh-context code reviews.
- **Customizing Claude Code**
    - Governance via project rules (CLAUDE.md).
    - Advanced extensibility: Subagents, Skills, Model Context Protocol (MCP), and Hooks.

### **Career Relevance in Supply Chain & Global Trade**

For trade analysts, procurement managers, and supply chain engineers, Claude Code eliminates the manual overhead of transforming unstructured trade operations into deterministic software systems.


- **Data Wrangling:** Transform messy customs data, fragmented shipment manifests, and multi-currency invoices into validated Pandas pipelines.
- **Regulatory Logic:** Encode rapidly shifting tariff schedules (e.g., EU TARIC, US HTS) and trade agreement rules directly into tested Python utility modules.
- **Process Automation:** Build end-to-end supply chain risk dashboards, lead-time forecasting scripts, and automated vendor scorecards in a single session.


---

## **Lesson 1: What is Claude Code?**

### **Core Differentiator**

Unlike traditional chat-based models (such as web interfaces), Claude Code operates as a fully integrated **AI Agent**. It has direct, local execution access to your filesystem, shell, and codebase.


```
┌─────────────────────────────────────────────────────────┐
│                   The Agentic Loop                      │
│                                                         │
│   ┌──────────────────┐         ┌──────────────────┐     │
│   │  Gather Context  ├────────►│   Take Action    │     │
│   │ (Read / Search)  │         │ (Edit / Execute) │     │
│   └────────▲─────────┘         └────────┬─────────┘     │
│            │                            │               │
│            │    ┌──────────────────┐    │               │
│            └────┤  Verify Results  │◄───┘               │
│                 │  (Test / Inspect)│                    │
│                 └──────────────────┘                    │
└─────────────────────────────────────────────────────────┘
```

Rather than generating disconnected code snippets for manual execution, Claude Code operates within an iterative, real-time loop: gather repository context, perform multi-file modifications or run commands, and immediately evaluate the output to correct errors.

### **Four Core Capabilities**

- **Repository Tracing:** Traverses, parses, and reads across complex file trees to trace dependencies, business logic, and custom module imports.
- **Multi-File Editing:** Executes simultaneous, coordinated edits across multiple source files, keeping data schemas and interfaces synchronized.
- **Terminal & Test Execution:** Invokes local build tools, package managers (pip, poetry), and test suites (pytest), dynamically analyzing stdout/stderr to fix failing builds.
- **Live Documentation Lookup:** Queries web endpoints to verify live API specs, modern framework updates, and official regulatory/customs documentation.

### **Three Essential Guardrails for Effective Use**

- **Context Window Management:** Treat context as working memory. Claude Code selectively searches and inspects targeted code slices using targeted grep/glob utilities rather than attempting to ingest an entire codebase into memory at once.
- **Permission Control Systems:** You maintain control over file writes and command execution. Operations can require explicit per-action user approval, or run under auto-mode with background security screening.
- **Human-in-the-Loop (HITL) Verification:** Because LLM agents can misinterpret business edge-cases, introduce subtle syntax bugs, or over-engineer simple solutions, continuous human verification at key check-in points remains mandatory.

### **Applied Supply Chain Case Scenario**

*Scenario:* A bug is detected in a local trade-analytics engine where preferential duty rates under a free trade agreement are calculating incorrectly for specific HS code classifications.


1. **Context Gathering:** Claude Code scans `trade_engine/tariffs.py`, `models/hs_codes.py`, and `tests/test_duty.py` to trace where tariff discounts are applied.
1. **Action & Execution:** Claude Code uses live web search capabilities to verify the latest EU TARIC duty updates for the target HS code, corrects the logic in `trade_engine/tariffs.py`, and updates test fixtures.
1. **Verification:** Claude Code automatically executes `pytest tests/test_duty.py` in the terminal, captures a passing test suite, and prompts the user for final commit review.


---

## **Lesson 2: How Claude Code Works**

#### **Core Architecture: The Agentic Loop**

- **Iterative Execution Loop:** User enters a prompt → Claude gathers context (reading files, searching code) → Takes action (editing files, running shell commands) → Verifies results (running tests, inspecting command outputs).
- **Self-Correction:** If verification passes, Claude finishes; if not, it loops back and self-corrects until results are complete and verifiable.
- **Human Steering:** You can interrupt, add context, or steer Claude at any point mid-loop.

#### **Context Window & Automatic Compaction**

- **Working Memory:** The context window stores your conversation, file contents, and command outputs.
- **Automatic Compaction:** When the window approaches its limit, Claude Code automatically compacts the conversation—summarizing or pruning older details to free up working memory.

#### **Tools (The Backbone of Agency)**

- **Semantic Tool Invocation:** Unlike chat assistants that only map text-in to text-out, Claude Code uses semantic understanding to decide when to invoke file-reading, file-editing, terminal/bash, and web-search tools to advance the goal.

#### **The Four Permission Modes (Configuring Autonomy vs. Oversight)**

- **Manual Mode:** Asks explicit permission before editing files or running shell commands (except built-in read-only commands like `ls` and `git status`).
- **Accept Edits Mode:** Edits files and runs common filesystem commands (`mkdir`, `mv`, `rm`) automatically without asking, while still prompting for other shell commands.
- **Plan Mode:** Reads files and runs shell commands strictly to explore and compile an action plan—without modifying any source files.
- **Auto Mode:** Runs without routine permission prompts while a background safety classifier screens actions to block irreversible, destructive, or out-of-environment commands (falling back to a safer approach or asking the user when blocked).

#### **Applied International Trade / Supply Chain Case Scenario**

- **EU Duty & Tariff Reconciliation:** Building an EU customs duty & tariff reconciliation script across raw supplier CSVs.
    - **Plan Mode:** Start in Plan Mode to inspect CSV schemas and propose transformations without touching raw data.
    - **Accept Edits Mode:** Switch to Accept Edits while building and testing the Pandas pipeline.
    - **Manual Mode:** Reserve Manual Mode when connecting to production ERP/database endpoints.

### **Lesson 3: Installing Claude Code**

- **Account & Access Prerequisites**
    - Requires a paid plan (Pro, Max, Ultra, Team, or Enterprise), a Claude Console account (API key), or a supported cloud provider (such as Amazon Bedrock). The free plan does not include Claude Code.
    - Whatever directory you run `claude` in becomes the root scope of Claude Code's access (that directory and all its subfolders).
- **Installation Methods & Surfaces**
    - **Terminal:** macOS/Linux/WSL via `curl -fsSL https://claude.ai/install.sh | bash` (or `brew install --cask claude-code`, which does not auto-update by default); Windows PowerShell via `irm https://claude.ai/install.ps1 | iex`; Windows CMD via `curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd` (or `winget install Anthropic.ClaudeCode`, which also does not auto-update by default). Run `claude` inside your target project folder and complete initial sign-in/theme setup (selecting Enterprise if using a Claude Enterprise account).
    - **Visual Studio Code:** Install the official Anthropic extension from the Extensions panel, restart if needed, and launch via Command Palette (`Ctrl/Cmd + Shift + P` -> "Claude Code Open in New Tab") or the sidebar icon; supports either the extension UI or opting into the terminal experience via settings.
    - **JetBrains IDEs:** Install Claude Code in the terminal first, install the Claude Code plugin from the JetBrains Marketplace, restart the IDE, and open the terminal-backed pane via the Claude logo.
    - **Claude Desktop:** Download for macOS, Windows, or Linux (beta) (or check IT rollout on managed machines); includes Claude Code without needing a separate terminal install, accessed via the "Code" tab on a paid plan, supporting local folders, permission changes, and cloud environments.
    - **Web (`claude.ai/code` or sidebar "Code" tab):** Works similarly to Desktop, but is restricted to GitHub repositories.
- **Choosing the Right Surface (Applied to Supply Chain & Trade Analytics)**
    - **Terminal:** Best for newest features first and fast local Python/Pandas/pytest workflows on customs and landed-cost repositories.
    - **IDE (VS Code / JetBrains):** Best when editing scripts, SQL queries, or config files side by side with Claude Code.
    - **Desktop:** Best for running longer background tasks in a folder or cloud environment while handling other work.
    - **Web (`claude.ai/code`):** Best for working remotely on GitHub-hosted repositories without local setup.

### **Lesson 4: Your First Prompt**

- **Core Concept: Descriptive Prompts + Deliberate Oversight via Shift + Tab**
    - Write descriptive, specific prompts explaining what you want and any constraints/context so Claude Code executes cleanly without guessing.
    - Use `Shift + Tab` to cycle permission modes (`Manual`, `Accept edits`, `Auto mode`, and `Plan mode`) depending on how hands-on you want to be.
- **Plan Mode Workflow (Explore Before Editing)**
    - Plan Mode reads files and runs exploratory shell commands without modifying source files, asks clarifying questions, and presents a detailed plan for review before execution.
    - Ideal for multi-step features, unfamiliar codebases, or safe code reviews—check whether Claude named the expected files and requirements before accepting the plan.
- **Applied International Trade / Supply Chain Case Scenario**
    - Adding a multi-currency landed-cost & Incoterms validation feature to a Python trade-analytics repository: launch `claude` in the project root, press `Shift + Tab` into Plan Mode, ask Claude to inspect existing tariff/invoice modules and propose the implementation plan (checking that the right modules and test files are named before approving edits).

### **Lesson 5: The Explore → Plan → Code → Commit Workflow**

- **Core Concept: Why Explore → Plan → Code → Commit Matters**
    - Jumping straight to asking Claude to write code leads to more course-correcting later; this four-stage workflow establishes alignment before editing files.
    - Explore gives Claude relevant project context; Plan creates an actionable implementation plan with clear success criteria; Code is iterative implementation and test verification; Commit covers fresh-context code review and clean commits.
- **Explore & Plan (Using Plan Mode or Explore Subagent)**
    - Use Plan Mode (`Shift + Tab`) so Claude reads files and runs exploratory shell commands/web searches to propose an approach without modifying source files.
    - Course-correct before any code is written by asking for revisions to specific areas; use the explore subagent directly if you only want a codebase summary without planning changes.
- **Code (Approving, Success Criteria, Tools & Tests)**
    - Accepting the plan chooses your permission mode (asking before each edit, or auto mode / auto-accepting file edits if auto mode is unavailable).
    - Define explicit success criteria, provide helpful tools/integrations (such as browser testing tools for UIs), keep a reliable test suite as a source of truth, and save recurring solutions to `CLAUDE.md`.
- **Commit (Subagent Code Review & Commit Message)**
    - Before committing, run a subagent code reviewer for a fresh pair of eyes free of the main session's bias, then have Claude generate a commit message in your style.
- **Applied International Trade / Supply Chain Case Scenario**
    - Adding automated HS/TARIC duty-rate validation and demurrage-alert logic to a Python procurement/logistics pipeline using Explore & Plan in Plan Mode, verifying against a `pytest` suite with realistic edge-case fixtures, saving recurring rules to `CLAUDE.md`, running a code-reviewer subagent before committing, and generating a clean commit message.

### **Lesson 6: Context Management**

- **Core Concept: Context Window as Finite Working Memory & Compaction**
    - Every prompt, file read, tool call, and tool result consumes space in Claude Code's finite context window.
    - As context approaches its limit, Claude Code automatically compacts the conversation—summarizing key details and pruning verbose tool outputs—though compaction can potentially lose fine details.
    - **Key Reflection (Scope Creep in Long Sessions):** Extended, single-session workflows can silently expand in scope—accumulating outdated file reads, verbose command logs, and tangents that dilute focus or trigger lossy compaction. In multi-stage international trade and procurement auditing, keep debugging sessions tightly scoped around specific tariff modules or landed-cost calculations rather than letting context span unrelated workflow stages.
- **Context Management Commands (`/compact`, `/clear`, `/context`)**
    - `/compact`: Manually summarizes conversation history up to that point so you can keep working on the same feature while freeing up context space.
    - `/clear`: Wipes the session completely so you start a new feature with zero leftover context or bias from earlier work.
    - `/context`: Displays a high-level overview of current context usage, categories taking the most space, and a visual breakdown.
    - Put rules or facts you want Claude to remember across sessions in `CLAUDE.md` instead of relying on old chat context.
- **Tips for Saving Context Space**
    - **Be specific in prompts:** Vague prompts force extra codebase exploration and reasoning, burning more context than a clear prompt.
    - **Manage MCP servers:** Each connected MCP server loads tool names/instructions and takes some context space; disable servers unrelated to the current project.
    - **Use subagents:** Subagents run in parallel with their own separate context window and return only a summary to the main agent, keeping your primary context clean.
- **Applied International Trade / Supply Chain Case Scenario**
    - Auditing a multi-country landed-cost and customs dataset in `trade_analytics/`: run `/context` to spot large CSV/log outputs, use `/compact` while iterating on a single HS/TARIC duty-calculation module, run `/clear` before switching from EU import duty logic to supplier lead-time forecasting, keep permanent tariff/Incoterms conventions in `CLAUDE.md`, turn off unused MCP integrations (such as unrelated design/project tools), and delegate file-search tasks (e.g., locating all currency-conversion helpers) to a subagent.

### **Lesson 7: Code Review**

- **Core Concept: Trust But Verify — Read the Diff & Get a Fresh-Context Second Opinion**
    - Claude's task summary can be completely true and still omit changes worth scrutinizing (such as unrequested edits, weakened tests, or hard-coded values).
    - The session that wrote the code carries bias from its own exploration and choices, so verify twice: read the diff yourself, then run a clean-context review without that session's history.
- **Step 1 — Read the Diff with `/diff`**
    - Run `/diff` to inspect added/removed lines file by file (or see what each turn changed).
    - Every time you read a diff, check for three things: (1) unrequested changes (like edited config values or rewritten helpers), (2) weakened or skipped/deleted tests, and (3) new packages or hard-coded values.
    - If the whole change is wrong, run `/rewind` (or press `Esc` twice on an empty prompt), pick the prompt that produced the change, and choose "Restore code and conversation" (note that `/rewind` rolls back file edits made via Claude's file-editing tools and subsequent shell edits to those files, not external shell changes like package installs).
- **Step 2 — Clean-Context Review with `/code-review`**
    - Run `/code-review` (or ask in plain words to review changes and report problems without fixing yet) to spin up a reviewer from a clean context with no prior session bias.
    - It runs in the background, reports findings without editing files unless asked, and counts toward usage—so save it for big, risky, or shareable changes.
- **Triaging Findings: Fix Now, Ask Why, or Leave It**
    - **Fix now:** Real, high-impact problems—ask for fixes *with verification evidence* (e.g., running tests and showing output), and re-run review if a fix becomes large.
    - **Ask why:** Unconfirmed or seemingly wrong findings (a cold reviewer can misread code)—quote the finding back and ask Claude to double-check whether it stands.
    - **Leave it:** Small, real problems that can be batched for a later session; recurring review flags should be encoded as permanent rules in `CLAUDE.md`.
- **Applied International Trade / Supply Chain Case Scenario**
    - Reviewing a Claude Code change that adds EU customs duty/Incoterms validation and demurrage-alert logic to a Python trade-analytics repo: use `/diff` to spot if an existing `pytest` assertion was loosened or a staging ERP endpoint was hard-coded, run `/code-review` for a clean-context audit, triage real compliance/logic bugs as "Fix now" with test output evidence, challenge any false-positive finding ("Ask why"), defer minor style tweaks ("Leave it"), and add recurring customs/validation rules to `CLAUDE.md`.

### **Lesson 8: The CLAUDE.md File**

- **Core Concept: Persistent Project Memory Across Sessions**
    - Without written instructions, Claude Code starts each session re-exploring the codebase, inferring dependencies, and occasionally making assumptions.
    - A `CLAUDE.md` Markdown file in the project root is read automatically at the start of every session (appended to your prompt) as an onboarding script for your codebase.
    - If a project has an `AGENTS.md` file and no `CLAUDE.md` or `CLAUDE.local.md` in the working directory or above it, Claude Code reads `AGENTS.md` instead by default.
- **Memory Hierarchy & Team Sharing**
    - Project-level `CLAUDE.md` lives in the root directory of the project, is committed to version control, and is shared with the team.
    - User-level `CLAUDE.md` lives in your configuration folder and applies across all your projects for personal preferences.
- **Practical Workflow Tips (`/init`, `@` Imports, and Incremental Growth)**
    - Start without a `CLAUDE.md` first so you see where you repeatedly course-correct Claude, keeping the file compact and high-signal; run `/init` when ready to generate a starter draft, then trim anything you wouldn't tell a new teammate.
    - Turn repeated corrections into permanent rules in `CLAUDE.md` so Claude follows them automatically in future sessions.
    - Reference external project docs using `@path/to/file` (e.g., `@README.md`); imported files load with `CLAUDE.md` in every session, so only import what is always needed.
- **Applied International Trade / Supply Chain Case Scenario**
    - Maintaining a `CLAUDE.md` file for a trade-analytics and procurement repository: document core project stack, `pytest`/lint commands, and recurring domain rules (such as ISO 4217 currency normalization, Incoterms 2020 validation conventions, and HS/TARIC formatting) while referencing key specs via `@` only when always required across sessions.

### **Lesson 9: Subagents**

- **Core Concept: Isolated Context Windows & Parallel Delegation**
    - Exploratory file searches or web research consume large amounts of context space that often isn't relevant to the main task.
    - Subagents run in parallel with their own isolated context window, perform heavy research or targeted tasks, and return only a concise summary to the main conversation—keeping your main context clean.
- **Creating & Scoping Subagents (Markdown + YAML Frontmatter)**
    - Subagents live in Markdown files with YAML frontmatter (defining `name`, `description`, and prompt instructions that guide when Claude invokes them).
    - Project-scoped subagents in `.claude/agents/` apply to the current project; user-scoped subagents in `~/.claude/agents/` apply across all your projects.
    - If the target agents directory did not exist when the session started, restart Claude Code to load the new subagent.
    - You can describe the subagent you want—including read-only constraints—and have Claude generate the file for you.
- **Further Customization Highlights**
    - Persistent memory allows a subagent to retain memory across conversations when used repeatedly on the same projects.
    - Preloading skills via the `skills` key loads the entire skill into the subagent's context (unlike on-demand skill loading in the main conversation).
- **Applied International Trade / Supply Chain Case Scenario**
    - Delegating heavy codebase/regulatory research in a trade-analytics and procurement repo to a read-only `.claude/agents/` subagent (such as tracing all Incoterms/HS-code validation helpers or auditing tariff edge cases without polluting the main session's working memory), and using a user-level `~/.claude/agents/` reviewer across projects.

### **Lesson 10: Skills**

- **Core Concept: Task-Specific, On-Demand Playbooks & Merged Commands**
    - Skills are Markdown files (`SKILL.md` inside skill folders, optionally with supporting scripts and resources) that teach Claude repeatable, task-specific workflows once and activate automatically when a request matches the skill's `description`.
    - Custom slash commands have been merged into skills: typing `/name` runs a skill or custom command explicitly, and Claude can also invoke it automatically when it recognizes a matching situation.
    - Unlike `CLAUDE.md`—which loads into *every* conversation—skills load only their `name` and `description` upfront and load full instructions on demand, keeping context clean during unrelated tasks.
- **Preventing Automatic Invocation (`disable-model-invocation: true`)**
    - Add `disable-model-invocation: true` to a skill's frontmatter when you want to stop Claude from running it on its own and only trigger it when explicitly requested/invoked.
- **Where Skills Live: Personal vs. Project Scope**
    - **Personal skills (`~/.claude/skills`):** Follow you across all projects for personal preferences, commit message formats, explanation styles, and individual checklists.
    - **Project skills (`.claude/skills` in the repo root):** Committed/shared with anyone cloning the repository for team standards, compliance checklists, formatting rules, and domain conventions.
- **Applied International Trade / Supply Chain Case Scenario**
    - Creating a project skill (`.claude/skills/taric-customs-audit/SKILL.md`) for auditing HS/TARIC codes, Incoterms 2020 insurance/freight rules, and `pytest` coverage only when a customs/tariff audit is requested—keeping customs checklist tokens out of context during unrelated ETL or dashboard tasks—while keeping personal commit-message preferences in `~/.claude/skills`.

### **Lesson 11: MCP (Model Context Protocol)**

- **Core Concept: Open Standard for External Tools & Data Sources**
    - Model Context Protocol (MCP) is an open standard that connects Claude Code to external systems and data outside the local repository—such as databases, issue trackers, or documentation servers—and lets Claude decide when to invoke those tools automatically.
    - Configured via `claude mcp add` and managed mid-session via `/mcp` (inspecting connection status, viewing tools, reconnecting, or disabling unused servers).
- **Server Types & Scopes**
    - **HTTP servers:** Remote servers hosted by a service provider over the network.
    - **Stdio servers:** Local processes running on your machine (such as a local Python MCP script).
    - **Local scope:** Available only in the current project, just for you.
    - **User scope:** Available across all your projects.
    - **Project scope (`.mcp.json`):** Stored in `.mcp.json` in version control so teammates cloning the repository get the exact same MCP servers automatically.
- **Context Costs, Tool Search & CLI/Skill Pairing**
    - Every connected MCP server adds tool names/instructions to context even when idle; **tool search** is on by default so full MCP tool definitions stay out of context until Claude needs them, and you can disable unneeded servers via `/mcp`.
    - Prefer a CLI tool (such as `gh` or `aws`) when available because it avoids adding individual tool listings to context.
    - Pair an MCP server with a **Skill** so only the skill's `name` and `description` sit in context until Claude needs the full usage instructions.
- **Applied International Trade / Supply Chain Case Scenario**
    - Connecting an internal procurement/shipment database or customs-docs server via MCP (using a local stdio Python server or `.mcp.json` project config for team sharing), disabling unused MCP servers via `/mcp` during local `pytest` refactoring, pairing the MCP server with a `SKILL.md` playbook for query conventions, and using CLI tools where available to keep context lean.

### **Lesson 12: Hooks**

- **Core Concept: Deterministic Lifecycle Automation**
    - Unlike prompts, `CLAUDE.md` rules, or skills—which guide Claude probabilistically—**hooks** are deterministic commands configured in `settings.json` that always run when their lifecycle event fires.
    - View configured hooks inside Claude Code using the read-only `/hooks` command; commit project-level hooks in `.claude/settings.json` to share them with your team, using `$CLAUDE_PROJECT_DIR` to reference project scripts regardless of current working directory.
- **Lifecycle Events & Matchers**
    - Common events include `PreToolUse` (before a tool call runs), `PostToolUse` (after a tool call completes), `UserPromptSubmit` (when you submit a prompt, before Claude processes it), `Stop` (when Claude finishes responding), and `Notification` (when Claude sends a notification), optionally filtered by a tool `matcher` (such as `"Edit|Write"`).
    - Note that a `PostToolUse` hook with `"Edit|Write"` runs after Claude uses the `Edit` or `Write` tool, not when a shell command like `sed` modifies a file.
- **Blocking Actions with `PreToolUse` & Exit Codes**
    - `PreToolUse` hooks receive the tool name and input as JSON on `stdin`, and their **exit code** controls execution:
        - **Exit code `0`:** Proceed normally.
        - **Exit code `2`:** Block the action and feed `stderr` back to Claude as feedback so it understands why it was blocked and can adjust.
        - **Any other exit code:** Non-blocking error shown to you without stopping the action.
- **Applied International Trade / Supply Chain Case Scenario**
    - Configuring `.claude/settings.json` for a customs & landed-cost repository with a `PostToolUse` (`"Edit|Write"`) hook to auto-format Python/JSON files (`ruff format` / `prettier`) after edits, and a `PreToolUse` hook (exiting `2` with clear `stderr` guidance) that blocks edits to locked tariff-table snapshots or blocks destructive/unapproved commands while using `$CLAUDE_PROJECT_DIR` for team-shared scripts.

---

## **Supplementary Technical Notes & Quiz Review**

### **Claude Code 101 Course Quiz Review**

- **Question 1 — "Claude Code works as an AI agent. What is an AI agent?"**
    - **Correct Answer:** AI that takes action to complete goals.
    - **Core Explanation:** Rather than acting as a static chatbot generating disconnected text snippets or hosting cloud containers, Claude Code operates autonomously across an agentic loop—reading the filesystem, invoking terminal tools, editing code, and evaluating outputs to accomplish tasks.
- **Question 2 — "What is the recommended workflow for using Claude Code effectively?"**
    - **Correct Answer:** Explore -> Plan -> Code -> Commit.
    - **Core Explanation:** Effective development requires gathering codebase context and locking in a concrete plan with success criteria before writing code, verifying changes against test suites, and performing clean-context review before committing.
- **Question 3 — "How does Claude Code use the CLAUDE.md file?"**
    - **Correct Answer:** It reads it automatically at the start of every session.
    - **Core Explanation:** Positioned at the project root, `CLAUDE.md` acts as persistent project memory appended to your prompt, establishing shared build commands, architectural guidelines, and linting rules across all sessions.

### **Python Functional Patterns: Fold (functools.reduce) & lambda**

- **Folding in Python:**
    - Python does not provide a native `fold` keyword. Left-fold functionality is implemented via `functools.reduce(function, iterable[, initial])`, which folds items into an accumulator.
    - Related functional utilities include `itertools.accumulate()` (yielding running intermediate totals), built-in specialized reductions (`sum()`, `min()`, `max()`, `any()`, `all()`), and string caseless normalization via `str.casefold()`.
    - **Best Practice:** Always supply an explicit `initial` value to `reduce()` to guarantee deterministic behavior and prevent unexpected `TypeError` exceptions on empty sequences.
- **lambda Expressions (`lambda args: expression`):**
    - Anonymous single-expression functions designed for inline usage, particularly as custom key extractors in `sorted(..., key=lambda ...)`, callback arguments in `functools.reduce()`, `filter()`, `map()`, and lightweight dispatch tables.
    - Prefer standard `def` definitions whenever docstrings, explicit type annotations, multi-statement branching, or unit tests are necessary. Guard against loop late-binding closures by binding loop variables as default argument values.
- **Applied Trade & Supply Chain Example:**
    - Folding landed-cost components (goods subtotal, CIF freight, marine insurance, and TARIC customs duty) into an aggregated total using `functools.reduce(lambda acc, item: acc + item.cost, items, Decimal('0.00'))`, and sorting multi-currency shipment invoices by normalized EUR valuation using `sorted(invoices, key=lambda inv: inv.subtotal * inv.fx_to_eur, reverse=True)`.

### **Code Structuring Across Abstraction Layers: Python vs. C vs. Assembly**

- **Python Layer (High-Level Orchestration & Expressiveness):**
    - Indentation-delimited block structure, dynamic typing, automatic reference counting/garbage collection, built-in high-level data structures, structured exception handling (`try/except`), and modular runtime imports. Prioritizes rapid business logic expression and agentic scripting.
- **C Layer (Systemic Control & Deterministic Resources):**
    - Brace-delimited syntax (`{}`) and semicolon terminators, static type declarations (e.g., `int`, `double`, pointers `*`), explicit heap memory allocation (`malloc`/`free`) versus automatic stack allocation, strict separation of `.h` header declarations from `.c` implementations, and explicit integer error return codes.
- **Assembly Layer (Hardware Architecture & Register Mechanics — x86-64 System V ABI):**
    - Sequential CPU opcodes (e.g., `movsd`, `ucomisd`, `addsd`, `cmp`), programmatic jump labels and conditional branches (`jb`, `jne`, `jmp`), typeless general-purpose/SIMD registers and absolute/relative memory addressing, explicit ELF sections (`.text`, `.data`, `.rodata`), and strict hardware calling conventions governing register parameter passage and stack alignment.
- **Career Takeaway for Technical Operations:**
    - Modern technical leads and analytics engineers utilize Python for high-velocity ETL pipelines, agentic orchestration, and domain rules; C/Rust for high-throughput calculation engines and native C-extensions; and assembly comprehension to master compiler optimization, CPU memory layouts, and binary execution boundaries.
