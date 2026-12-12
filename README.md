# 📚 StudyMate AI – Your Personal Study Planning Assistant

## 1. Project Overview

StudyMate AI is an AI-powered study planning assistant designed to help students organise their study schedules and prepare for exams.

It uses Google's Gemini API to understand student questions, perform calculations using custom tools, and remember information shared earlier in the conversation.

Students can use StudyMate AI to:
- Calculate the number of days remaining until an exam.
- Divide available study hours equally among different subjects.
- Get practical study tips and suggestions.
- Remember personal study preferences during a conversation.
- Get help with organising their study routines.

## 2. Technologies Used

- **Python** – Main programming language.
- **Streamlit** – User interface.
- **LangChain** – Connecting the language model with custom tools.
- **Gemini API** – AI model used to understand questions and generate responses.
- **LangChain Tools** – Creating and managing custom Python tools.

## 3. Main Features

1. **Exam Countdown:** Calculates the number of days remaining until an exam.
2. **Study Hour Allocation:** Divides available study hours equally among multiple subjects.
3. **Conversation Memory:** Remembers information shared earlier in the conversation.
4. **Study Suggestions:** Provides practical tips to improve study habits and productivity.
5. **Tool Usage Display:** Shows which tools were used to generate an answer.
6. **Out-of-Scope Handling:** Politely declines questions unrelated to studying.
7. **Invalid Input Handling:** Handles incorrect exam dates and invalid study-hour inputs.
8. **Gemini API Key Input:** Users can enter their own Gemini API key through a password-protected input.
9. **Clear Chat:** Allows users to clear their conversation and start again.

## 4. Custom Tools

StudyMate AI contains two custom tools developed specifically for study planning.

### 1. days_until

- Accepts an exam date in YYYY-MM-DD format.
- Calculates the number of days remaining until the exam.
- Handles invalid dates and past exam dates.

**Example:** If the exam is 10 days away, the tool returns the remaining number of days.

### 2. split_study_hours

- Accepts the total available study hours.
- Accepts a comma-separated list of subjects.
- Divides the available hours equally among the subjects.
- Handles invalid study hours and missing subject names.

**Example:** 6 hours divided among Maths, Physics and Computer Science gives 2 hours per subject.

### Additional Starter Tools

The project also retains two tools from the provided starter code:

- **calculator:** Performs mathematical calculations.
- **today:** Returns the current date.

## 5. Conversation Memory

StudyMate AI maintains conversation history using Streamlit session state and LangChain message objects.

This allows the assistant to remember information shared earlier in the same conversation.

For example:

- User: My favourite subject is Computer Science. Remember this.
- User: What is my favourite subject?
- Assistant: Your favourite subject is Computer Science!

The application keeps the conversation history during the active session and provides a Clear Chat option.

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

### Step 6: Use StudyMate AI

1. Open the Streamlit application in your browser.
2. Enter your Gemini API key in the sidebar.
3. Start asking study-related questions.
4. Check the Tools Used section to see which tools were called.
5. Continue the conversation to test its memory.

## 7. Project Structure

```text
lu03-rag-bot/
│
├── app.py
├── assistant_core.py
├── tools.py
├── tests.md
├── README.md
├── requirements.txt
├── .gitignore
│
├── .venv/
├── .env
├── knowledge_base/
└── other existing project files
```

The `.venv`, `.env` and other private or local files should not be committed to GitHub.

## 8. Security

- Users provide their own Gemini API key.
- The API key is entered through a password-protected input.
- The application does not intentionally save the API key to a file.
- Private configuration files are excluded from Git using `.gitignore`.

## 9. Testing

The application was tested using six scenarios:

1. Exam countdown using the `days_until` tool.
2. Study-hour allocation using the `split_study_hours` tool.
3. Conversation memory.
4. General study question without requiring tools.
5. Out-of-scope question handling.
6. Invalid exam date handling.

All six scenarios passed during manual testing.

Refer to `tests.md` for the complete testing documentation.

## 10. Implementation Questions

**1. Why does the application use `MAX_HISTORY = 10` in assistant_core.py?**

It limits the number of previous conversation messages sent to Gemini during each interaction. This allows the assistant to retain recent conversation context without sending the entire conversation history every time.

**2. Why does the application use `MAX_STEPS = 4` in assistant_core.py?**

It limits the number of tool-calling rounds for a single question. This prevents the assistant from repeatedly calling tools without completing its response.

## 11. Learning Reflection

**1. What did I learn from building this project?**

I learned how to build an AI assistant using the Gemini API and LangChain. I also learned how to create custom Python tools, connect them to a language model, maintain conversation memory and build an interactive application using Streamlit.

**2. What was challenging while building this project?**

Understanding how the language model decides when to use tools and how tool responses are returned to the model was challenging. I also learned how to manage conversation history, handle invalid inputs and connect the application to the Gemini API.
