## Daily Learnings Over the Course of This Project

### Days 1–2: Strings, Lists & Input Validation

- **Slicing:** Negative step slicing (`s[::-1]`) reverses strings/lists by flipping default start/stop bounds.
- **Cleaning & Splitting:** Used `.strip()` to clean whitespace and `.split(maxsplit=1)` to split text into at most two parts (e.g., separating `/command` from the prompt).
- **Input Validation:** Combined `while` loops with `any(char.isalnum() ...)` to reject blank or special-character-only inputs.

### Day 3: Lists & Dictionaries (Chat Memory)

- Practiced dictionary lookups (`.get()` with defaults to avoid `KeyError`), tuple unpacking with `.items()`, and navigating nested list/dict API structures (`response["choices"][0]["message"]["content"]`).

### Day 4: Functions & Error Handling

- Revised function argument types:
  1. **Default:** `def prntN(name, age=22):` — uses `22` if `age` is omitted.
  2. **Positional:** `prntN("sabhya", 22)` — argument order matters.
  3. **Keyword:** `prntN(age=22, name="sabhya")` — matched by parameter name.
  4. **Variable-length:** `*args` (collects extra positional args as a tuple) and `**kwargs` (collects extra keyword args as a dict).
- **Fault Tolerance:** Used `try / except` blocks to safely catch missing keys or invalid user inputs without crashing.

### Day 5: Workspace Hygiene & JSON Persistence

- **Why `.env` and `.venv` are in `.gitignore` (kept out of GitHub):**
  - `.env` keeps secret API keys private so they aren't leaked publicly or abused for unauthorized API charges.
  - `.venv` avoids uploading thousands of OS-specific library files; dependencies are tracked cleanly via `requirements.txt` instead.
- **JSON Module:**
  - `json.load(f)` → Reads a `.json` file into a Python dict/list.
  - `json.dump(data, f)` → Writes a Python dict/list into a `.json` file.
  - `json.loads(str)` → Parses a raw JSON string into a Python dict/list.
  - `json.dumps(data)` → Converts a Python dict/list into a JSON-formatted string.

  ### Day 6: HTTP Requests, Responses and API Keys
  - **Walk me through what happens under the hood from the moment a user hits 'Send' in our AI assistant to when the answer appears on their screen.?**
  - When a user sends hit with their prompt a http post request is sent to the AI provider's endpoint.
  - The request includes headers specifically `Authorization: API_KEY`(for authentication) and `Content-type: application/json(for text) (or multipart/formdata for images/pdfs)`
  - The header also has a json payload with containing model name, parameters and chat history.
  - The AI Server validates the key runs it on the GPU interface and returns a HTTP response over the same connection.
  - If it succeds we get a repsonse with :
  - `status_code = 200` with generated text
  - `status_code = 401` Invalid credentials
  - `status_code = 429` Rate/Token Limit hit
  - `status_code = 501/503` Internal Server Error ( which we handle using retries/fallback messages)

### Day 7 : LLM Tokens and Context Window

- LLM doesnt read words/characters it splits text into `TOKENS`
- 1 token could = 4 characters
- Context Window is the model's working memory - the maximum number of tokens a model can read and generate in a single request
- **Why Do Long Chats Need Limits?**
- LLMs are stateless between API calls, meaning they don't inherently remember previous interactions. they send relevant `chat_history` along with the new request and as conversationy keeps increasing it could exceed the models context window and crash
- More tokens meaning more API costs. Since input tokens are billed, repeatedly sending a large conversation could lead to a significant increase in the expenses.
- Large inputs require more computation and processing time. For example, processing a conversation containing 100K tokens generally takes longer than processing one containing 2K tokens.

### Day 8: Embeddings & Grounded Prompts (Similarity vs. Factual Accuracy)

- **What Embeddings Are:** Numerical representations (vectors) of text where pieces of text with similar topics or contexts sit closer together mathematically.
- **Why High Similarity ≠ Factual Accuracy:** Cosine similarity only measures topical closeness, not truth. For example, _"Java requires explicit variable type declarations"_ and _"Python does not require explicit variable type declarations"_ share almost identical wording and topic—so an embedding search can rank the wrong language higher (`0.91` vs `0.89`).
- **How We Solve It in RAG:** Instead of trusting only the #1 embedding match, we retrieve the **`top_k` chunks** above a similarity threshold (e.g., `>= 0.75`) and pass their text into a **strictly grounded prompt**. The **LLM** then reads all retrieved chunks, verifies which one actually answers the user's question, cites the exact page number, or replies `"I cannot find this"` if none apply.

### Day 9: Secret Management & First Live Model API Call

