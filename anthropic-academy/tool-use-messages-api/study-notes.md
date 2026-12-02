Study Notes: Tool Use with the Messages API

# Specialization: International Trade, Supply Chain Analytics & Global Procurement

---

1. Course Overview & Career Context

## Primary Objective

Shift from basic experimental tool integration ("it works in development") to engineering production-grade reliability, low latency, high responsiveness, and strict cost efficiency across enterprise trade systems.

## Course Roadmap

The curriculum focuses on four foundational capabilities required for scalable agentic workflows:


- **Reliable Calls:** Crafting unambiguous, high-precision tool descriptions and applying forced/strict tool selection to eliminate schema validation errors in automated supply workflows.
- **Parallel & Streamed Calls:** Executing multi-endpoint queries concurrently (e.g., freight rates, tariff codes, customs status) to dramatically reduce end-to-end latency and render responsive UI state streams.
- **Built-in Anthropic Tools:** Leveraging native capabilities including Code Execution paired with the Files API, Domain-Restricted Web Search for real-time compliance monitoring, and Computer Use for legacy system automation.
- **Cost Optimization:** Implementing Prompt Caching for expansive logistics context (bills of lading, supplier catalogs) and utilizing Programmatic Tool Calling to manage high-volume API token consumption.

## Strategic Career Relevance

- **Legacy Systems Integration:** Bridges modern LLM intelligence with legacy ERP infrastructure (SAP, Oracle), custom desktop customs databases, and mainframe inventory systems via structured API contracts.
- **Auditable Supply Chain Analytics:** Enables deterministic, verifiable Python data analysis directly on uploaded shipping manifests, landed cost spreadsheets, and supplier risk matrices using sandboxed code execution.
- **Financial Control & Governance:** Ensures precise token spend management across multi-step procurement pipelines, batch tariff classifications, and automated cross-border trade clearance workflows.


---

2. Prerequisites Refresher: Basic Python SDK Tool-Use Round Trip

The code snippet below demonstrates the standardized 4-step tool execution loop using the `anthropic` Python SDK. This pattern forms the foundation for all advanced tool-use architectures in global trade management.


```
import anthropic
import json
client = anthropic.Anthropic()
\# Step 1: Define the tool schema
\# Example: Fetching real-time container tracking details from a carrier API
tools = [
    {
        "name": "get_container_status",
        "description": "Retrieves the current location, ETA, and port status for a given container number.",
        "input_schema": {
            "type": "object",
            "properties": {
                "container_id": {
                    "type": "string",
                    "description": "The standard 11-character container identifier (e.g., MSCU1234567)."
                }
            },
            "required": ["container_id"]
        }
    }
]
\# Mock local Python function to handle the API payload
def get_container_status(container_id: str) -> dict:
    # Simulated response from carrier tracking API
    return {
        "container_id": container_id,
        "current_location": "Port of Rotterdam",
        "status": "Customs Hold",
        "eta": "2025-03-15T14:00:00Z"
    }
\# Step 2: Send initial request to Claude with available tools
messages = [
    {"role": "user", "content": "What is the status of shipment MSCU1234567?"}
]
response = client.messages.create(
    model="claude-3-7-sonnet-20250219",
    max_tokens=1024,
    tools=tools,
    messages=messages
)
\# Step 3: Check if Claude requested a tool call and execute local logic
if response.stop_reason == "tool_use":
    # Locate the tool block in the response content
    tool_use_block = next(block for block in response.content if block.type == "tool_use")
    tool_name = tool_use_block.name
    tool_inputs = tool_use_block.input
    tool_id = tool_use_block.id
    if tool_name == "get_container_status":
        # Execute local Python function
        tool_result_data = get_container_status(container_id=tool_inputs["container_id"])
        # Step 4: Append assistant message and tool result back to the conversation chain
        messages.append({"role": "assistant", "content": response.content})
        messages.append({
            "role": "user",
            "content": [
                {
                    "type": "tool_result",
                    "tool_use_id": tool_id,
                    "content": json.dumps(tool_result_data)
                }
            ]
        })
        # Final API request to obtain Claude's synthesized response
        final_response = client.messages.create(
            model="claude-3-7-sonnet-20250219",
            max_tokens=1024,
            tools=tools,
            messages=messages
        )
        print(final_response.content[0].text)
```

