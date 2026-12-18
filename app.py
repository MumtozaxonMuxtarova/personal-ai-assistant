
from agent import assistant


def main():
    print("=" * 55)
    print("       PERSONAL AI ASSISTANT")
    print("=" * 55)
    print("Hello! I am your personal AI assistant.")
    print("You can ask me about weather, calculations, time,")
    print("or information from my knowledge base.")
    print("Type 'exit' to end the conversation.")
    print("-" * 55)

    # Conversation memory for this session
    conversation_history = []

    while True:
        try:
            user_input = input("\nYou: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ["exit", "quit", "bye"]:
                print("\nAssistant: Goodbye! Have a great day!")
                break

            # Add user message to conversation
            conversation_history.append({
                "role": "user",
                "content": user_input
            })

            # Run the agent with conversation history
            result = assistant.invoke({
                "messages": conversation_history
            })

            # Get assistant response
            response = result["messages"][-1].content

            if isinstance(response, list):
                response = "\n".join(
                    block["text"]
                    for block in response
                    if isinstance(block, dict) and block.get("type") == "text"
                )

            print(f"\nAssistant: {response}")

            # Save assistant response to conversation history
            conversation_history.append({
                "role": "assistant",
                "content": response
            })

        except KeyboardInterrupt:
            print("\n\nAssistant: Goodbye!")
            break

        except Exception as error:
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()