<!-- New-Item .env -ItemType File (used this to create a new .env file next to .gitingnore-->

- **Decision:** Store API keys in a local `.env` file loaded via `python-dotenv` + `os.getenv("GEMINI_API_KEY")` instead of setting global OS environment variables(system properties on windows) or hardcoding keys in Python.
- **Why (Trade-offs & Architecture):**
  1. **Project Isolation:** Different projects on the same machine can use separate API keys without colliding in global OS settings.
  2. **Cloud Portability:** The exact same `os.getenv()` code works locally (reading `.env`) and in cloud deployments (reading platform secrets on Streamlit/AWS) with zero code changes.
  3. **Security & Git Hygiene:** `.env` is listed in `.gitignore`, preventing accidental secret leaks on GitHub while allowing a safe `.env.example` template for collaborators.

### Day 10: Complete CLI Chatbot (Stage 1 Milestone ✅)

- **Architecture & UX:** Built an interactive terminal chatbot (`day10_cli_chatbot.py`) using `google-genai` (`gemini-3.5-flash-lite`) and `rich` (`Console` status spinner + `Markdown` rendering) for readable multi-turn conversations.
- **Memory & Grounding Decisions:**
  - **Fixed Sliding Window (`chat_history[-6:]`):** Used a hard cap of the last 6 messages instead of `-len(chat_history)` so token cost, latency, and context usage stay bounded across long sessions.
  - **Dynamic Date Injection:** Passed `f"Today's date is {datetime.date.today()}"` into `system_instruction` so the model doesn't default to its training cutoff date when asked time-sensitive questions.
- **Reliability & Edge-Case Tests Passed:**
  1. **Empty / Non-Alphabetic Input:** Inner `while` loop rejects blank spaces and symbols-only inputs (`"???"`) without wasting API calls.
  2. **Multi-Turn Memory:** Verified the bot retains user context (name, age, interests) across consecutive turns.
  3. **Network / API Failure Recovery:** Simulated a Wi-Fi drop; `try / except` caught the `getaddrinfo` connection error without breaking the main loop, and `chat_history.pop()` removed the failed user turn so conversation roles stayed cleanly aligned.

### Day 11: RAG Intro & Ground-Truth Test Set

1. **Indexing Phase (done once offline per PDF):**
   - **Extract:** Extract PDF text while preserving page number metadata.
   - **Chunk:** Split long pages into smaller overlapping text pieces/chunks.
   - **Embed:** Convert each chunk into a numerical vector and store it in a vector index.
2. **Retrieval & Generation Phase (done online on every question):**
   - **Retrieve:** Fetch the `top-k` most relevant text chunks from the vector index.
   - **Generate:** Generate a cited answer using only those retrieved chunks (or refuse with `"I cannot find this"` if unsupported).
3. **Evaluation Dataset:** Created `rag/test_questions.json` with 5 ground-truth questions (direct lookups, paraphrased, multi-section, and an unanswerable trap) on the Machine Learning Foundations PDF before building the pipeline.

### Day 12: Page-by-Page PDF Text Extraction

- **Implementation:** Built `extract_pdf_pages()` using `pypdf` (`PdfReader`) with `enumerate(reader.pages, start=1)` to extract text while preserving 1-based page numbers (`{"page": page_num, "text": text}`).
- **Why:** Storing page metadata right at extraction ensures every downstream text chunk carries its exact source page for verifiable `[Page X]` citations. Skipped blank pages (`if text:`) and cached the output to `rag/extracted_pages.json` for fast iteration during chunking.

### Day 13: Overlapping Text Chunking (`rag/day13_chunking.py`)

- **What I Built & Why Overlap Matters:** Built a sliding-window chunker (`chunk_size=500`, `overlap=100`, advancing `start += chunk_size - overlap`) and attached page metadata (`chunk_id`, `page`, `text`). Because fixed slicing cuts text mid-word or mid-sentence—which causes the LLM to lose context—repeating the last 100 characters of Chunk 1 at the start of Chunk 2 bridges boundary cuts so complete thoughts stay intact.
- **4 Main Chunking Strategies & Trade-offs:**
  1. **Fixed-Size + Overlap (My Baseline):** Strictly cuts every $N$ characters with a sliding overlap. Simple and predictable, though it can split mid-word.
  2. **Recursive / Structure-Aware:** Splits along natural separators in priority order—paragraphs (`\n\n`), sentences (`. `), then words (` `)—instead of cutting blindly at character $N$.
  3. **Document-Based:** Splits along structural markers like Markdown headers (`##`), chapter titles, or tables.
  4. **Semantic Chunking:** Embeds every individual sentence and splits whenever cosine similarity drops (indicating a topic shift). Expensive and slow because it requires calling an embedding API on every sentence just to decide where to slice, making it best suited for unformatted walls of text like podcast or meeting transcripts.

### Day 14: Embeddings & Cosine Similarity (`rag/day14_embeddings.py` & `rag/day14_cosine_similarity.py`)

- **Generating & Caching Document Embeddings (`day14_embeddings.py`):** Iterated through the generated chunks, called Gemini's embedding model (`gemini-embedding-001` with `task_type="RETRIEVAL_DOCUMENT"`) to convert each chunk's text into a 3,072-dimensional numerical vector, and stored the vector alongside `chunk_id`, `page`, and `text` in `embeddings_json.json`. Added `time.sleep(0.7)` inside the loop to pace API requests safely below the 100 RPM Free Tier rate limit and avoid re-computing static document embeddings on every query.
- **Manual Cosine Similarity Retrieval (`day14_cosine_similarity.py`):** Built `cosine_similarity(vec_a, vec_b)` from scratch using the dot product divided by the product of vector magnitudes (`num / (sqrt(sum_a) * sqrt(sum_b))`) to measure semantic closeness between (1) the user's embedded question (`task_type="RETRIEVAL_QUERY"`) and (2) each stored chunk vector in `embeddings_json.json`. Sorted all chunks descending by similarity score and noted the Top 3 matches, verifying that relevant study questions (`~0.74–0.79`) separated clearly from unrelated questions (`~0.54`).

### Days 15: End-to-End RAG Pipeline, Guardrails & Evaluation (`rag/day15_rag_pipeline.py`)

- **Retrieval Function & Similarity Guardrail:** Combined `get_embedding()` and `cosine_similarity()` into a reusable `retrieve_top_k(client, question, chunks, k=3)` function returning `(sim_score, chunk)` pairs. Added a pre-generation guardrail checking if `top_chunks[0][0] < 0.65`—immediately refusing out-of-context queries (`"I cannot find this in the given document!"`) before calling the LLM.
- **Grounded Generation With Page Citations:** Looped through `top_chunks` to assemble `Pdfcontents` formatted with `[Page X]` metadata, and passed `[Pdfcontents, user_input]` into `client.models.generate_content()` (`temperature=0.1` for maximum precision). Configured `system_instruction` to answer strictly from the provided PDF context, cite exact page numbers, and fall back to `"I cannot find this in the given document!"` if unsupported.
- **10-Question Evaluation Audit (Day 20):** Tested 10 benchmark and adversarial queries (multi-page k-NN scaling synthesis, L1/L2 feature selection, heavy spelling typos, and out-of-scope ML traps like `LSTM` and `Transformer self-attention`), achieving **10/10 accuracy** with **0 retrieval failures** and **0 answer failures**.

### Day 16: Tool Schema (FunctionDeclaration)

- **What I built:** Created `agents/day16_tool_schema.py` with a search tool schema (name, description, and parameters with type="OBJECT", query string property, and required=["query"]) wrapped in `types.FunctionDeclaration and types.Tool`, and passed it via `GenerateContentConfig(tools=...)`.

- **Key insight:** Plain `generate_content` relies only on frozen model weights (early-2025 cutoff) and has no access to local files or live events. Instead of sending raw Python code over HTTP, we pass a JSON schema ("menu") so Gemini can propose a function_call with structured arguments (response.function_calls) when external info is needed, leaving our Python script to execute the real search locally and hand the snippets back for Gemini to summarize.

### Day 17: Agent Tool-Call Guardrails (validate_tool_call)

- **What I built:** Added validate_tool_call(call, allowed_tools) in agents/day17_validation.py as an `agent-level guardrail` before executing any tool.
- **Checks included:** Verifying `function_calls` is not empty, checking call.name against an `allowed_tools dictionary` whitelist (to block hallucinated or unauthorized tool names), confirming call.args is a dict containing a string "query", cleaning whitespace with .strip(), and rejecting empty or >300-character queries.

### Day 18: Working with Duck Duck Go (DDGs)

- **What I built:** `pip installed DDGS`, its a tool that searches public websites and returns relevant list of dict containing title, href and body related to the query asked by the user. I looped through the list and returned back a dict with updated key names title,url and snippet
- **Checks Included:** A `try and except block` to handle `network outages` or any other error tht occures without crashing the program. It seamlessly prints the error and exits the program.

### Day 19 : End-to-End Agent Loop (while step < max_step)

- **What I built:** Combined FunctionDeclaration, validate_tool_call, and search() inside a while loop (agents/day19_agent_loop.py) maintaining conversation state via `messages = [user_question]`, appending `result.candidates.content and types.Part.from_function_response(...)`, and exiting when not result.function_calls.
- **What testing revealed:** Without a strict `system_instruction`, Gemini skips calling search on topics it thinks it already knows (giving outdated pre-2025 answers); ddgs can time out on default backends like mojeek; and call.args needs careful handling in validation. I will fix these in Day 20.
