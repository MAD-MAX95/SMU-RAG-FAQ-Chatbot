# SMU RAG Chatbot – Test Report

## 1. Test Objective

The objective of testing is to evaluate the accuracy, reliability, and performance of the SMU RAG-based chatbot. Testing focuses on document retrieval, answer generation, similarity threshold validation, source citations, and fallback handling.

## 2. Testing Methodology

The chatbot was tested using 10 different questions covering:

- Direct FAQ questions.
- Paraphrased questions.
- International student and co-op information.
- University admission and residence information.
- Questions with unavailable information.
- Unrelated questions outside the dataset.

The system retrieves relevant FAQ documents using semantic similarity and generates answers using the retrieved context. When relevant information is unavailable, the chatbot returns a predefined fallback response.

## 3. Test Results

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| T01 | Application timing | Retrieve correct application information | Pass |
| T02 | International student admission requirements | Return fallback when information is unavailable | Pass |
| T03 | University ranking | Return fallback when information is unavailable | Pass |
| T04 | International students working during co-op | Retrieve relevant co-op information | Pass |
| T05 | Hiring international students | Provide relevant information with citations | Pass |
| T06 | Employer paperwork requirements | Retrieve relevant employer documentation information | Pass |
| T07 | Residence application | Retrieve residence application instructions | Pass |
| T08 | Academic Calendar | Retrieve relevant Academic Calendar information | Pass |
| T09 | Course selection | Retrieve relevant course selection guidance | Pass |
| T10 | Unrelated weather question | Return fallback response | Pass |

## 4. Evaluation Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 10 |
| Passed | 10 |
| Failed | 0 |
| Pass Percentage | 100% |
| Relevant Retrieval Cases | 8 |
| Correct Fallback Cases | 2 |

**Pass Percentage = (Passed Test Cases / Total Test Cases) × 100**

**Pass Percentage = (10 / 10) × 100 = 100%**

## 5. Key Observations

- The chatbot successfully retrieves relevant FAQ documents for direct and paraphrased questions.
- Semantic search helps identify related questions even when the wording differs from the original dataset.
- The similarity threshold prevents irrelevant documents from being used to generate unsupported answers.
- Source citations help users identify the FAQ documents supporting generated responses.
- The fallback mechanism handles questions that cannot be answered using the provided dataset.

## 6. Known Limitations

- Answer quality depends on the completeness and quality of the FAQ dataset.
- Complex or ambiguous questions may produce less relevant retrieval results.
- LLM response generation depends on the availability of the configured API provider.
- The chatbot cannot reliably answer questions outside the provided dataset.

## 7. Conclusion

The SMU RAG chatbot successfully completed all 10 evaluation test cases. It demonstrated relevant document retrieval, context-grounded answer generation, source citation, and fallback handling for unavailable information.

The evaluation indicates that the chatbot meets the core functional requirements of the assignment.