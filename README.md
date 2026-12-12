
# RAG-Based Dataset Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that answers questions using information retrieved from an institutional dataset.

## Project Overview

This project uses semantic search and a Large Language Model (LLM) to answer questions about institutions, approved courses, locations, stages, and approved seats.

The chatbot retrieves relevant records from a CSV dataset using sentence embeddings and ChromaDB, then generates an answer using Google Gemini.

It is designed to restrict answers to the retrieved dataset context and respond when requested information is unavailable.

## Features

- Load and preprocess institutional CSV data.
- Convert dataset records into text documents.
- Generate embeddings using Sentence Transformers.
- Store and retrieve documents using ChromaDB.
- Generate context-based answers using Google Gemini.
- Display retrieved source records and similarity scores.
- Provide a chat interface using Streamlit.
- Refuse questions when relevant information is not found.

## Technology Stack

- Python
- Pandas
- Sentence Transformers
- ChromaDB
- Google Gemini API
- Streamlit
- python-dotenv

## Project Structure

```text
rag-dataset-chatbot/
├── data/
│   ├── college_information.pdf
│   └── institution_courses.csv
├── screenshots/
│   ├── 01_home_page.png
│   ├── 02_factual_answer.png
│   ├── 03_paraphrased_question.png
│   ├── 04_unsupported_question.png
│   └── 05_retrieved_sources.png
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── llm.py
│   └── chatbot.py
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
└── test_report.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/Ansar9493/rag-dataset-chatbot.git
cd rag-dataset-chatbot
```

### 2. Create a virtual environment

```bash
py -3.13 -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key.

**Never upload your `.env` file or expose your API key publicly.**

### 6. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## Example Questions

- Which institutions in Delhi offer B.A. B.Ed.?
- What is the address of Indira Gandhi National Open University?
- How many approved seats does IGNOU have for B.A. B.Ed.?
- Which courses are available at Guru Nanak Dev University?
- What stage is listed for B.A. B.Ed. at Gautam Buddha University?

## Dataset Source and Limitations

The dataset is based on an official 2026–27 institutional information document.

The current CSV contains 18 records transcribed from page 1 of the source PDF. It is a limited prototype dataset, not the complete document.

The dataset includes institutional names, states, regions, addresses, approved courses, stages, approved units, and approved seats.

It does not include fees, placements, admission procedures, or facility information. The chatbot should not be expected to answer questions about those topics.

## Testing

The chatbot was tested with 10 distinct questions, including supported questions and questions about information absent from the dataset.

See [test_report.md](test_report.md) for the test cases and results.

## Future Improvements

- Expand the dataset to cover the complete source document.
- Improve retrieval precision and metadata filtering.
- Add dataset upload support.
- Improve source attribution and answer verification.
- Add more comprehensive automated tests.

## Author

Ansar Basha Gajula
