from flask import Flask, render_template, request, jsonify

from rag_chain import rag_chain

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():

    print("=" * 50)
    print("POST /ask received")

    data = request.get_json()

    question = data.get("question")

    print("Question:", question)

    if not question:
        return jsonify({"error": "Question cannot be empty."}), 400

    try:

        print("Invoking RAG chain...")

        result = rag_chain.invoke(question)

        print("RAG chain completed")

        answer = result["answer"]

        documents = result["context"]

        pages = sorted(
            {
                doc.metadata.get("page", 0) + 1
                for doc in documents
            }
        )

        print("Returning response")

        return jsonify(
            {
                "answer": answer,
                "sources": pages
            }
        )

    except Exception as e:

        print("ERROR:", e)

        return jsonify(
            {
                "error": str(e)
            }
        ), 500


if __name__ == "__main__":
    app.run(debug=True)