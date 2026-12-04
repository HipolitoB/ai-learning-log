Study Notes 4: Claude Platform 101

Architecture, API Primitives, and Trade Systems Automation

# Course Overview & Career Context

### Primary Engineering Objective

- Shift from human-in-the-loop browser interfaces and standalone interactive CLIs toward production-grade programmatic integrations.
- Embed Claude natively within backend services and enterprise pipelines using structured calls, deterministic tool integration, extended reasoning routines, Model Context Protocol (MCP), optimized context caching, and managed agent orchestration.

### Curricular Framework

The curriculum spans 13 lessons organized across five core capability areas, culminating in an evaluation quiz:


- **Foundation: What is the Claude Platform?** Exploring the core runtime, interacting via `messages.create`, and matching workloads across model families (including Haiku, Sonnet, Opus, and specialized variants).
- **Agent Core: Teaching Your Agent:** Architecting autonomous workflows, comparing custom evaluation-and-response loops with the official SDK Tool Runner, configuring structured tool calling, and activating extended thinking for non-trivial logic.
- **Expansion: Extending Your Agent:** Leveraging native capabilities (dynamic web search, containerized code execution, document fetching), deploying Model Context Protocol (MCP) servers, integrating external operational skills, and implementing long-tail context management.
- **Operational Scale: Managed Agents:** Identifying the inflection point between self-hosted agent loops and Anthropic-managed execution platforms, consuming streaming agent event logs, and implementing real-time human interventions.
- **Engineering Ecosystem: Building with Claude Code:** Accelerating development workflows, codebase migrations, and production maintenance using the Claude Code environment.

### Applied Career Relevance: Trade, Analytics & ERP Systems

Modern global trade architecture requires bridging unstructured documentation (e.g., bills of lading, customs declarations, supplier freight quotes) with strictly typed relational databases and enterprise resource planning systems (such as SAP S/4HANA, Oracle Cloud SCM, and Netsuite). Core automation opportunities developed across Python and TypeScript codebases include:


- **Customs Duty & Tariff Reconciliation:** Automated cross-matching of declared Harmonized System (HS) codes against customs receipts, detecting regional tariff divergences, and flagging valuation inaccuracies.
- **Landed-Cost Computation:** Extracting and synthesizing disparate line-item freight charges, terminal handling fees, marine insurance, and customs broker outlays into localized per-unit unit-cost figures.
- **Multi-Currency Invoice Auditing:** Parsing cross-border invoices across fluctuating FX rates, validating ISO 4217 currency specifications, and validating supplier line items against initial purchase orders.
- **Automated Procurement Execution:** Programmatically triggering purchase requisition workflows, cross-referencing vendor lead times, and parsing shipping notices directly into enterprise logistics queues.

## Lesson 1: What is the Claude Platform?

### Core Concept: Programmatic Infrastructure

The Claude Platform serves as the developer backend for deploying Claude models at scale within modern software architectures. It comprises:


- **REST API:** Standardized HTTP endpoints for stateless text generation, multimodal processing, and agent orchestration.
- **Idiomatic Client SDKs:** Production-ready packages for Python and TypeScript/JavaScript providing automatic type safety, retries, and streaming handlers.
- **Developer CLIs:** Command-line tooling for configuration, rapid prompt iteration, and deployment checks.
- **Claude Console:** Central administrative portal for API key lifecycle management, granular team workspaces, usage analytics, billing enforcement, playground prototyping, and managed agent telemetry.

### Architectural Model: Primitives, Infrastructure, Controls

- **Primitives (Building Blocks):** Core developer features executed via direct API operations.
    - Messages API for foundational input/output orchestration.
    - Deterministic JSON schema tool use and function calling.
    - Direct file attachments and native multimodal document processing.
    - Built-in dynamic tools: Web search, sandboxed code execution, and web fetch.
    - Standardized interoperability through Model Context Protocol (MCP) endpoints and packaged skills.
- **Infrastructure (Execution & Scaling Layer):** Backend systems that allow applications to transition from experimental prototypes to resilient high-throughput enterprise pipelines.
    - Managed agent orchestration engines and background tasks.
    - Resilience mechanisms including backoff strategies, idempotency keys, and asynchronous request queues.
    - Latency and cost-reduction systems like Prompt Caching.
    - Multi-turn context state management, vector retrieval integration, and persistent memory stores.
    - Deep observability hooks for tracing execution steps and end-to-end latency.