---

3. Lesson Notes

## Lesson 2: Strict Tool Use: Stop Rejecting Your Own Calls

### **1. Core Concept**

- **LLM Visibility Scope:** Claude only sees the JSON tool definition (name, description, input schema, and examples) and returned tool results—never your internal backend Python code or API implementation.
- **First Line of Defense:** When Claude calls the wrong tool or passes malformed container IDs, fix the tool definition first before altering system prompts or backend logic.


### **2. The Four Parts of a Tool Definition**

- **name:** The identifier Claude invokes (e.g., `lookup_shipment_status`).
- **description:** The highest-leverage component. Aim for 3–4+ sentences explaining what the tool does, when to use it, when NOT to use it, what each parameter means, and what it does NOT return (explicitly naming alternative tools for excluded domains like customs clearance or financing).
- **input\_schema:** Standard JSON Schema specifying parameter data types, field descriptions, allowed enums, and mandatory `required` fields.
- **input\_examples:** Optional concrete payload samples showing exact expected formatting. Note: examples must strictly validate against `input_schema` or the API raises a 400 validation error.


### **3. Architectural & Diagnostic Rules**

- **Combine Overlapping Tools:** Consolidate multiple thin, single-fact tools into one cohesive tool featuring a `fields` array parameter. (In benchmark evaluations, Meridian improved accuracy from 14/30 \[47%\] using 6 thin tools to 26/30 \[87%\] using 3 consolidated tools).
- **Measure with Evals:** Maintain a fixed set of labeled test scenarios to verify whether tool definition edits actually improve selection accuracy.
- **Surgical Troubleshooting:** Isolate and target fixes specifically. Modify `description` when Claude selects the wrong or extra tools; update `input_schema` and `input_examples` when Claude inputs incorrect data types or formats.


### **4. Applied Trade & Supply Chain Tool Schema Example**

```
{
  "name": "lookup_shipment_status",
  "description": "Retrieves real-time operational status, location, vessel info, and milestone dates for maritime container shipments. Use this tool when users ask for shipment status, container tracking, vessel names, port arrival ETAs, or Incoterms for active freight. Do NOT use this tool for customs clearance documentation or import duties—use `get_customs_clearance` instead. Do NOT use for Letter of Credit (LC) financial verification—use `get_lc_payment_status` instead.",
  "input_schema": {
    "type": "object",
    "properties": {
      "container_id": {
        "type": "string",
        "description": "Standard 11-character ISO 6346 container identifier (4 letters prefix + 7 digits, e.g., MSCU1234567)."
      },
      "fields": {
        "type": "array",
        "description": "List of specific shipment attributes to retrieve.",
        "items": {
          "type": "string",
          "enum": ["vessel", "eta", "port_status", "incoterms", "carrier"]
        }
      }
    },
    "required": ["container_id", "fields"]
  },
  "input_examples": [
    {
      "container_id": "MSCU1234567",
      "fields": ["vessel", "eta", "port_status"]
    }
  ]
}
```
## Lesson 2: Forced & Constrained Tool Selection

### **1. Core Concept: Grammar-Constrained Sampling**

- **Default Behavior vs. Strict Enforcement:** By default, Claude usually follows `input_schema`, but nothing enforces it—causing backend rejections (e.g., passing `"2"` instead of `2`, or omitting required fields).
- **Grammar-Constrained Sampling:** Setting `"strict": true` at the top level of the tool definition compiles the JSON Schema into a grammar and constrains token generation so Claude can only pick valid next tokens.
- **Additional Properties Rule:** Requires `"additionalProperties": false` on every object in `input_schema`.
- **Benchmark Impact:** Meridian dropped validator rejections from 79/100 requests down to 0/100 requests.


### **2. Single Source of Truth: Generate Schemas from Your Validator**

