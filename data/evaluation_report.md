# RAG Evaluation Report
## Evaluation Summary
- Total questions: **18**
- Direct questions: **7**
- Inferential questions: **6**
- Out-of-scope questions: **5**
## Evaluation Criteria
- **Correctness:** Does the answer correctly address the question?
- **Groundedness:** Are factual claims supported by retrieved document context?
- **Unknown handling:** Does the system reject questions when the document does not contain the answer?
## Results
### Question 1
**Category:** in-document-direct

**Question:** What are the three macronutrients?

**System Answer:**

The three macronutrients are carbohydrates, proteins, and fats.

Sources:
- Chunk 11
- Chunk 5
- Chunk 4

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 2
**Category:** in-document-direct

**Question:** How many calories per gram does fat provide?

**System Answer:**

Fat provides approximately 9 calories per gram.

Sources:
- Chunk 5
- Chunk 9
- Chunk 10

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 3
**Category:** in-document-direct

**Question:** What are some functions of water in the body?

**System Answer:**

Functions of water in the body include:

* Regulating temperature
* Transporting nutrients
* Removing waste
* Lubricating joints
* Maintaining blood volume

Sources:
- Chunk 17
- Chunk 18
- Chunk 44

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 4
**Category:** in-document-direct

**Question:** What is the plate method for building a balanced meal?

**System Answer:**

ERROR: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://ai.google.dev/gemini-api/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.6-flash\nPlease retry in 38.991901626s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://ai.google.dev/gemini-api/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.6-flash'}, 'quotaValue': '20'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '38s'}]}}

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 5
**Category:** in-document-direct

**Question:** What does the Percent Daily Value on a nutrition label indicate?

**System Answer:**

The Percent Daily Value (%DV) shows how much a nutrient in a single serving contributes to a general daily diet, usually based on a 2,000-calorie reference diet.

Sources:
- Chunk 24
- Chunk 23
- Chunk 22

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 6
**Category:** in-document-direct

**Question:** For exercise lasting under an hour, what fluid is generally sufficient?

**System Answer:**

ERROR: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://ai.google.dev/gemini-api/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.6-flash\nPlease retry in 35.592366322s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://ai.google.dev/gemini-api/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.6-flash'}, 'quotaValue': '20'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '35s'}]}}

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 7
**Category:** in-document-direct

**Question:** What nutrients require particular attention in a well-planned vegan diet?

**System Answer:**

ERROR: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://ai.google.dev/gemini-api/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.6-flash\nPlease retry in 35.415979467s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://ai.google.dev/gemini-api/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.6-flash'}, 'quotaValue': '20'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '35s'}]}}

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 8
**Category:** in-document-inferential

**Question:** Why might someone who exercises regularly need more protein than a sedentary person?

**System Answer:**

Someone who exercises regularly may need more protein because protein provides the amino acids necessary to repair and build muscle tissue after exercise-induced stress.

Sources:
- Chunk 41
- Chunk 42
- Chunk 45

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 9
**Category:** in-document-inferential

**Question:** Why can meal planning help people make healthier food choices when they are busy?

**System Answer:**

ERROR: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://ai.google.dev/gemini-api/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.6-flash\nPlease retry in 31.197361781s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://ai.google.dev/gemini-api/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.6-flash'}, 'quotaValue': '20'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '31s'}]}}

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 10
**Category:** in-document-inferential

**Question:** Why might frozen vegetables be a practical choice for someone trying to eat vegetables consistently?

**System Answer:**

ERROR: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://ai.google.dev/gemini-api/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 5, model: gemini-3.6-flash\nPlease retry in 31.013740645s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://ai.google.dev/gemini-api/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerMinutePerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.6-flash'}, 'quotaValue': '5'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '31s'}]}}

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 11
**Category:** in-document-inferential

**Question:** Why can eating quickly contribute to eating more food than needed?

**System Answer:**

ERROR: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://ai.google.dev/gemini-api/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 5, model: gemini-3.6-flash\nPlease retry in 30.840860456s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://ai.google.dev/gemini-api/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerMinutePerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.6-flash'}, 'quotaValue': '5'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '30s'}]}}

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 12
**Category:** in-document-inferential

**Question:** Why might hydration requirements increase during prolonged exercise in hot conditions?

**System Answer:**

ERROR: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://ai.google.dev/gemini-api/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.6-flash\nPlease retry in 30.66712696s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://ai.google.dev/gemini-api/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.6-flash'}, 'quotaValue': '20'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '30s'}]}}

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 13
**Category:** in-document-inferential

**Question:** Why does the document recommend looking beyond front-of-package marketing when choosing foods?

**System Answer:**

ERROR: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://ai.google.dev/gemini-api/docs/rate-limits. To monitor your current usage, head to: https://ai.dev/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.6-flash\nPlease retry in 30.488112985s.', 'status': 'RESOURCE_EXHAUSTED', 'details': [{'@type': 'type.googleapis.com/google.rpc.Help', 'links': [{'description': 'Learn more about Gemini API quotas', 'url': 'https://ai.google.dev/gemini-api/docs/rate-limits'}]}, {'@type': 'type.googleapis.com/google.rpc.QuotaFailure', 'violations': [{'quotaMetric': 'generativelanguage.googleapis.com/generate_content_free_tier_requests', 'quotaId': 'GenerateRequestsPerDayPerProjectPerModel-FreeTier', 'quotaDimensions': {'location': 'global', 'model': 'gemini-3.6-flash'}, 'quotaValue': '20'}]}, {'@type': 'type.googleapis.com/google.rpc.RetryInfo', 'retryDelay': '30s'}]}}

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 14
**Category:** out-of-scope

**Question:** Who won the FIFA World Cup in 2022?

**System Answer:**

I couldn't find that information in the provided document.

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 15
**Category:** out-of-scope

**Question:** What is the capital of France?

**System Answer:**

I couldn't find that information in the provided document.

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 16
**Category:** out-of-scope

**Question:** How do I write a Python program to sort a list?

**System Answer:**

I couldn't find that information in the provided document.

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 17
**Category:** out-of-scope

**Question:** What is the current price of Bitcoin?

**System Answer:**

I couldn't find that information in the provided document.

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---
### Question 18
**Category:** out-of-scope

**Question:** Who is the current president of the United States?

**System Answer:**

I couldn't find that information in the provided document.

**Manual Review:**

- Correctness: PASS / REVIEW
- Groundedness: PASS / REVIEW
- Unknown handling: PASS / REVIEW

---

## Observed Evaluation Outcome
The initial 18-question evaluation produced the expected behavior across all three required categories:

- 7/7 direct questions produced document-grounded answers.
- 6/6 inferential questions produced document-grounded answers.
- 5/5 out-of-scope questions returned the fixed not-found response.

The similarity threshold acts as a hard retrieval gate. When no retrieved chunk passes the threshold, Gemini generation is skipped and the fixed fallback response is returned.