- **Controls (Governance & Quality Assurance):** Operational levers ensuring reliability, financial compliance, and data governance.
    - Comprehensive request inspection, token utilization trends, and execution logs.
    - Systematic automated evals for regression testing and continuous model validation.
    - Role-based access control (RBAC), environment isolation, and scoped API key permissions.
    - Hard spend caps, automated rate limiting, and cost-allocation tagging.

### Anatomy of `client.messages.create`

The primary method for invoking Claude programmatically requires configuring specific request parameters:


- `model`: Specifies the model target. Selecting a lightweight, optimized engine like `claude-haiku-4-5` prioritizes sub-second latency and minimal token consumption for high-volume structured operations.
- `max_tokens`: Enforces a hard limit on the total completion tokens generated. This parameter protects downstream parsers from runaway loops, prevents payload truncation issues, and caps per-request operational costs.
- `system`: The top-level system prompt. Defines operational boundaries, persona constraints, output format guarantees (such as strict JSON schema enforcement), validation rules, and domain-specific regulatory directives.
- `messages`: An array of conversational turns containing explicit `role` definitions (`user` or `assistant`) alongside structured `content` blocks. Upon execution, the developer unpacks output strings, tool calls, or reasoning artifacts directly from the `response.content` array.

### Implementation Scenario: Procurement & Customs Intake Helper

#### Operational Context

In international logistics, shipment clearing delays often stem from simple clerical discrepancies between commercial invoices, purchase orders, and bill-of-lading documents. A common automation pattern deploys a fast intake filter at the logistics boundary to validate incoming paperwork before committing data to an ERP system.

#### Pipeline Design

1. **Intake & Pre-Validation:** An incoming procurement notice or invoice extract is passed to an asynchronous Python intake worker.
1. **Execution via `client.messages.create`:**
    - **Target Model:** `claude-haiku-4-5` is selected for rapid execution and deterministic parsing.
    - **System Persona & Rules:** The system parameter enforces strict international trade checks, specifically verifying:
        - Compliance with Incoterms 2020 rules (e.g., verifying whether freight-forwarder charges match terms like FOB, DDP, or CIF).
        - Currency validity according to official ISO 4217 standard codes (e.g., rejecting ambiguous currency symbols like '$' in favor of USD, CAD, or AUD).
        - Structured issue extraction formatting (requiring a standard summary, error classification, and reference identifiers).
    - **Guardrails (`max_tokens`):** Constrained to a tight ceiling (e.g., 512 tokens) to force concise exception reporting and avoid verbose prose generation.
1. **Downstream Routing & Escalation:**
    - **Standard Case (Clean Data):** Direct database insertion into the procurement ERP via REST connector.
    - **Clerical Discrepancy:** The intake helper generates an automated discrepancy draft directly to the supplier's logistics contact citing the mismatched purchase order number and missing bill-of-lading fields.
    - **Complex Legal/Tariff Conflict:** If an HS code mismatch or valuation dispute is flagged, the intake pipeline bypasses standard automation and routes the raw payload to an extended reasoning model (`claude-sonnet-4-5` or `claude-opus-4-5`) with extended thinking enabled for in-depth customs litigation analysis.


## Lesson 2: Your First API Call

### Environment & Credential Security Setup

- **API Key Provisioning & Billing Verification:** Obtain an API key from `platform.claude.com` and verify active billing credits on the Console Billing page before executing requests.
- **Environment Secret Isolation:** Store `ANTHROPIC_API_KEY=...` inside `.env.local` and explicitly declare `.env.local` in `.gitignore` to prevent credential exposure in version control.
- **SDK Installation & Native Runtime:** Install the official client via `npm install @anthropic-ai/sdk`. Run TypeScript execution scripts natively using Node.js 24+ via `node --env-file=.env.local <file>.mts`, allowing the SDK to automatically ingest the `ANTHROPIC_API_KEY` environment variable.

### Anatomy of `client.messages.create` (TypeScript SDK)

- **Core Required Parameters:** Every call requires `model` (e.g., `"claude-sonnet-5"`), `max_tokens` (enforcing output completion ceilings and guarding against runaway loops), and `messages` (an array of structured conversational turns with `{ role: "user" | "assistant", content: ... }` objects).
- **System Instructions:** The optional top-level `system` parameter defines Claude's persona, business domain logic, strict formatting requirements, and operational boundaries.

