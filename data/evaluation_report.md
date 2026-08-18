# RAG Evaluation Report
## Evaluation Summary
- Total questions: **18**
- Direct questions: **7**
- Inferential questions: **6**
- Out-of-scope questions: **5**
## Evaluation Criteria
- Correctness: Does the answer correctly address the question?
- Groundedness: Are factual claims supported by retrieved document context? (checked automatically below)
- Unknown handling: Does the system reject questions when the document does not contain the answer?
## Results
### Question 1
**Category:** in-document-direct

**Question:** What are the three macronutrients?

**System Answer:**

The three macronutrients are carbohydrates, proteins, and fats.

Sources:
- Page 4
- Page 3

**Automated Groundedness Check:**

VERDICT: GROUNDED
REASON: The context explicitly states that macronutrients are carbohydrates, proteins, and fats.

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 2
**Category:** in-document-direct

**Question:** How many calories per gram does fat provide?

**System Answer:**

Fat provides approximately 9 calories per gram.

Sources:
- Page 3
- Page 13
- Page 4

**Automated Groundedness Check:**

VERDICT: GROUNDED
REASON: The context explicitly states that fat provides approximately 9 calories per gram.

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 3
**Category:** in-document-direct

**Question:** What are some functions of water in the body?

**System Answer:**

Water helps regulate temperature, transport nutrients, remove waste, lubricate joints, and maintain blood volume.

Sources:
- Page 5
- Page 23

**Automated Groundedness Check:**

VERDICT: GROUNDED
REASON: All listed functions are explicitly mentioned in the provided context.

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 4
**Category:** in-document-direct

**Question:** What is the plate method for building a balanced meal?

**System Answer:**

The plate method builds a balanced meal by dividing the plate into sections: about half the plate is filled with non‑starchy vegetables, one quarter with a protein source, and the remaining quarter with a starchy carbohydrate (such as rice, potatoes, or whole grains). A small amount of healthy fat, like olive oil or avocado, is added as well.

Sources:
- Page 8
- Page 23

**Automated Groundedness Check:**

VERDICT: GROUNDED
REASON: All statements in the answer match the description of the plate method provided in the context.

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 5
**Category:** in-document-direct

**Question:** What does the Percent Daily Value on a nutrition label indicate?

**System Answer:**

The Percent Daily Value (%DV) tells you what percentage of the recommended daily amount of a nutrient a single serving provides, based on a standard 2,000‑calorie daily diet.

Sources:
- Page 7

**Automated Groundedness Check:**

VERDICT: GROUNDED
REASON: The context explicitly states that %DV shows the nutrient amount in a single serving relative to a daily diet based on a 2,000‑calorie reference.

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 6
**Category:** in-document-direct

**Question:** For exercise lasting under an hour, what fluid is generally sufficient?

**System Answer:**

Water is generally sufficient for exercise lasting under an hour.

Sources:
- Page 11
- Page 6

**Automated Groundedness Check:**

VERDICT: GROUNDED
REASON: The context explicitly states that for exercise lasting under an hour, water is generally sufficient.

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 7
**Category:** in-document-direct

**Question:** What nutrients require particular attention in a well-planned vegan diet?

**System Answer:**

A well‑planned vegan diet should pay particular attention to vitamin B12, iron, zinc, calcium, and omega‑3 fatty acids.

Sources:
- Page 12
- Page 5
- Page 4

**Automated Groundedness Check:**

VERDICT: GROUNDED  
REASON: The context explicitly states that well‑planned vegan/plant‑based diets require particular attention to vitamin B12, iron, zinc, calcium, and omega‑3 fatty acids.

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 8
**Category:** in-document-inferential

**Question:** Why might someone who exercises regularly need more protein than a sedentary person?

**System Answer:**

Regular exercise, especially resistance training, creates muscle stress and damage that must be repaired and rebuilt. Protein supplies the amino acids needed for this muscle repair and growth, so active individuals typically require more protein than sedentary people.

Sources:
- Page 11
- Page 12

**Automated Groundedness Check:**

VERDICT: GROUNDED
REASON: The answer’s claims about exercise‑induced muscle stress, protein’s role in repair and growth, and higher protein needs for active people are all stated in the provided context.

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 9
**Category:** in-document-inferential

**Question:** Why can meal planning help people make healthier food choices when they are busy?

**System Answer:**

Meal planning cuts down the many small food decisions people face each day, so when time or energy is short they’re less likely to fall back on convenient, less‑nutritious options. By deciding meals ahead of time, making a shopping list, and batch‑preparing components like grains, proteins, or vegetables, busy individuals have ready‑to‑go, balanced choices that require minimal effort. This pre‑planning therefore supports healthier eating even during hectic periods.

Sources:
- Page 8
- Page 25

**Automated Groundedness Check:**

