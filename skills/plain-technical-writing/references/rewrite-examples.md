# Before / after examples

Each "before" is a common wording; the "after" follows the standard: definition
first, factual subject, numbers with scope, explicit boundaries. Meaning and facts
are unchanged.

## 1. README opening (project intro)

**Before**

> A locally run guideline QA system: it turns 116 cerebrovascular guidelines / consensus statements / systematic reviews into a knowledge base, answers clinical questions with checkable citations, and says "I don't know" directly when retrieval evidence is insufficient, without calling the generation model.
>
> It prioritizes three things: gives citations, verifies source text, says "I don't know".
> Essentially a trust-first single-turn pipeline (control flow is hardcoded; the model only handles the generation step), not an agent.

**After**

> **brain_rag is a locally run cerebrovascular clinical-guideline QA system: given a clinical question it returns an answer with source citations; when retrieval evidence is insufficient it refuses directly.**
>
> It turns 116 guidelines, consensus statements and systematic reviews into a retrieval base (structure-aware chunking → dense + BM25F hybrid retrieval → reranking), then a fine-tuned Qwen3 generates the answer, and every citation is mapped back to the retrieved chunk for verification. The system calls the generation model only when retrieval confidence is sufficient; otherwise it replies "not covered by this corpus".
>
> The whole flow is a fixed-order single-turn pipeline, not an agent: control flow is in code, and the model only writes the final answer from given evidence.

Key changes: the first sentence becomes "object + input → output + edge behavior"; the "three priorities" are distributed into concrete mechanism sentences; "not an agent" follows the factual description.

## 2. Feature / selling-point list → mechanism and constraints

**Before**

> Highlights:
> - Powerful one-stop retrieval, industry-leading
> - Extremely stable inference, works out of the box
> - Completely eliminates hallucination, safe to cite
> - Never change max_new_tokens or things will break

**After**

> Retrieval uses dense vectors + BM25F hybrid recall, fused with RRF and reranked within documents; generation uses Qwen3-4B with a LoRA adapter and outputs answers citing 《Document》 page N.
>
> Quoted source text comes from the retrieved chunk, not from model output. Under this setup, the citation hallucination rate on 127 eval items is 2.4% (10.8% for the base model baseline).
>
> The generation budget is fixed at `max_new_tokens=512`: comparisons between configurations need the same budget; a smaller budget truncates citations.

Key changes: each slogan becomes a checkable mechanism / number / constraint; "eliminates / safe / never" removed and replaced by condition + reason.

## 3. Limitations and unmet targets

**Before**

> Although retrieval MRR has not reached the ideal value, it is already quite sufficient in practice; the main bottleneck is budget, not capability.

**After**

> Retrieval Recall@10 is about 0.85–0.91 (target 0.90); MRR@10 is about 0.70 (target 0.75). Reranking raises it from 0.637 to 0.721, still below target.
>
> The "unsupported assertion" metric has not been measured: the current check verifies only that a cited (document, page) exists, not that the source text supports the statement.

Key changes: remove justification and "good enough" judgements; state current values, targets, gaps, and unmeasured metrics.

## 4. Usage section

**Before**

> Super easy to use! Just start the service and run it, check the logs if there is a problem ~

**After**

> Two retrieval services must be running first (8081 dense vectors / 8082 rerank). Then run:
>
> ```powershell
> powershell -NoProfile -ExecutionPolicy Bypass -File .\rag\start_embed_server.ps1
> powershell -NoProfile -ExecutionPolicy Bypass -File .\rag\start_reranker.ps1
> powershell -NoProfile -ExecutionPolicy Bypass -File .\rag\run_webapp.ps1   # → http://127.0.0.1:8090
> ```
>
> On startup failure, logs are written under `rag\logs\`. If retrieval models are missing, the script prints "model not found" and exits.

Key changes: prerequisites → commands → output → failure behavior; interjections and exclamation marks removed.

## 5. Model card intro

**Before**

> Default deployment LoRA adapter for the cerebrovascular guideline RAG QA system: makes the model output the Chinese citation format "answer + 《Document》 page N" when given retrieval evidence; inference must be paired with the retrieval service and evidence prompts.

**After**

> This is the LoRA adapter used by brain_rag, with base model Qwen3-4B-Instruct-2507. It takes retrieved guideline evidence passages and a question, and outputs a Chinese answer citing 「《Document》 page N」; at inference it is paired with the retrieval service and the prompt template in `rag/ask.py`.
>
> The 4B version is the default deployment, using about 9 GB VRAM; the 0.6B version runs on CPU.

Key changes: start with "this is + object + base model", then input/output and pairing, then resource usage.

## 6. Report / survey conclusion

**Before**

> In summary, the method has obvious advantages and broad prospects; it is worth promoting and should be deployed as soon as possible.

**After**

> Results on 350 real questions: document-level Recall@10 is 0.906 and MRR@10 is 0.637; adding bge-reranker-v2-m3 reranking raises MRR@10 to 0.721 with Recall@10 at 0.891 (same scope for both).
>
> Unmet target: MRR@10 target 0.75, current 0.70. Missing measurement: assertion-level grounding. Suggested next step: add that metric first, then jointly search rerank pool size and Stage1 document count.

Key changes: replace "obvious advantages / broad prospects" with numbers and comparisons; recommendations state prerequisites and order, not slogan conclusions.

## 7. Technical design opening

**Before**

> To build an advanced, scalable intelligent knowledge-base platform, we designed the following architecture using mainstream industry technologies, with significant advantages such as high availability, scalability and low cost.

**After**

> This design describes a locally deployed guideline QA system: the user enters a question, the system retrieves evidence from 116 guidelines and returns an answer with citations; when the retrieval score is below threshold it refuses directly without calling the generation model.
>
> The system has four parts: corpus and chunking, hybrid retrieval and reranking, generation model (Qwen3-4B + LoRA), citation verification and the web UI. Sections 1–4 describe the input, output and constraints of each part.

Key changes: remove "build / advanced / significant advantages"; first sentence defines object and boundary, second states composition and document structure.