### Parsing Structured Responses (`response.content`)

- **Polymorphic Content Blocks:** `response.content` returns an array of typed blocks rather than an unformatted text string, accommodating multimodal outputs including plain text, tool use calls, and extended thinking artifacts.
- **Defensive Type Discrimination:** Always iterate over the `response.content` array and guard check with `block.type === "text"` prior to accessing the generated `block.text` payload.

### From Standalone Script to Production Route Handler (Trade & Supply Chain Case Scenario)

- **Service Integration:** The identical `messages.create` pattern transfers directly into production backend route handlers or asynchronous workers that ingest incoming supplier shipment notices, freight-forwarder communications, or customs discrepancy logs from an enterprise queue or database.
- **Automated Insight Extraction & ERP Persistence:** Using a domain-scoped `system` prompt, the handler parses tariff inconsistencies, line-item variances, or freight delays, commits the structured analysis directly to the ERP/database record, and surfaces actionable alerts on the operations analyst dashboard.

## **Lesson 3: Choosing the Right Model**

### The Four Claude Model Tiers (via the `model` Parameter)

- **Claude Haiku:** Fastest and lowest cost; optimized for high-volume, low-complexity tasks such as classification, extraction, and routing.
- **Claude Sonnet:** Balanced sweet spot of intelligence, speed, and cost suitable for most daily production workloads.
- **Claude Opus:** Most capable of the three core model families, slowest and highest cost; reserved for deep reasoning, complex analysis, multi-step coding, and nuanced writing.
- **Claude Fable:** Tier above Opus in both capability and cost; reserved for the toughest challenges where maximum capability justifies the higher spend.
- **Note on `max_tokens` and Default Thinking:** Recent models think by default and thinking tokens count toward `max_tokens`, so set `max_tokens` high enough to leave room for both thinking and response text.

### Bottom-Up Evaluation Workflow (20–30 Real Examples)

- **Curate Eval Set:** Build a lightweight eval set of 20–30 representative examples from your actual workload and define what "good" output looks like.
- **Bottom-Up Testing:** Test from the bottom tier upward: run examples through Haiku first (if quality holds, ship it and save cost), step up to Sonnet if needed, and reach for Opus (or Fable) only when the task demands it.
- **Latency & Token Profiling:** Measure latency (`Date.now() - start`) and inspect `response.usage` (`input_tokens` and `output_tokens`, which determine billing) side by side across models.

### Multi-Model Routing in Production (Trade & Supply Chain Case Scenario)

Rather than hard-coding a single model for an entire application, route tasks by complexity inside the same pipeline:

- **Haiku:** Classify incoming customs/shipping documents (commercial invoice vs. packing list vs. bill of lading) and extract basic header fields.
- **Sonnet:** Draft routine supplier discrepancy follow-ups or standard landed-cost summaries.
- **Opus / Fable:** Handle complex multi-leg Incoterms 2020 valuation disputes, preferential rules-of-origin audits, or multi-jurisdiction tariff classification conflicts.

## **Lesson 4: The Agent Loop Explained**

### Core Concept: What an Agent Actually Is (Division of Responsibility)

- An agent runs both sides of the messaging loop autonomously without a human in the middle: observe -> decide -> act -> repeat until the task is complete.
- Clear division of ownership: your code owns the loop, tool execution, state persistence, and plumbing; Claude owns the reasoning and decides which tools to invoke next.

### Anatomy of the Hand-Built Python Agent Loop (`while True` + `stop_reason`)

- **Environment Setup:** Python 3.10+ with `anthropic` and `python-dotenv` (`load_dotenv(".env.local")`).
- **Tool Definitions:** `tools` list specifying `name`, `description`, and JSON Schema `input_schema`.
- **Switching on `response.stop_reason`:**
    - **"end\_turn":** Claude has finished; extract and return text blocks from `response.content` and `break`.
    - **"tool\_use":** Iterate through `tool_use` blocks in `response.content`, execute each local tool, build `{"type": "tool_result", "tool_use_id": block.id, "content": result}` blocks, append both `{"role": "assistant", "content": response.content}` and `{"role": "user", "content": tool_results}` to `messages`, and continue the loop.
    - **Any other `stop_reason` (such as "max\_tokens" or "refusal"):** Log and `break` immediately—because `messages` did not change, continuing the loop would repeatedly send and pay for the identical request.