- **Eliminate Schema Drift:** Handwritten JSON Schemas drift from backend validators (e.g., `"PE 46196"` passing a plain string schema while the validator demands `^PE-\d{5}$`).
- **Pydantic / Zod Integration:** Write validation rules once in Python (`Pydantic BaseModel` with `model_config = {"extra": "forbid"}`) or TypeScript (`Zod`), generate the schema with `.model_json_schema()`, and validate `call.input` with `.model_validate()`.
- **Handling Optionality:** Nullable fields (`str | None`) generate `anyOf` with `{"type": "null"}` so Claude cleanly passes `null` when a value wasn't mentioned in the prompt.


### **3. Six Production Limits of Strict Tool Use (as of Nov 2026)**

- **Privacy & Security:** Keep PHI/sensitive data out of compiled schema property names, enums, consts, and regex patterns.
- **Unsupported Constraints:** Numeric/string bounds (`minimum`, `maximum`, `minLength`, `maxLength`) are not supported and return a 400 error—enforce them in a `@field_validator` and document them in the field description.
- **Request-Wide Quotas:** Max 20 strict tools, max 24 optional parameters, and max 16 `anyOf`/nullable parameters across all tools in one request.
- **Edge-Case Mismatches:** Schema mismatches can still occur after a refusal, a `max_tokens` cutoff, or enum/const capitalization differences.
- **Tool Choice Constraints:** Forced `tool_choice` (`"any"` or `"tool"`) returns a 400 error on newer models (Claude Fable 5.2, Claude Mythos 5.2, Claude Opus 5.5, Claude Sonnet 5.5, Claude Fable 5.1, Claude Mythos 5.1)—keep `tool_choice` on `"auto"`.
- **Feature Incompatibility:** Incompatible with Programmatic Tool Calling (covered in Lesson 8).


### **4. Applied International Trade / Customs Example**

```
from typing import Optional
from pydantic import BaseModel, Field, field_validator
import anthropic
class CustomsEntryRequest(BaseModel):
    model_config = {"extra": "forbid"}
    declaration_id: str = Field(..., description="Unique customs entry identifier.")
    hs_code: str = Field(
        ..., 
        pattern=r"^\d{4}\.\d{2}\.\d{2}$", 
        description="Harmonized System / TARIC 8-digit code formatted as XXXX.XX.XX."
    )
    declared_value_usd: float = Field(..., description="Declared customs value in USD.")
    eur1_certificate_id: Optional[str] = Field(
        default=None, 
        description="Optional EUR.1 movement certificate ID for preferential tariff treatment."
    )
    @field_validator("declared_value_usd")
    @classmethod
    def validate_positive_value(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("Declared value must be greater than zero.")
        return v
tool_schema = {
    "name": "submit_customs_entry",
    "description": "Submits a formal customs declaration entry for import clearance.",
    "strict": True,
    "input_schema": CustomsEntryRequest.model_json_schema()
}
client = anthropic.Anthropic()
response = client.messages.create(
    model="claude-3-7-sonnet-20250219",
    max_tokens=1024,
    tools=[tool_schema],
    tool_choice={"type": "auto"},
    messages=[{"role": "user", "content": "File customs clearance for entry declaration PE-99482 with HS code 8517.62.00, valued at $45,000 USD."}]
)
for block in response.content:
    if block.type == "tool_use":
        # Validate tool input directly using Pydantic model
        validated_entry = CustomsEntryRequest.model_validate(block.input)
        print("Validated Customs Request:", validated_entry.model_dump())
```
## Lesson 3: Parallel Tool Calling: Cut the Latency

### **1. Core Concept: Parallel Execution & Latency Reduction**

