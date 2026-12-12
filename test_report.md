# RAG-Based Dataset Chatbot – Test Report

**Test Date:** 13 December 2026

## 1. Test Environment

- Python: 3.13.17
- Interface: Streamlit
- Embedding Model: all-MiniLM-L6-v2
- Vector Database: ChromaDB
- LLM: Google Gemini
- Dataset: institution_courses.csv
- Dataset Records: 18
- Source Coverage: Page 1 of the 24-page source PDF

## 2. Factual Testing

| No. | Test Question | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Which institutions in Delhi offer B.A. B.Ed.? | School of Education Studies Dr. B. R. Ambedkar University Delhi and IGNOU | Both institutions returned | Pass |
| 2 | What is the address of Indira Gandhi National Open University? | Maidan Garhi, Main IGNOU Road, Neb Sarai, South Delhi, Delhi-110068 | Correct address returned | Pass |
| 3 | How many approved seats does IGNOU have for B.A. B.Ed.? | 100 | 100 returned | Pass |
| 4 | Which courses are available at Guru Nanak Dev University? | B.A. B.Ed., B.Sc. B.Ed. and B.Com. B.Ed. | All three courses returned | Pass |
| 5 | What is the approved seat count for B.Sc. B.Ed. at IGNOU? | 100 | 100 returned | Pass |
| 6 | Which courses are offered by Gautam Buddha University? | B.A. B.Ed., B.Sc. B.Ed. and B.Com. B.Ed. | All three courses returned | Pass |
| 7 | Which institutions in Haryana offer B.A. B.Ed.? | Chaudhary Devi Lal University | Correct institution returned | Pass |
| 8 | What stage is listed for B.A. B.Ed. at Gautam Buddha University? | Middle | Middle returned | Pass |

## 3. Paraphrased Question Testing

| No. | Original Question | Paraphrased Question | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| 9 | Which institutions in Delhi offer B.A. B.Ed.? | Can you list the Delhi institutions providing the Bachelor of Arts and Bachelor of Education integrated course? | Same relevant Delhi institutions | Chatbot returned answers to both questions; exact paraphrased response was not retained | Pass – answer returned |
| 10 | What is the approved seat count for B.A. B.Ed. at IGNOU? | How many students can be admitted to the B.A. B.Ed. course at Indira Gandhi National Open University? | 100 approved seats | Chatbot returned answers to both questions; exact paraphrased response was not retained | Pass – answer returned |

## 4. Out-of-Dataset Testing

| No. | Test Question | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | What are the placement details of these institutions? | Fallback because placement data is unavailable | Chatbot stated that the dataset does not contain placement details | Pass |
| 2 | Does the dataset contain information about college fees? | Fallback because fee data is unavailable | Chatbot stated that it could not find relevant information | Pass |
| 3 | What is the weather today near Gautam Buddha University? | Fallback because weather data is unavailable | Chatbot stated that the dataset does not contain the information | Pass |
| 4 | Does IGNOU provide hostel facilities? | Fallback because hostel information is unavailable | Chatbot stated that it could not find relevant information in the available dataset | Pass |
| 5 | What scholarships are available at Guru Nanak Dev University? | Fallback because scholarship information is unavailable | Chatbot stated that the dataset does not contain scholarship information | Pass |
| 6 | What is the admission procedure for B.A. B.Ed.? | Fallback because admission procedure is unavailable | Chatbot stated that the dataset does not contain admission procedure information | Pass |

## 5. Retrieval Testing

The chatbot was tested to check whether relevant institution and course records were retrieved.

- Relevant records were retrieved for factual questions about institutions, courses, stages and approved seats.
- State and course filters were used where matching terms were identified in the question.
- Some queries also retrieved unrelated records.
- Retrieval precision needs further improvement.

## 6. Grounding Testing

**Test Question:** What is the approved seat count for B.A. B.Ed. at IGNOU?

**Expected Answer:** 100 approved seats.

**Actual Answer:** 100 approved seats.

The retrieved results included the IGNOU B.A. B.Ed. record with 100 approved seats. The generated answer was supported by this retrieved record.

However, other unrelated records were also retrieved. This demonstrates that the answer was supported by a relevant source, while retrieval precision was not perfect.

## 7. Dataset Integrity

A dataset integrity check was performed using Pandas.

- Total records: 18
- Exact duplicate rows: 0
- Missing values: 0

These checks confirm that the CSV has no exact duplicate rows or missing cells. They do not independently verify every transcribed value against the source PDF.

## 8. Test Summary

- Factual test cases: 8
- Paraphrased question pairs: 2
- Out-of-dataset test questions: 6
- Retrieval testing: Performed
- Grounding testing: Performed

The chatbot successfully answered the tested factual questions and returned fallback responses for the tested unsupported questions. Paraphrased questions also received answers.

## 9. Observations and Limitations

- The chatbot can retrieve institutional information and generate answers using the available dataset.
- It displays retrieved source records and similarity scores in the Streamlit interface.
- It handles tested unsupported questions with fallback responses.
- Some queries retrieve additional unrelated records, so retrieval precision can be improved.
- The current dataset contains only 18 records transcribed from page 1 of the 24-page source PDF. It does not represent the complete source document.
- The dataset does not contain fees, placement statistics, admission procedures, hostel facilities, scholarships or weather information.
- The chatbot should be considered a working prototype rather than a production-ready system.

## 10. Conclusion

The RAG-based dataset chatbot was implemented and tested using Python, Sentence Transformers, ChromaDB, Google Gemini and Streamlit.

The tests demonstrate that the application can retrieve relevant dataset information, generate context-based answers and return fallback responses for tested questions outside the dataset.

Further improvements can be made to dataset coverage, retrieval precision and evaluation depth.