"""
evaluation_report.py

Creates a simple PRD evaluation report for the
Nutrition & Healthy Living RAG system.
"""

from pathlib import Path

from evaluate import EVALUATION_QUESTIONS
from rag import generate_answer, check_groundedness, NOT_FOUND_MESSAGE


OUTPUT_FILE = Path("data/evaluation_report.md")


def run_evaluation():
    results = []

    print("=" * 80)
    print("GENERATING PRD EVALUATION REPORT")
    print("=" * 80)

    for item in EVALUATION_QUESTIONS:
        print(f"\nRunning Question {item['id']}/{len(EVALUATION_QUESTIONS)}...")

        try:
            answer, context = generate_answer(item["question"])

            if answer != NOT_FOUND_MESSAGE and context:
                print("  Checking groundedness...")
                groundedness_check = check_groundedness(item["question"], answer, context)
            else:
                groundedness_check = "N/A (fallback response, no context to check)"

            results.append({
                "id": item["id"],
                "category": item["category"],
                "question": item["question"],
                "answer": answer,
                "groundedness_check": groundedness_check,
                "status": "Completed",
            })

        except Exception as error:
            results.append({
                "id": item["id"],
                "category": item["category"],
                "question": item["question"],
                "answer": f"ERROR: {error}",
                "groundedness_check": "N/A (error before check could run)",
                "status": "Error",
            })

    generate_markdown_report(results)

    print("\n" + "=" * 80)
    print("Evaluation report created:")
    print(OUTPUT_FILE)
    print("=" * 80)


def generate_markdown_report(results):
    direct = [r for r in results if r["category"] == "in-document-direct"]
    inferential = [r for r in results if r["category"] == "in-document-inferential"]
    out_of_scope = [r for r in results if r["category"] == "out-of-scope"]

    out_of_scope_correct = sum(1 for r in out_of_scope if NOT_FOUND_MESSAGE in r["answer"])
    direct_completed = sum(1 for r in direct if r["status"] == "Completed")
    inferential_completed = sum(1 for r in inferential if r["status"] == "Completed")

    in_document_results = direct + inferential
    grounded_count = sum(
        1 for r in in_document_results
        if "VERDICT: GROUNDED" in r.get("groundedness_check", "")
    )

    report = []
    report.append("# RAG Evaluation Report\n")
    report.append("## Evaluation Summary\n")
    report.append(
        f"- Total questions: **{len(results)}**\n"
        f"- Direct questions: **{len(direct)}**\n"
        f"- Inferential questions: **{len(inferential)}**\n"
        f"- Out-of-scope questions: **{len(out_of_scope)}**\n"
    )

    report.append("## Evaluation Criteria\n")
    report.append(
        "- Correctness: Does the answer correctly address the question?\n"
        "- Groundedness: Are factual claims supported by retrieved document context? (checked automatically below)\n"
        "- Unknown handling: Does the system reject questions when the document does not contain the answer?\n"
    )

    report.append("## Results\n")

    for result in results:
        report.append(f"### Question {result['id']}\n")
        report.append(f"**Category:** {result['category']}\n\n")
        report.append(f"**Question:** {result['question']}\n\n")
        report.append(f"**System Answer:**\n\n{result['answer']}\n\n")
        report.append(f"**Automated Groundedness Check:**\n\n{result.get('groundedness_check', 'N/A')}\n\n")
        report.append("**Manual Review (correctness still needs a human):**\n\n- Correctness: PASS / REVIEW\n")
        report.append("\n---\n")

    report.append("\n## Observed Evaluation Outcome\n")

    line1 = f"- Direct questions: {len(direct)} run, {direct_completed}/{len(direct)} completed without error.\n"
    line2 = f"- Inferential questions: {len(inferential)} run, {inferential_completed}/{len(inferential)} completed without error.\n"
    line3 = f"- Out-of-scope questions: {out_of_scope_correct}/{len(out_of_scope)} correctly triggered the fixed fallback response.\n"
    line4 = f"- In-document answers marked GROUNDED by automated check: {grounded_count}/{len(in_document_results)}.\n\n"
    note = (
        "Note: 'completed without error' only confirms the pipeline ran end-to-end. "
        "Groundedness is now checked automatically by a second LLM call that compares "
        "each answer against its retrieved context. The only thing that still requires "
        "a human is pure correctness (does the answer actually address what was asked "
        "correctly) - that genuinely needs either a human reader or a ground-truth "
        "answer key to verify automatically, since the system has no independent way "
        "to know what the right answer is.\n"
    )

    report.append(line1 + line2 + line3 + line4 + note)

    report.append(
        "\nThe similarity threshold acts as a hard retrieval gate. "
        "When no retrieved chunk passes the threshold, Groq generation "
        "is skipped and the fixed fallback response is returned.\n"
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text("".join(report), encoding="utf-8")


if __name__ == "__main__":
    run_evaluation()