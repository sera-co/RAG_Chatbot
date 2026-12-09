# FinanceWise – Your Personal Finance Knowledge Assistant

## 1. Project Overview

FinanceWise is a Retrieval-Augmented Generation (RAG) chatbot that answers questions about personal finance using information from its knowledge base.

It helps users understand topics such as:
- Financial awareness
- Interest and compound interest
- Inflation
- Budgeting and saving
- Responsible borrowing
- Credit scores
- Financial inclusion
- Digital banking

The chatbot uses Google's Gemini API to understand questions and generate answers based only on the uploaded documents.

## 2. Technologies Used

- **Python** – Main programming language
- **Streamlit** – User interface
- **LangChain** – Connecting the different RAG components
- **Gemini API** – Text embeddings and answer generation
- **InMemoryVectorStore** – Storing and retrieving document embeddings
- **PyPDF** – Reading PDF documents

## 3. Knowledge Base Documents

FinanceWise uses two publicly available documents from the Reserve Bank of India (RBI).

| Document | Pages used | Source |
|---|---:|---|
| Financial Awareness Messages (FAME) | 16 selected pages | [Official RBI PDF](https://www.rbi.org.in/commonperson/images/FAME%20Booklet%20second%20edition/FAME%20Booklet%20English/FAME30072020.pdf) |
| Financial Literacy and Financial Inclusion – Indian Way | 16 pages | [Official RBI PDF](https://rbi.org.in/rbioecdflc2013/Downloads/FL%20and%20FI-Indian%20way.pdf) |

**Total: 32 pages**

The FAME document uses selected pages covering interest, inflation, risk, diversification, budgeting, saving, borrowing, banking and credit scores.

Both documents are stored in the `knowledge_base/` folder.

## 4. Main Features

1. **Question Answering:** Users can ask questions about personal finance.
2. **Source-Based Answers:** Answers are generated using information retrieved from the knowledge base.
3. **Source Citations:** Users can view the document name and page number used for an answer.
4. **Fallback Response:** If the answer is not available in the retrieved information, the chatbot is instructed to say: "I don't have that information in the documents."
5. **Gemini API Key Input:** Users can enter their own Gemini API key through a password-protected input.
6. **Document Upload:** Users can upload their own PDF, TXT or Markdown files.
7. **Sample Documents:** If users do not upload documents, FinanceWise uses the sample documents provided in the project.
8. **Suggested Questions:** Users can click suggested questions to get started.
9. **Clear Chat:** Users can clear their conversation.

## 5. Extra Feature

**Suggested Questions**

FinanceWise provides three suggested questions to help users get started without having to think of a question themselves.

## 6. How to Run the Project

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd lu03-rag-bot
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the environment

For Windows Git Bash:

```bash
source .venv/Scripts/activate
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Start the application

```bash
streamlit run app.py
```

### Step 6: Use FinanceWise

1. Enter your Gemini API key.
2. Click **Process Documents**.
3. Wait for the knowledge base to be processed.
4. Ask a personal finance question.
5. View the answer and its sources.

## 7. Project Structure

```text
lu03-rag-bot/
│
├── knowledge_base/
│   ├── fame_selected.pdf
│   └── rbi_2.pdf
│
├── app.py
├── rag_core.py
├── requirements.txt
├── README.md
├── tests.md
└── .gitignore
```

## 8. Security

- Users provide their own Gemini API key.
- The API key is entered through a password-protected input.
- The application does not intentionally save the API key to a file.
- The `.env` file and other private configuration files are excluded from Git using `.gitignore`.

## 9. Learning Reflection

**1. What did I learn from building this project?**

I learned how a RAG application works and how documents can be used to answer questions with the help of AI. I also learned about document loading, text splitting, embeddings, vector stores and retrieving relevant information.

**2. What was challenging while building this project?**

Understanding how the different components of a RAG application work together was challenging. I also learned how to process PDF documents, retrieve relevant information and connect the Gemini API with a Streamlit application.
