import chromadb


client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection(name="company_policies")


def load_policy_document(file_path: str = "data/company_policy.txt") -> str:
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def split_text_into_chunks(text: str) -> list[str]:
    sections = text.split("\n\n")
    return [section.strip() for section in sections if section.strip()]


def ingest_documents() -> None:
    text = load_policy_document()
    chunks = split_text_into_chunks(text)

    for index, chunk in enumerate(chunks):
        collection.add(
            documents=[chunk],
            ids=[f"policy-{index}"]
        )

    print(f"Ingested {len(chunks)} policy chunks.")


def search_policy(query: str, n_results: int = 2) -> list[str]:
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )

    return results["documents"][0]
