import asyncio
from agent import StudentSupportAgent
from knowledge_base import COURSE_INFO

async def main():
    """
    The main asynchronous function to run the student support agent.
    """
    print("Welcome to the Student Support Chatbot!")
    print("Ask me anything about your course. (Type 'exit' to quit)")
    
    # Initialize the agent with our knowledge base
    agent = StudentSupportAgent(COURSE_INFO)
    
    while True:
        # Step 1: Receive Input
        student_question = input("You: ")
        
        if student_question.lower() == 'exit':
            break
        
        if not student_question:
            continue
            
        # Get the response from the agent
        response_data = await agent.get_response(student_question)
        
        # Step 6: Deliver Response & Step 7: Escalation
        if response_data.get("human_escalation_needed"):
            print("\nAgent: " + response_data["answer"])
            print("--- Your request has been forwarded to a human support agent. ---")
        else:
            print("\nAgent: " + response_data["answer"])
            
    print("\nGoodbye!")

if __name__ == "__main__":
    asyncio.run(main())
