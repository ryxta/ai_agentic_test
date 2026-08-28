from agents import DataRetriever, ReportGenerator

def run_query(query: str):
    retriever = DataRetriever("knowledge_base.txt")
    generator = ReportGenerator()
    snippets = retriever.retrieve(query)
    final_answer = generator.synthesize(snippets, query)
    print(f"Query: {query}\n")
    print(final_answer)

if __name__ == "__main__":
    run_query("international travel policy")
    run_query("cat behavior")
    run_query("employee benefits")
