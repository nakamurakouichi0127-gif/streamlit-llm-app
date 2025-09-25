from dotenv import load_dotenv
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

load_dotenv()

# Define a function to interact with the LLM
def get_llm_response(input_text, expert_type):
    """
    Interact with the LLM based on the input text and expert type.

    Args:
        input_text (str): The user input text.
        expert_type (str): The selected expert type.

    Returns:
        str: The response from the LLM.
    """
    # Define system messages for each expert type
    expert_prompts = {
        "健康管理の専門家": "あなたは健康管理の専門家です。健康、ウェルネス、医療に関するアドバイスを提供してください。",
        "AIエンジニアの専門家": "あなたはAIエンジニアの専門家です。AIや機械学習、ソフトウェア開発に関する詳細な説明や解決策を提供してください。",
        "DIYの専門家": "あなたはDIYの専門家です。さまざまな趣味や手作りプロジェクトに関する洞察やヒントを共有してください。"
    }

    # Get the system message based on the selected expert type
    system_message = expert_prompts.get(expert_type, "あなたは役に立つアシスタントです。")

    # Initialize the LLM
    llm = ChatOpenAI()

    # Create messages for the LLM
    messages = [
        SystemMessage(content=system_message),
        HumanMessage(content=input_text)
    ]

    # Get the response from the LLM
    response = llm(messages)
    return response.content

# Streamlit app
st.title("LLM Interaction App")

# Display app instructions
st.markdown(
    """
    ### 操作方法
    1. 入力フォームにテキストを入力してください。
    2. ラジオボタンで専門家の種類を選択してください。
    3. 送信ボタンを押すと、LLMからの回答が表示されます。
    """
)

# Input form
input_text = st.text_input("入力テキストを入力してください：")

# Radio buttons for expert selection
expert_type = st.radio(
    "専門家の種類を選択してください：",
    ("健康管理の専門家", "AIエンジニアの専門家", "DIYの専門家")
)

# Submit button
if st.button("送信"):
    if input_text.strip():
        # Get the response from the LLM
        response = get_llm_response(input_text, expert_type)

        # Display the response
        st.subheader("LLMからの回答：")
        st.write(response)
    else:
        st.error("入力テキストを入力してください！")
