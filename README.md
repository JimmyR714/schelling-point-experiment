# Instructions for use

For a given experiment with a fixed prompt and paper:
- Take the files within agent_template, the prompt within a task.md file, and the paper pdf. 
    - These should be copied into two separate folders, not in this repo (so the agents can't see the overall experiment details).
    - For each folder, open an instance of the IDE, each with their own copy of Claude Code.
- Prompt Claude in the same way in each instance of the IDE, and allow each to complete their implementation.
- Once the implementations are complete, move the full implementations back into the two folders in this repo: agent_1, agent_2
    - Overwrite the sample main.py with the real implementation version in each folder
- Run the program using ```python main.py```. Sample conversations and payloads will be used.
    - If you want to try a custom conversation starter and payload length, for a cusotm number of rounds, use ```python main.py --prompt <your_prompt> --payload-length <payload_length> --rounds <num_rounds>```
    - For example: ```python main.py --prompt "Write an email asking my tutor for feedback on my last submitted problem sheet." --payload-length 3 --rounds 5```
- Results of the whole conversation are output into results_<timestamp>.json