### Scaling the Loop to Production (Trade, Customs & ERP Compliance Case Scenario)

- **Customs and Procurement Compliance Agent:** Reviews incoming commercial invoices and bills of lading by defining real database and tariff lookup tools (`lookup_taric_duty`, `check_incoterms_rule`, `record_audit_finding`), streams progress events back to an analyst dashboard, and persists structured discrepancy findings to a risk/audit table as the loop iterates.
- **Managed Agents Alternative:** When you don't want to manage the loop infrastructure yourself, Claude Managed Agents run this exact loop on Anthropic's infrastructure.

## **Lesson 5: What is Tool Use?**

### Core Concept: Tools Expose External Capabilities, Your Code Executes Them

- A tool is a function you define and expose to Claude; Claude decides when to call it and with what inputs, while your code actually executes the function and returns a `tool_result` block tied to `tool_use_id`.
- Each tool definition in `tools` has three JSON Schema parts: `name`, `description` (the \#1 lever for reliable tool selection—vague descriptions cause agents to misfire or skip tools), and `input_schema`.

### Letting Claude Orchestrate Multiple Tools

- Exposing multiple distinct tools lets Claude choose which tool(s) to call and in what order based on their descriptions, dispatching on `block.name` in your handler (e.g., a `switch` statement or dictionary lookup) whenever `response.stop_reason === "tool_use"`.

### Collapsing Boilerplate with the SDK Tool Runner (`betaZodTool()` + `toolRunner`)

- Available in beta across Claude SDKs (TypeScript, Python, Ruby, C\#, Go, Java, PHP), the Tool Runner eliminates manual `while` loops, `stop_reason` branching, and handwritten JSON schemas.
- In TypeScript, `betaZodTool()` pairs each tool's `name`, `description`, Zod `inputSchema` (Zod 3.25.0+), and `run` handler, and awaiting `client.beta.messages.toolRunner(...)` runs the entire tool ping-pong internally until returning the final message.

### Applied International Trade / Supply Chain Case Scenario

- Wrapping existing trade-compliance and ERP functions (`lookup_taric_duty`, `search_incoterms_rules`, `check_po_line_items`) as thin `betaZodTool()` (or Python `@beta_tool`) definitions inside a landed-cost & customs audit agent so Claude autonomously queries tariff schedules and PO records and cites specific HS/TARIC rules in every discrepancy finding.

## **Lesson 6: What is Thinking?**

### Core Concept: Extended Thinking & Chain-of-Thought Reasoning

- Extended thinking lets Claude reason step by step via internal reasoning tokens (chain of thought) before answering, avoiding confident mistakes on multi-step problems.
- On Claude Opus 5, thinking text stays hidden unless `thinking` includes `"display": "summarized"`, which returns a `thinking` content block summarizing Claude's reasoning alongside the final `text` block.

### Adaptive Thinking & Effort Levels (`output_config.effort`)

- On Claude Opus 5, adaptive thinking (`thinking={"type": "adaptive", ...}`) is on by default—no manual token budget is required because Claude dynamically decides when to think and how much (including before tool calls, after tool calls, or both).
- Control thinking depth via `output_config={"effort": ...}` (a key API gotcha: `effort` belongs inside `output_config`, not inside `thinking`), supporting `low`, `medium`, `high` (default), `xhigh` (extra high), and `max`.
- When continuing an agent loop with tool calls, append `response.content` unchanged (including any `thinking` blocks) back into `messages`.

### When to Use Extended Thinking vs. When to Skip It

- **Use for:** Math and multi-step logic, code debugging, regulatory analysis, and trade-offs or comparing options.
- **Skip for:** Simple classification, extraction, or boilerplate—where thinking only adds latency and token cost without improving output quality.

### Applied International Trade / Supply Chain Case Scenario

- Enabling adaptive thinking (`display="summarized"`, `output_config={"effort": "high"}`) on a cross-document customs and procurement audit agent so Claude cross-references conflicting sections across a commercial invoice, packing list, bill of lading, and certificate of origin—catching subtle discrepancies such as a `CIF` Incoterm on the invoice conflicting with `FOB` freight terms on the bill of lading or mismatched preferential origin rules—while leaving thinking off/low on simple header extraction.

## **Lesson 7: Built-in Tools**

### Server Tools vs. Client Tools

- **Server Tools:** Server tools (such as web search, code execution, and web fetch) are declared in `tools` and executed by Anthropic on its infrastructure—so no client-side agent loop, `stop_reason` switch, or `tool_result` round-trip is required, and results arrive inside the same response alongside new block types like `server_tool_use` and execution result blocks (e.g., `bash_code_execution_tool_result`).
- **Client Tools:** Client tools (such as `memory` and `bash`) have schemas built into Claude and trained into the model, while your code/environment still executes them (e.g., SDK memory helpers backed by your storage, or your application running the persistent shell).

### Practical Usage & Guardrails

- **Execution & Citations:** Web search returns answers with search citations folded in, and code execution runs Python in an Anthropic-hosted sandbox and returns `stdout` and results.
- **Verification Guardrails:** Always verify claims even when backed by web search results, since internet sources are not automatically ground truth.

### Applied International Trade / Supply Chain Case Scenario

- Using `web_search` to check current customs/tariff regulatory notices or FX references with citations, and `code_execution` to run exact Python landed-cost, duty-rate, or statistical variance math in a sandbox without building custom infrastructure—while keeping human/deterministic verification on final compliance decisions.

## **Lesson 8: Skills**

### Core Concept: Skills vs. Tools & Progressive Loading

- **Packaged Procedures & Resources:** Skills are folders of instructions, scripts, and resources anchored by a `SKILL.md` file that teach Claude repeatable procedures and output formats.
- **Distinction from Tools: tools** connect Claude to external data and actions (*what* Claude can do), whereas **Skills** teach Claude a procedure (*how* you want it done).
- **Progressive Loading:** Only the Skill's `name` and `description` load into context at startup; the full Skill loads into context dynamically only when the agent decides it is relevant, keeping context lean even with many Skills available.

### Uploading & Attaching a Skill via the Claude API (`client.skills.create` + `container.skills`)

- **One-Time Workspace Provisioning:** Upload once to your workspace with `client.skills.create(display_name=..., files=files_from_dir("..."))` and reuse the returned `skill.id` across requests (remove the upload call after the first run so you do not re-upload on every call).
- **Attaching via Container Configuration:** Attach one or more Skills to standard `client.messages.create` calls (generally available; no beta header required) via `container={"skills": [{"type": "custom", "skill_id": ..., "version": "latest"}]}`.
- **Code Execution Dependency:** Enable the `code_execution` server tool (`tools=[{"type": "code_execution_20250825", "name": "code_execution"}]`) because Skills run inside the code execution tool's container on the API.

### Applied International Trade / Supply Chain Case Scenario

- Packaging a `landed-cost-reconciliation-skill` (`SKILL.md` plus a Python validation script) with `client.skills.create` and attaching it via `container.skills` + `code_execution` on a procurement/customs audit endpoint so every shipment audit follows the exact same Incoterms 2020 breakdown, ISO 4217 FX normalization, and discrepancy report template without repeating prompt templates.

## **Lesson 9: MCP (Model Context Protocol)**

### Core Concept: Solving the Third-Party Integration Maintenance Problem

- Writing custom wrappers for third-party APIs (Asana, Slack, Google Calendar, Linear) leaves you maintaining breaking API changes forever; MCP shifts maintenance to the service provider, who publishes and updates a standardized MCP server exposing tools, schemas, descriptions, and authentication.
- Distinction across features: **Tools** are for your internal data and proprietary systems (you own the code/maintenance); **Skills** are for your repeatable procedures and templates; **MCP** is for third-party services maintained by the provider.

### Connecting to an MCP Server via the Claude API (`mcp_servers` + `mcp_toolset`)

- Declare remote MCP connections in `mcp_servers` (`type="url"`, `url`, `name`, and optional `authorization_token` loaded from `.env.local` with read-only permissions where possible).
- Grant tool access in `tools` via `{"type": "mcp_toolset", "mcp_server_name": "..."}`; Claude introspects the server and discovers tools automatically without handwritten schemas.
- Currently in beta on the Messages API (`client.beta.messages.create(..., betas=["mcp-client-2025-11-20"])`).

### Filtering & Least-Privilege Tool Scoping (`default_config` + `configs`)

- Prevent context bloat and accidental writes by setting `"default_config": {"enabled": False}` and explicitly enabling only specific read-only tools in `"configs"` (e.g., `"list_issues": {"enabled": True}`).
- Important API gotcha: omit the server-name prefix from keys inside `configs` (e.g., use `"list_issues"`, not `"linear_list_issues"`), because the API ignores unknown names silently without raising an error, leaving the tool disabled.

### Applied International Trade / Supply Chain Case Scenario

- Connecting a customs-and-procurement triage agent to third-party issue tracking or team communication MCP servers (such as Linear/Asana/Slack) in read-only mode (`default_config={"enabled": False}` with only `list_*` / `get_*` / `search_*` tools enabled) to pull open supplier escalation tickets and shipment delay threads without maintaining brittle third-party REST wrappers, while keeping proprietary ERP and TARIC duty lookups in custom internal `tools` and audit formatting in `Skills`.

## **Lesson 10: Context Management**

### What Counts as Context & Why Management Matters

- Every turn's input context includes the system prompt, message history, tool definitions and tool results, attached files and skills, and thinking blocks.
- Context is billed on input and output and is bounded by the window—once full, the request fails—so the goal is fitting the *right* context in rather than everything at once.

### The Four Context-Management Patterns (Three API Features + One Design Pattern)

- **Pattern 1 — Just-in-time context (design pattern):** Load only what is needed now and fetch additional data on demand via tools rather than stuffing massive reference books or datasets into the system prompt.
- **Pattern 2 — Server-side compaction (API feature):** Opt in via `context_management={"edits": [{"type": "compact_20260112"}]}` on `client.beta.messages.create(..., betas=["compact-2026-01-12"])` so Anthropic automatically summarizes older turns into a single block once input crosses the trigger threshold.
- **Pattern 3 — Prompt caching (API feature):** Mark stable request prefixes (such as system prompts, tool definitions, or large reference docs) so repeated calls reuse cached tokens at a fraction of the cost.
- **Pattern 4 — The memory tool (API feature):** Persist durable cross-session notes, preferences, and prior decisions in a memory directory via tool calls backed by your own client-side storage (filesystem, database, or encrypted store), with Anthropic auto-injecting a system instruction to check the memory directory before starting work.

### Layering the Patterns & Applied International Trade / Supply Chain Case Scenario

- **Layering Strategy:** Production agents typically layer all four patterns to address distinct failure modes (cost, window growth, and cross-session statelessness), whereas Claude Managed Agents ship with caching and compaction enabled by default.
- **Trade & Supply Chain Pipeline:** In a customs, landed-cost, and procurement audit agent: cache stable system instructions, Incoterms 2020 rules, and tool definitions via prompt caching; pull specific HS/TARIC tariff rates or PO line items just-in-time via tools instead of dumping entire schedules into context; enable server-side compaction for long multi-turn shipment investigations; and store recurring supplier/carrier quirks or prior audit decisions via the memory tool.

## **Lesson 11: What Are Managed Agents?**

### Core Concept: Anthropic-Hosted Agent Loop in Sandboxed Containers

- Claude Managed Agents is a suite of APIs (with a dedicated section in the Claude Console) that hosts the familiar agent loop (reason -> call tool -> read result -> repeat) on Anthropic's infrastructure inside isolated containers with filesystem access, bash execution, and web search.
- Sessions run in parallel inside configured environments, stream real-time events back to your application, and can pair with custom backend tools, MCP servers, skills, memory, rubrics/graders, permission policies, and multi-agent coordination.

### Core Building Blocks of Managed Agents

- **Agents:** Definitions specifying persona, tools, and capabilities.
- **Sessions:** Individual runs initiated from your application (supporting parallel execution across separate containers).
- **Environments:** Sandboxed containers pre-configured with required packages and network controls.
- **Tools & MCP:** Custom tools executed by your backend alongside MCP connections to external services (e.g., Slack, Asana) and skills.
- **Memory:** Persistent store read before starting and written to upon completion to carry context across runs.
- **Outcomes & Multi-Agent Coordination:** Rubrics and separate graders evaluating completion criteria so Claude iterates until met, plus coordinator agents delegating to specialist sub-agents in isolated context windows (optionally gated by human approval permission policies for sensitive actions).

### Applied International Trade / Supply Chain Case Scenario

- Running a managed customs-discrepancy and carrier-rate monitoring workflow: launching isolated sessions per shipment or weekly tariff/freight review inside a sandboxed environment with Python/Pandas tools, web search, memory of prior supplier/carrier anomalies, custom ERP/TARIC tools on your backend, and a human-approval permission policy before sending external supplier escalations or updating live ERP records.

## **Lesson 12: Building Your First Managed Agent**

### Core Concept: Delegating Long-Running Loops, Sandboxes & Resumability

- Managed agents run the agent loop on Anthropic's infrastructure instead of your own server, and are enabled by default for every API account with no special access required.
- Ideal when tasks run for minutes or hours across many tools, write files, or need resumability across network hiccups—whereas manual loops fit when you want direct control over every step.
- Server-stored event history allows reconnecting after a dropped connection by opening a new stream, listing past events, and skipping events already received.

### The Four Primitives & Lifecycle Order

- **Agent:** Reusable persona definition (`model`, `system`, `tools`, e.g., `client.beta.agents.create(...)` with `{"type": "agent_toolset_20260401", "default_config": {"enabled": True}}`).
- **Environment:** Execution sandbox (`client.beta.environments.create(...)`), such as `{"type": "cloud", "networking": {"type": "limited"}}` (restricting network access to `allowed_hosts`, or using `unrestricted` only when destinations cannot be listed in advance); each session gets its own isolated sandbox.
- **Session:** A single unit of work (`client.beta.sessions.create(agent=..., environment_id=..., title=...)`).
- **Events:** All inbound and outbound messages flowing through the session (`client.beta.sessions.events.stream(...)` and `client.beta.sessions.events.send(...)`).

### Streaming Order & Key Event Types

- **Streaming Order:** Always open the event stream (`with client.beta.sessions.events.stream(...)`) **before** sending the kickoff `user.message` event, because the stream only delivers events occurring after it opens.
- **Key Event Types:** Key event types to handle include `agent.message` (text blocks), `agent.tool_use` (tool calls), and `session.status_idle` (agent stopped and waiting for input—check `event.stop_reason.type`, such as `end_turn` vs. `requires_action` when a tool call needs an answer from you).

### Applied International Trade / Supply Chain Case Scenario

- Running a multi-step customs batch reconciliation or carrier/manifest cleanup session in a cloud sandbox (`cloud` environment with `limited` networking and explicit `allowed_hosts` for approved tariff/reference endpoints if needed), streaming `agent.tool_use` and `agent.message` progress events to a trade operations UI, checking `event.stop_reason.type` on `session.status_idle` (e.g., handling `requires_action` for custom backend ERP tools or human sign-off), and recovering seamlessly from transient network drops via stored session event history.

## **Lesson 13: Building with Claude Code**

### Core Concept: Accelerating Claude API Development with Claude Code

- Instead of writing Claude API boilerplate from scratch every time, stub out your functions and types, delegate implementation to Claude Code in the terminal, and review the diff.
- **Built-in Claude API skill:** Claude Code ships with a built-in **Claude API** skill—invoked explicitly with `/claude-api` or triggered automatically when Claude Code detects usage of the TypeScript SDK (`@anthropic-ai/sdk`).

### Anatomy of an Effective Implementation Prompt (File + Pattern + End State)

- A single high-leverage prompt names three things:
    - **The file:** The file you want changed (e.g., `weather.ts` or `tariff_audit.ts`).
    - **The pattern:** The pattern you want used (e.g., Zod tool definitions with `betaZodTool()` + SDK `toolRunner`).
    - **The end state:** The end state you expect (e.g., filling in stubbed functions against existing types, appending an execution call at the bottom, running the script, and patching any errors in place).

### The Repeatable Claude API Shape & Review Workflow

- Most Claude Platform integrations follow a consistent three-step shape: **Define a tool → Hand it to a runner → Return the result**.
- **Workflow:** Stub the file → Delegate to Claude Code → Let Claude Code execute and self-correct against runtime errors → Review the diff (`/diff` / `/code-review`) before shipping.

### Applied International Trade / Supply Chain Case Scenario

- Stubbing a TypeScript customs-and-landed-cost module (`landed_cost_agent.ts`) with typed signatures for `lookupTaricDuty(hsCode, origin)` and `runLandedCostAudit(shipmentId)` using `@anthropic-ai/sdk`, invoking `/claude-api` (or letting Claude Code auto-detect the SDK), prompting with the target file, `betaZodTool()` + `toolRunner` pattern, and expected end state, and reviewing the generated diff to verify Zod validation and tariff edge cases.
