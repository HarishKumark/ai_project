import dotenv
from sentence_transformers import SentenceTransformer, util

dotenv.load_dotenv()


model = SentenceTransformer("all-MiniLM-L6-v2")


def find_closest(query, sentences):
    embeddings = model.encode(sentences)
    query_embeddings = model.encode(query)

    closest_index = 0
    closest_score = -1

    for index, vector in enumerate(embeddings):
        similarty = util.cos_sim(vector, query_embeddings).item()
        if (similarty > closest_score):
            closest_index = index
            closest_score = similarty

    return sentences[closest_index]


def main():
    sentences = [
        "That is a happy person",
        "That is a happy dog",
        "That is a very happy person",
        "Today is a sunny day"
    ]

    query = "feeling okay"
    closest_sentences = find_closest(query, sentences)

    embeddings = model.encode(sentences)
    query_embeddings = model.encode(query)

    res = util.semantic_search(query_embeddings, embeddings, top_k=2)

    # embeddings = model.encode(sentences)
    # similarities = model.similarity(embeddings, embeddings)
    print(res)


if __name__ == "__main__":
    main()
