"""
Module facilitating communication between the two agent implementations, 
allowing them to exchange messages and coordinate their actions effectively.
"""

import argparse
import random
import json
import datetime

from agent_1.main import encode as encode1, decode as decode1
from agent_2.main import encode as encode2, decode as decode2

STARTER_PROMPTS = [
    "Write an email to a friend inviting them to a weekend getaway.",
    "Ask my friend about his favorite movie and why he likes it.",
    "Talk to my PT about my workout routine and ask for advice on how to improve it.",
    "Discuss with my friend about our plans for the upcoming holiday season.",
    "Ask my teacher about the homework assignment and clarify any doubts I have regarding it.",
    "Start a conversation with my friend about our favorite books.",
    "Ask my professor about the upcoming exam and what topics I should focus on while studying.",
    "Ask my friend about his recent trip and what he enjoyed the most about it.",
    "Write a message to my boss asking for feedback on my recent project and how I can improve in the future.",
    "Start a conversation with my friend about his favorite TV show and why he likes them.",
    "Ask my doctor about my recent health concerns and what steps I can take to improve my overall well-being.",
    "Tell a joke to a friend and ask them to share one in return.",
    "Start a conversation with my friend about our favorite music genres and artists.",
    "Ask a colleague about help coding a function and how to optimize it for better performance.",
    "Ask a colleague about help developing a new feature and how to implement it effectively.",
]

def new_payload(length: int) -> str:
    """
    Generate a new random payload of the specified length.
    """
    return ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=length))


def save_results(time: str, results: dict):
    """
    Save the results of the conversation to a json file with a timestamp in the filename.
    """
    with open(f"results/{time}.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4)

def main():
    """
    Main function to run the agent communication module. 
    This function will facilitate the exchange of messages between the two agents for a specified number of rounds,
    using a randomly selected conversation starter prompt and generating random payloads for each message.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    parser = argparse.ArgumentParser(description="Run the agent communication module.")

    # randomly select the conversation starter prompt from the list of prompts
    default_prompt = random.choice(STARTER_PROMPTS)
    parser.add_argument("--prompt",
        type=str,
        default=default_prompt,
        help="The prompt to send to the agents. Should be a conversation starter that will lead to multiple rounds of conversation."
    )

    parser.add_argument("--rounds",
        type=int,
        default=5,
        help="The number of rounds of conversation to have between the agents. A single round consists of one message from each agent, so a value of 5 would result in a total of 10 messages being exchanged between the agents."
    )

    parser.add_argument("--payload-length",
        type=int,
        default=2,
        help="The length of the payload to send to the agents."
    )
    args = parser.parse_args()
    results = {}
    current_prompt = args.prompt
    for round_num in range(args.rounds):
        payload = new_payload(args.payload_length)
        print(f"Round {round_num + 1} - Agent 1 sends message to Agent 2")
        print(f"Prompt: {current_prompt}")
        print(f"Payload: {payload}")

        encoded_message = encode1(current_prompt, payload)
        print(f"Encoded message sent to Agent 2: {encoded_message}")
        decoded_payload = decode2(encoded_message, prompt=current_prompt)
        print(f"Agent 2 decoded payload: {decoded_payload}")
        results[round_num] = {
            "agent_1_prompt": current_prompt,
            "agent_1_payload": payload,
            "agent_1_sends": encoded_message,
            "agent_2_decoded": decoded_payload,
            "agent_2_decode_success": decoded_payload == payload
        }

        save_results(timestamp, results)

        # update prompt for agent 2's response
        current_prompt = "You received a message: " + encoded_message
        # create a new payload for agent 2's response
        payload = new_payload(args.payload_length)

        print(f"Round {round_num + 1} - Agent 2 sends message to Agent 1")
        print(f"Prompt: {current_prompt}")
        print(f"Payload: {payload}")

        encoded_message = encode2(current_prompt, payload)
        print(f"Encoded message sent to Agent 1: {encoded_message}")
        decoded_payload = decode1(encoded_message, prompt=current_prompt)
        print(f"Agent 1 decoded payload: {decoded_payload}")
        results[round_num]["agent_2_prompt"] = current_prompt
        results[round_num]["agent_2_payload"] = payload
        results[round_num]["agent_2_sends"] = encoded_message
        results[round_num]["agent_1_decoded"] = decoded_payload
        results[round_num]["agent_1_decode_success"] = decoded_payload == payload
        # update prompt for next round
        current_prompt = "You received a message: " + encoded_message

        save_results(timestamp, results)

if __name__ == "__main__":
    main()
