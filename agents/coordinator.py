import uuid, logging
from agents.retriever import RetrieverAgent
from agents.reader import ReaderAgent
from memory.store import MemoryStore

logger = logging.getLogger("coordinator")
memory = MemoryStore()

class Coordinator:
    def __init__(self, search_key, llm_client=None):
        self.retriever = RetrieverAgent(search_key)
        self.reader = ReaderAgent(llm_client)

    def run_workflow(self, user_query, top_k=3):
        trace_id = str(uuid.uuid4())
        logger.info(f"[{trace_id}] start workflow for: {user_query}")

        hits = self.retriever.find_papers(user_query, top_k=top_k)
        logger.info(f"[{trace_id}] retrieved {len(hits)} hits")

        summaries = []
        for h in hits:
            url = h.get("url")
            if url and url.lower().endswith(".pdf"):
                pdf = self.retriever.fetch_pdf(url)
                text = self.reader.extract_text_from_pdf(pdf)
                summ = self.reader.summarize(text)
                summaries.append({"meta": h, "summary": summ})

        for s in summaries:
            memory.save("paper_summary", s["summary"])

        combined = "\n\n".join([s["summary"] for s in summaries])
        final_summary = self.reader.summarize("Synthesize these summaries:\n" + combined)
        logger.info(f"[{trace_id}] final summary ready")
        return {"trace_id": trace_id, "final_summary": final_summary, "papers": hits}
