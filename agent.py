import json
from config import OPENAI_API_KEY
from knowledge_base import COURSE_INFO

async def mock_openai_api_call(prompt):
    print("\n--- Sending request to LLM... ---")
    if "refund" in prompt.lower() or "payment" in prompt.lower():
        response_json = {
            "answer": "I am sorry, but I cannot assist with refund requests or payment issues. These matters require intervention from our support team.",
            "reasoning": "The question pertains to a specific financial transaction which is outside the scope of the general course information provided to the agent.",
            "human_escalation_needed": True
        }
    else:
        course_info_text = ""
        for keyword, info in COURSE_INFO.items():
            if keyword in prompt.lower():
                course_info_text = info
                break

        if course_info_text:
            response_json = {
                "answer": f"Based on the course information, here is the answer: {course_info_text}",
                "reasoning": "Found a relevant match in the knowledge base.",
                "human_escalation_needed": False
            }
        else:
            response_json = {
                "answer": "I couldn't find a direct answer to your question. Please contact a human support agent for assistance.",
                "reasoning": "No relevant information found in the knowledge base.",
                "human_escalation_needed": True
            }

    print("--- Received response from LLM. ---\n")
    return response_json


class StudentSupportAgent:
    def __init__(self, knowledge_base):
        self.knowledge_base = knowledge_base

    async def get_response(self, student_question):
        relevant_context = ""
        for keyword, info in self.knowledge_base.items():
            if keyword.lower() in student_question.lower():
                relevant_context = info
                break
        
        prompt = f"""
        You are an AI assistant for student support. Your task is to determine the best response to a student's question. First, based on the provided course information, answer the question directly. Second, if you cannot find a clear answer, provide a "reasoning" and a "human_escalation_needed" flag set to "true". Otherwise, set the flag to "false". Respond in JSON format.

        Here is the course information:
        {relevant_context}

        Here is the student's question:
        {student_question}

        JSON Output:
        """

        try:
            llm_response = await mock_openai_api_call(prompt)
            return llm_response

        except Exception as e:
            print(f"Error during LLM call: {e}")
            return {
                "answer": "I'm sorry, I am currently unable to process your request. Please try again later or contact support directly.",
                "human_escalation_needed": True
            }