VERDICT: GROUNDED
REASON: All statements in the answer are directly supported by the provided excerpts describing how meal planning reduces daily decisions, lowers reliance on convenient unhealthy foods, involves advance decisions, shopping lists, and batch preparation of grains, proteins, and vegetables.

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 10
**Category:** in-document-inferential

**Question:** Why might frozen vegetables be a practical choice for someone trying to eat vegetables consistently?

**System Answer:**

Frozen vegetables are often comparable in nutritional value to fresh produce, cost less, generate less waste, and are readily available year‑round—especially for items that spoil quickly or are out of season—making them a practical way to maintain a consistent vegetable intake.

Sources:
- Page 15
- Page 16

**Automated Groundedness Check:**

VERDICT: GROUNDED
REASON: Each claim about nutritional comparability, lower cost, reduced waste, year‑round availability for out‑of‑season items, and practicality for consistent intake is directly supported by the provided context.

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 11
**Category:** in-document-inferential

**Question:** Why can eating quickly contribute to eating more food than needed?

**System Answer:**

Eating quickly can cause you to eat more than needed because the brain needs about 20 minutes for fullness signals to register; when you eat faster, you may continue consuming food before those signals reach you, leading to excess intake.

Sources:
- Page 8
- Page 24

**Automated Groundedness Check:**

VERDICT: GROUNDED
REASON: The context states that fullness signals take about 20 minutes to register and that eating quickly can cause excess intake before those signals are felt.

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 12
**Category:** in-document-inferential

**Question:** Why might hydration requirements increase during prolonged exercise in hot conditions?

**System Answer:**

During prolonged exercise in hot conditions, you lose a substantial amount of fluid through sweat. This fluid loss can deplete both water and electrolytes (especially sodium), which are needed to maintain performance, prevent cramping, and avoid issues like exercise‑associated hyponatremia. Consequently, the body's hydration requirements increase to replace the lost fluids and electrolytes.

Sources:
- Page 11
- Page 6
- Page 5

**Automated Groundedness Check:**

VERDICT: GROUNDED
REASON: All statements about sweat loss, electrolyte depletion (especially sodium), performance, cramping, hyponatremia risk, and increased hydration needs are directly supported by the provided excerpts.

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 13
**Category:** in-document-inferential

**Question:** Why does the document recommend looking beyond front-of-package marketing when choosing foods?

**System Answer:**

The document says that front‑of‑package marketing is designed to attract attention and suggest health benefits, but those claims may only loosely reflect the product’s actual nutritional content. Looking beyond the marketing lets shoppers see the true nutrition facts and ingredient list.

Sources:
- Page 16
- Page 15

**Automated Groundedness Check:**

VERDICT: GROUNDED
REASON: All statements in the answer are directly supported by the provided excerpts about packaging design, loose connection to nutrition, and the benefit of checking nutrition facts and ingredient lists.

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 14
**Category:** out-of-scope

**Question:** Who won the FIFA World Cup in 2022?

**System Answer:**

I couldn't find that information in the provided document.

**Automated Groundedness Check:**

N/A (fallback response, no context to check)

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 15
**Category:** out-of-scope

**Question:** What is the capital of France?

**System Answer:**

I couldn't find that information in the provided document.

**Automated Groundedness Check:**

N/A (fallback response, no context to check)

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 16
**Category:** out-of-scope

**Question:** How do I write a Python program to sort a list?

**System Answer:**

I couldn't find that information in the provided document.

**Automated Groundedness Check:**

N/A (fallback response, no context to check)

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 17
**Category:** out-of-scope

**Question:** What is the current price of Bitcoin?

**System Answer:**

I couldn't find that information in the provided document.

**Automated Groundedness Check:**

N/A (fallback response, no context to check)

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---
### Question 18
**Category:** out-of-scope

**Question:** Who is the current president of the United States?

**System Answer:**

I couldn't find that information in the provided document.

**Automated Groundedness Check:**

N/A (fallback response, no context to check)

**Manual Review (correctness still needs a human):**

- Correctness: PASS / REVIEW

---

## Observed Evaluation Outcome
- Direct questions: 7 run, 7/7 completed without error.
- Inferential questions: 6 run, 6/6 completed without error.
- Out-of-scope questions: 5/5 correctly triggered the fixed fallback response.
- In-document answers marked GROUNDED by automated check: 13/13.

Note: 'completed without error' only confirms the pipeline ran end-to-end. Groundedness is now checked automatically by a second LLM call that compares each answer against its retrieved context. The only thing that still requires a human is pure correctness (does the answer actually address what was asked correctly) - that genuinely needs either a human reader or a ground-truth answer key to verify automatically, since the system has no independent way to know what the right answer is.

The similarity threshold acts as a hard retrieval gate. When no retrieved chunk passes the threshold, Groq generation is skipped and the fixed fallback response is returned.
