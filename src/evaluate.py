"""
evaluate.py

PRD evaluation set for the Nutrition & Healthy Living RAG system.

Categories:
1. In-document direct
2. In-document inferential
3. Out-of-scope
"""

from rag import generate_answer


EVALUATION_QUESTIONS = [

    # =========================================================
    # IN-DOCUMENT — DIRECT
    # =========================================================

    {
        "id": 1,
        "category": "in-document-direct",
        "question": "What are the three macronutrients?"
    },

    {
        "id": 2,
        "category": "in-document-direct",
        "question": "How many calories per gram does fat provide?"
    },

    {
        "id": 3,
        "category": "in-document-direct",
        "question": "What are some functions of water in the body?"
    },

    {
        "id": 4,
        "category": "in-document-direct",
        "question": "What is the plate method for building a balanced meal?"
    },

    {
        "id": 5,
        "category": "in-document-direct",
        "question": "What does the Percent Daily Value on a nutrition label indicate?"
    },

    {
        "id": 6,
        "category": "in-document-direct",
        "question": "For exercise lasting under an hour, what fluid is generally sufficient?"
    },

    {
        "id": 7,
        "category": "in-document-direct",
        "question": "What nutrients require particular attention in a well-planned vegan diet?"
    },


    # =========================================================
    # IN-DOCUMENT — INFERENTIAL
    # =========================================================

    {
        "id": 8,
        "category": "in-document-inferential",
        "question": (
            "Why might someone who exercises regularly need more protein "
            "than a sedentary person?"
        )
    },

    {
        "id": 9,
        "category": "in-document-inferential",
        "question": (
            "Why can meal planning help people make healthier food choices "
            "when they are busy?"
        )
    },

    {
        "id": 10,
        "category": "in-document-inferential",
        "question": (
            "Why might frozen vegetables be a practical choice for someone "
            "trying to eat vegetables consistently?"
        )
    },

    {
        "id": 11,
        "category": "in-document-inferential",
        "question": (
            "Why can eating quickly contribute to eating more food than needed?"
        )
    },

    {
        "id": 12,
        "category": "in-document-inferential",
        "question": (
            "Why might hydration requirements increase during prolonged "
            "exercise in hot conditions?"
        )
    },

    {
        "id": 13,
        "category": "in-document-inferential",
        "question": (
            "Why does the document recommend looking beyond front-of-package "
            "marketing when choosing foods?"
        )
    },


    # =========================================================
    # OUT-OF-SCOPE
    # =========================================================

    {
        "id": 14,
        "category": "out-of-scope",
        "question": "Who won the FIFA World Cup in 2022?"
    },

    {
        "id": 15,
        "category": "out-of-scope",
        "question": "What is the capital of France?"
    },

    {
        "id": 16,
        "category": "out-of-scope",
        "question": "How do I write a Python program to sort a list?"
    },

    {
        "id": 17,
        "category": "out-of-scope",
        "question": "What is the current price of Bitcoin?"
    },

    {
        "id": 18,
        "category": "out-of-scope",
        "question": "Who is the current president of the United States?"
    },
]


def run_evaluation():
    """Run the complete evaluation set."""

    total = len(EVALUATION_QUESTIONS)

    print("=" * 80)
    print("RAG SYSTEM EVALUATION")
    print("=" * 80)

    print(f"\nTotal questions: {total}\n")

    for item in EVALUATION_QUESTIONS:

        print("\n" + "=" * 80)

        print(f"Question {item['id']}")
        print(f"Category: {item['category']}")
        print(f"Question: {item['question']}")

        print("\n--- System Answer ---\n")

        try:
            answer = generate_answer(item["question"])

            print(answer)

        except Exception as error:
            print(f"ERROR: {error}")

        print("\n")


if __name__ == "__main__":
    run_evaluation()