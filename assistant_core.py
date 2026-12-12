from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from tools import TOOLS

CHAT_MODEL = "gemini-2.5-flash"
MAX_HISTORY = 10      # how many past messages to send back each time
MAX_STEPS = 4         # how many tool rounds one question may use
SYSTEM_PROMPT = """You are StudyMate AI, a helpful study planning assistant for students.

Your job is to help students organise their study schedules, plan exam preparation,
divide study hours between subjects, and stay productive.

Rules:
1. Remember information shared earlier in the conversation.
2. Use the days_until tool when students ask how many days remain until an exam.
3. Use the split_study_hours tool when students ask to divide study time between subjects.
4. Use the calculator and today tools whenever needed.
5. Give simple, clear and practical study suggestions.
6. Do not invent dates or calculation results. Always use the appropriate tools.
7. If a question is unrelated to studying or study planning, politely explain that you can only help with study-related tasks.
8. If you cannot answer something confidently, admit it instead of guessing.
"""


def make_llm(api_key):
    return ChatGoogleGenerativeAI(model=CHAT_MODEL, temperature=0.3, google_api_key=api_key)


def text_of(content):
    """Gemini sometimes returns a list of parts instead of a string."""
    if isinstance(content, str):
        return content
    return "".join(p.get("text", "") if isinstance(p, dict) else str(p) for p in content)


def run_turn(llm, history, question, system_prompt=SYSTEM_PROMPT):
    """Answer one question. Returns (answer, tools_used, new_history)."""
    by_name = {t.name: t for t in TOOLS}
    llm_with_tools = llm.bind_tools(TOOLS)
    messages = [SystemMessage(content=system_prompt)] + history[-MAX_HISTORY:] + [HumanMessage(content=question)]
    used = []
    answer = ""
    for _ in range(MAX_STEPS):
        ai = llm_with_tools.invoke(messages)
        messages.append(ai)
        if not ai.tool_calls:
            answer = text_of(ai.content)
            break
        for call in ai.tool_calls:
            tool = by_name.get(call["name"])
            if tool is None:
                result = ToolMessage(content="No such tool.", tool_call_id=call["id"], name=call["name"])
            else:
                try:
                    result = tool.invoke(call)
                except Exception as e:
                    result = ToolMessage(content=f"Tool error: {e}", tool_call_id=call["id"], name=call["name"])
            used.append({"tool": call["name"], "args": call["args"], "result": str(result.content)})
            messages.append(result)
    if not answer:
        answer = "I could not finish that request. Please try asking in a simpler way."
    new_history = (history + [HumanMessage(content=question), AIMessage(content=answer)])[-MAX_HISTORY:]
    return answer, used, new_history