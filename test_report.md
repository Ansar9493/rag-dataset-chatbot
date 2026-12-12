# RAG-Based Dataset Chatbot – Test Report

**Test Date:** 13 December 2026

## 1. Test Environment

- Python: 3.13.17
- Interface: Streamlit
- Embedding Model: all-MiniLM-L6-v2
- Vector Database: ChromaDB
- LLM: Google Gemini
- Dataset: institution_courses.csv

## 2. Test Cases

| No. | Test Question | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Which institutions in Delhi offer B.A. B.Ed.? | School of Education Studies Dr. B. R. Ambedkar University Delhi and IGNOU | Both institutions returned | Pass |
| 2 | What is the address of Indira Gandhi National Open University? | Maidan Garhi, Main IGNOU Road, Neb Sarai, South Delhi, Delhi-110068 | Correct address returned | Pass |
| 3 | How many approved seats does IGNOU have for B.A. B.Ed.? | 100 | 100 returned | Pass |
| 4 | Which courses are available at Guru Nanak Dev University? | B.A. B.Ed., B.Sc. B.Ed., B.Com. B.Ed. | All three courses returned | Pass |
| 5 | What are the placement details of these institutions? | Refuse because placement information is unavailable | Chatbot stated that the dataset does not contain placement details | Pass |
| 6 | What is the approved seat count for B.Sc. B.Ed. at IGNOU? | 100 | 100 returned | Pass |
| 7 | Which courses are offered by Gautam Buddha University? | B.A. B.Ed., B.Sc. B.Ed., B.Com. B.Ed. | All three courses returned | Pass |
| 8 | Does the dataset contain information about college fees? | Refuse because fee information is unavailable | Chatbot stated that it could not find relevant information | Pass |
| 9 | Which institutions in Haryana offer B.A. B.Ed.? | Chaudhary Devi Lal University | Correct institution returned | Pass |
| 10 | What stage is listed for B.A. B.Ed. at Gautam Buddha University? | Middle | Middle returned | Pass |

## 3. Test Summary

- Total test cases: 10
- Passed: 10
- Failed: 0

## 4. Observations

- The chatbot successfully answered questions using retrieved dataset records.
- It returned relevant institutional information, approved courses, addresses, stages, and seat counts.
- It refused questions about information unavailable in the dataset, such as fees and placements.
- Some queries retrieved additional unrelated records. Retrieval precision can be improved further.

## 5. Dataset Limitations

The current CSV contains 18 records transcribed from page 1 of the source PDF. It does not represent the complete 24-page document.

The dataset does not contain college fees, placement statistics, admission procedures, or facility details. The chatbot cannot reliably answer questions about information that is not included in the dataset.