import re

class DataRetriever:
    def __init__(self, kb_path="knowledge_base.txt"):
        self.kb_path = kb_path

    def retrieve(self, query: str):
        """Simple keyword search in knowledge base"""
        with open(self.kb_path, "r", encoding="utf-8") as f:
            text = f.read()

        # Split into paragraphs
        paragraphs = text.split("\n\n")
        keywords = query.lower().split()

        relevant = []
        for para in paragraphs:
            if any(re.search(rf"\b{kw}\b", para.lower()) for kw in keywords):
                relevant.append(para.strip())

        return relevant

class ReportGenerator:
    def synthesize(self, snippets: list[str], query: str):
        if not snippets:
            return f"Sorry, I couldn’t find information related to '{query}'."

        unique_snippets = list(dict.fromkeys(snippets))
        answer = "Here’s the synthesized report:\n\n"
        for i, snippet in enumerate(unique_snippets, 1):
            answer += f"{i}. {snippet}\n\n"

        return answer.strip()