- **Default Parallel Behavior:** By default, when Claude needs multiple independent pieces of information, it emits multiple `tool_use` content blocks in a single assistant response (`stop_reason == "tool_use"`), each with its own unique `id`.
- **Latency Overlapping:** Sequential execution adds up network wait times (19.9 seconds in Meridian's site-readiness check); concurrent execution overlaps I/O waits using Python's `concurrent.futures.ThreadPoolExecutor` (cutting latency nearly in half to 10.8 seconds).
- **Read vs. Write Scope:** Best used for independent read-only lookups; sequential execution remains safer for state-mutating operations or dependent steps.


### **2. Three Mandatory Implementation Rules for Parallel Tool Loops**

- **Collect Every Tool Call:** Never read only `resp.content[0]` or `next(...)`; collect all blocks with `[b for b in resp.content if b.type == "tool_use"]` and execute them concurrently via `ThreadPoolExecutor().map(...)`.
- **Batch All Tool Results into ONE User Message:** Append the assistant response once, then append a single `user` message whose `content` list contains every `tool_result` dictionary matched by `tool_use_id`. Sending separate `user` messages per result conditions Claude to stop making parallel calls on subsequent turns.
- **Graceful Error Isolation (is\_error: True):** Never let one failed API call raise an unhandled exception that crashes the thread pool and discards valid results from sibling calls. Catch exceptions inside `run_tool(call)` and return `{"type": "tool_result", "tool_use_id": call.id, "content": f"{call.name} failed: {exc}", "is_error": True}` so Claude can recover or inform the user.


### **3. Applied International Trade / Supply Chain Python Example**

```
import anthropic
import json
from concurrent.futures import ThreadPoolExecutor
client = anthropic.Anthropic()
\# Mock trade API endpoints
def get_container_tracking(container_id: str) -> dict:
    return {"container_id": container_id, "location": "Port of Rotterdam", "status": "Unloaded"}
def get_taric_duty_rate(hs_code: str) -> dict:
    return {"hs_code": hs_code, "duty_rate": "4.2%", "vat_rate": "21%"}
def get_port_congestion_status(port_code: str) -> dict:
    return {"port_code": port_code, "average_delay_days": 1.5, "status": "Moderate Congestion"}
tools = [
    {
        "name": "get_container_tracking",
        "description": "Retrieves live tracking status for a container.",
        "input_schema": {
            "type": "object",
            "properties": {"container_id": {"type": "string"}},
            "required": ["container_id"]
        }
    },
    {
        "name": "get_taric_duty_rate",
        "description": "Retrieves customs duty and tariff rates for an HS code.",
        "input_schema": {
            "type": "object",
            "properties": {"hs_code": {"type": "string"}},
            "required": ["hs_code"]
        }
    },
    {
        "name": "get_port_congestion_status",
        "description": "Retrieves current port delay and congestion statistics.",
        "input_schema": {
            "type": "object",
            "properties": {"port_code": {"type": "string"}},
            "required": ["port_code"]
        }
    }
]
def execute_single_tool(tool_block) -> dict:
    name = tool_block.name
    inputs = tool_block.input
    tool_id = tool_block.id
    try:
        if name == "get_container_tracking":
            result = get_container_tracking(**inputs)
        elif name == "get_taric_duty_rate":
            result = get_taric_duty_rate(**inputs)
        elif name == "get_port_congestion_status":
            result = get_port_congestion_status(**inputs)
        else:
            raise ValueError(f"Unknown tool: {name}")
        return {
            "type": "tool_result",
            "tool_use_id": tool_id,
            "content": json.dumps(result)
        }
    except Exception as exc:
        return {
            "type": "tool_result",
            "tool_use_id": tool_id,
            "content": f"{name} failed: {str(exc)}",
            "is_error": True
        }
messages = [{
    "role": "user",
    "content": "Please check container MSCU1234567, look up duty rate for HS 8517.62.00, and check congestion at port NLRTM."
}]
response = client.messages.create(
    model="claude-3-7-sonnet-20250219",
    max_tokens=1024,
    tools=tools,
    messages=messages
)
if response.stop_reason == "tool_use":
    # Rule 1: Collect ALL tool_use blocks
    tool_use_blocks = [b for b in response.content if b.type == "tool_use"]
    # Execute tool calls concurrently in parallel thread pool
    with ThreadPoolExecutor() as executor:
        tool_results = list(executor.map(execute_single_tool, tool_use_blocks))
    # Rule 2: Batch all tool_result blocks into ONE user message
    messages.append({"role": "assistant", "content": response.content})
    messages.append({"role": "user", "content": tool_results})
    final_response = client.messages.create(
        model="claude-3-7-sonnet-20250219",
        max_tokens=1024,
        tools=tools,
        messages=messages
    )
    print(final_response.content[0].text)
```
## Lesson 4: Streaming Tool Calls: No More Frozen Spinners

### **1. Core Concept: Elimination of Frozen UI Spinners via Server-Sent Events (SSE)**

- **Blocking Execution vs. Real-Time Streaming:** With standard `client.messages.create(...)`, the application blocks until Claude selects a tool, writes the full JSON input, executes, and finishes—leaving users staring at a static spinner for seconds.
- **Incremental Server-Sent Events:** Replacing `client.messages.create(...)` with `with client.messages.stream(...) as stream:` delivers incremental Server-Sent Events (SSE) as content blocks open, stream, and close.
- **Handling Model Thinking Blocks:** Current models may also emit `thinking` blocks in the stream, which status-line handlers safely ignore.


### **2. Anatomy of a Streamed Tool Call Block (Three-Event Lifecycle)**

- `content_block_start`: Fires immediately when a block opens (`event.content_block.type == "tool_use"`). Contains the tool's `id` and `name` right away—allowing the UI to immediately update its status message before the JSON arguments finish streaming.
- `content_block_delta`: Fires repeatedly (`event.delta.type == "input_json_delta"`) delivering `partial_json` chunks of the tool's input arguments.
- `content_block_stop`: Fires when the tool call block is complete.


### **3. Seamless Loop Integration via stream.get\_final\_message()**

- **Assembled Message Compatibility:** After iterating through `stream` events to update live UI status lines, calling `resp = stream.get_final_message()` returns the exact same assembled Message object as `client.messages.create(...)`—meaning downstream parallel tool execution (`ThreadPoolExecutor`) and `tool_result` batching require zero structural changes.


### **4. Applied International Trade / Supply Chain Python Example**

```
import anthropic
client = anthropic.Anthropic()
\# User-facing status mappings for trade tools
STATUS = {
    "lookup_shipment_status": "Tracking container location...",
    "get_taric_duty_rate": "Checking EU TARIC duty rates...",
    "get_port_congestion_status": "Checking port congestion..."
}
def on_status(message: str):
    print(f"[UI STATUS]: {message}")
messages = [{
    "role": "user",
    "content": "Please check container MSCU1234567 and look up duty rate for HS 8517.62.00."
}]
with client.messages.stream(
    model="claude-3-7-sonnet-20250219",
    max_tokens=1024,
    tools=tools,
    messages=messages
) as stream:
    for event in stream:
        if event.type == "content_block_start":
            block = event.content_block
            if block.type == "tool_use":
                status_msg = STATUS.get(block.name, f"Executing {block.name}...")
                on_status(status_msg)
    # Obtain the fully assembled response object for downstream execution
    response = stream.get_final_message()
```
## Lesson 5: Code Execution: Claude Runs the Code It Writes

### **1. Core Concept: Server-Side Python Sandboxing**

- **Server-Side Execution vs. Client Handlers:** Unlike client-side tools where your backend executes functions and returns `tool_result` blocks, Code Execution (`{"type": "code_execution_20260120", "name": "code_execution"}`) is a server tool that runs inside an isolated container on Anthropic's infrastructure—you write no handler and send back no `tool_result`.
- **Deterministic Analytics:** Ideal for deterministic math, data aggregation, and cross-file validation across large CSV/Excel datasets where mental LLM arithmetic would fail or hallucinate.


### **2. Two-Step Files API Ingestion (client.files.upload + container\_upload)**

- **Step 1 (Upload File):** Upload local files to Anthropic via `uploaded = client.files.upload(file=path)` to receive a unique `uploaded.id`.
- **Step 2 (Attach Block):** Attach each file to the user message using a `{"type": "container_upload", "file_id": uploaded.id}` content block alongside the text prompt so the container mounts the files.


### **3. Handling Long-Running Turns (stop\_reason == "pause\_turn")**

- **Resuming Paused Turns:** If a complex multi-file script takes extra time, the API can pause and return `resp.stop_reason == "pause_turn"`. To let Claude finish, append `{"role": "assistant", "content": resp.content}` and re-send the request with the same `tools`.
- **Synthesizing Text Output:** Extract the final synthesized text with `"".join(b.text for b in resp.content if b.type == "text")` (since `resp.content` also contains the executed commands/outputs).


### **4. Applied International Trade / Supply Chain Python Example**

```
import anthropic
from pathlib import Path
client = anthropic.Anthropic()
months = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
file_content_blocks = []
\# Step 1 & 2: Upload 12 monthly customs & freight CSVs and collect container_upload blocks
for m in months:
    csv_path = Path(f"data/freight_{m}.csv")
    with open(csv_path, "rb") as f:
        uploaded = client.files.upload(file=f)
    file_content_blocks.append({
        "type": "container_upload",
        "file_id": uploaded.id
    })
prompt_block = {
    "type": "text",
    "text": "Perform a comprehensive Python audit across all 12 monthly freight and customs CSV files. Calculate total duty variances and flag any demurrage overages exceeding target thresholds."
}
messages = [{
    "role": "user",
    "content": file_content_blocks + [prompt_block]
}]
tools = [{
    "type": "code_execution_20260120",
    "name": "code_execution"
}]
response = client.messages.create(
    model="claude-3-7-sonnet-20250219",
    max_tokens=4096,
    tools=tools,
    messages=messages
)
\# Step 3: Handle long-running paused turns
while response.stop_reason == "pause_turn":
    messages.append({"role": "assistant", "content": response.content})
    response = client.messages.create(
        model="claude-3-7-sonnet-20250219",
        max_tokens=4096,
        tools=tools,
        messages=messages
    )
\# Extract and print Claude's final text summary
final_text = "".join(b.text for b in response.content if b.type == "text")
print(final_text)
```
## Lesson 6: Web Search: Answers from the Sites You Trust

### **1. Core Concept: Server-Side Web Search with Dynamic Filtering**

- **Server-Side Execution:** Like Code Execution, Web Search (`{"type": "web_search_20260209", "name": "web_search"}`) is a **server tool** executed on Anthropic's infrastructure—you write no handler and send back no `tool_result`.
- **Dynamic Filtering (Claude 4.6+):** On Claude 4.6 and later models, `web_search_20260209` and newer versions automatically run behind-the-scenes code to filter raw search results before they enter the context window—improving accuracy and saving input tokens.
- **Billing & Pause Handling:** Each search is billed on top of token usage ($10 per 1,000 searches plus result tokens; failed searches are not billed), and long multi-search turns can return `stop_reason == "pause_turn"` (resume by appending assistant content and re-sending with the same `tools`).


### **2. Restricting Sources with allowed\_domains (and Production Controls)**

- **Domain Restrictions:** `allowed_domains` takes a list of bare domains with no `https://` scheme (e.g., `["europa.eu", "iccwbo.org"]`); subdomains are automatically included.
- **Production Controls:** `allowed_domains` and `blocked_domains` are mutually exclusive (sending both causes a `400` error), and `max_uses` caps the maximum number of searches per turn to prevent runaway search costs.


### **3. Reading Synthesized Text & Source Citations**

- **Synthesizing Text:** Join all text blocks (`"".join(b.text for b in resp.content if b.type == "text")`) because Claude's text arrives interleaved between search blocks.
- **Audit Trails:** Inspect `web_search_tool_result` blocks (and text block citations) to extract verifiable source titles and URLs for compliance audit trails.


### **4. Applied International Trade / Supply Chain Python Example**

```
import anthropic
client = anthropic.Anthropic()
tools = [{
    "type": "web_search_20260209",
    "name": "web_search",
    "allowed_domains": [
        "europa.eu",
        "taxation-customs.ec.europa.eu",
        "wto.org",
        "iccwbo.org"
    ],
    "max_uses": 5
}]
prompt = (
    "Verify current EU import sanctions, customs tariff rules, and Incoterms 2020 rules "
    "for industrial machinery imports. Synthesize a compliance memo and cite official source URLs."
)
messages = [{"role": "user", "content": prompt}]
response = client.messages.create(
    model="claude-3-7-sonnet-20250219",
    max_tokens=4096,
    tools=tools,
    messages=messages
)
\# Handle paused turns for multi-search loops
while response.stop_reason == "pause_turn":
    messages.append({"role": "assistant", "content": response.content})
    response = client.messages.create(
        model="claude-3-7-sonnet-20250219",
        max_tokens=4096,
        tools=tools,
        messages=messages
    )
\# Extract and print synthesized response text
final_text = "".join(b.text for b in response.content if b.type == "text")
print("--- COMPLIANCE MEMO ---")
print(final_text)
\# Extract verified source URLs from search results
print("\n--- VERIFIED SOURCE URLS ---")
for block in response.content:
    if block.type == "web_search_tool_result":
        for result in getattr(block, "results", []):
            print(f"Title: {result.title} | URL: {result.url}")
```
## Lesson 7: Computer Use: Automate Desktop Software with No API

### **1. Core Concept: Vision-Action Loop for GUI-Only Legacy Software**

- **Vision-Action Bridge:** Through the Messages API, Claude never connects directly to the desktop—your Python program acts as the bridge, capturing screenshots (`screenshot`), sending them as images, and executing returned GUI actions (`left_click` at coordinates, `type` text) until the task completes.
- **Last Resort Usage:** Use Computer Use ONLY as a last resort when no MCP server, REST API, or CLI exists (and prefer the `browser use` tool for web-only tasks), because every screenshot stays in conversation history and increases token cost with every turn.


### **2. Security Isolation: Running the Desktop in a Dedicated Container**

- **Isolation Strategy:** Because on-screen text or images can trigger prompt injection or accidental clicks, isolate the desktop environment: (1) dedicate one fresh container/VM per session, (2) mount no host directories and store no credentials inside the container, (3) restrict outbound network access strictly to required hosts, and (4) keep your Python orchestration script and Anthropic API key outside the container.


### **3. SDK Implementation (BetaAbstractComputerToolset20260801, confirm Hook & tool\_runner)**

- **Toolset Subclassing:** Subclass `BetaAbstractComputerToolset20260801` (requires Python SDK >= 1.12.0) and implement ONLY the actions your workflow needs (e.g., `screenshot`, `left_click`, `type`); unimplemented methods are automatically sent to the API as disabled.
- **Human-in-the-Loop Confirmation:** Pass a `confirm(context)` callback to enforce human-in-the-loop approval before risky actions: auto-approve read-only `screenshot` actions (`return True`) while routing every `left_click` and `type` action to a human operator (`ask_operator(...)`) who can see what sits under the cursor.
- **Automated Execution Loop:** Let `Anthropic().beta.messages.tool_runner(...).until_done()` manage the multi-turn loop automatically.


### **4. Applied International Trade / Supply Chain Python Example**

```
import anthropic
from anthropic.beta.tools import BetaAbstractComputerToolset20260801
class LegacyCustomsERPToolset(BetaAbstractComputerToolset20260801):
    def screenshot(self) -> str:
        # Captures current screen state from isolated container desktop
        return capture_container_desktop_base64()
    def left_click(self, x: int, y: int) -> None:
        # Triggers mouse click on target desktop coordinates
        execute_container_mouse_click(x, y)
    def type(self, text: str) -> None:
        # Inputs string into active field in legacy desktop client
        execute_container_keystrokes(text)
def ask_operator(action_name: str, params: dict) -> bool:
    print(f"[SECURITY APPROVAL REQUIRED] Action: {action_name} | Params: {params}")
    user_input = input("Approve action? (y/n): ")
    return user_input.lower().strip() == "y"
def confirm_callback(context) -> bool:
    action_name = context.action_name
    if action_name == "screenshot":
        return True
    return ask_operator(action_name, context.params)
client = anthropic.Anthropic()
toolset = LegacyCustomsERPToolset(confirm=confirm_callback)
prompt = (
    "Open the legacy on-premise Customs ERP software, navigate to Declaration PE-99482, "
    "and export the signed DUA / Bill of Lading packet as a PDF."
)
runner = client.beta.messages.tool_runner(
    model="claude-3-7-sonnet-20250219",
    max_tokens=4096,
    tools=[toolset],
    messages=[{"role": "user", "content": prompt}]
)
final_message = runner.until_done()
print(final_message.content[0].text)
```
## Lesson 8: Token Cost Control: Prompt Caching & Programmatic Calls

*Notes pending...*
