import json
import torch


class TranscriptReplayAgent:
    def __init__(self, model, tokenizer, max_history_tokens=2048):
        self.model = model
        self.tokenizer = tokenizer
        self.max_history_tokens = max_history_tokens
        self.conversation = []

    def generate(self, user_input):
        self.conversation.append(f"User: {user_input}")
        prompt = "\n".join(self.conversation) + "\nAssistant:"

        tokens = self.tokenizer(prompt)["input_ids"]
        tokens = tokens[-self.max_history_tokens:]
        prompt = self.tokenizer.decode(tokens)

        inputs = self.tokenizer(prompt, return_tensors="pt").to("cuda")

        outputs = self.model.generate(
            **inputs,
            max_new_tokens=128,
            do_sample=False
        )

        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        self.conversation.append(f"Assistant: {response}")

        return response, len(tokens)


class StructuredMemoryAgent:
    def __init__(self, model, tokenizer):
        self.model = model
        self.tokenizer = tokenizer
        self.state = {
            "goal": "",
            "constraints": [],
            "plan": ""
        }

    def update_state(self, user_input):
        prompt = f"""
Current state:
{json.dumps(self.state)}

User input:
{user_input}

Update the state strictly in JSON format.
"""
        inputs = self.tokenizer(prompt, return_tensors="pt").to("cuda")

        outputs = self.model.generate(
            **inputs,
            max_new_tokens=128,
            do_sample=False
        )

        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)

        try:
            self.state = json.loads(response)
        except:
            pass

    def generate(self, user_input):
        self.update_state(user_input)

        prompt = f"""
Current structured state:
{json.dumps(self.state)}

Generate a response satisfying all constraints.
"""
        inputs = self.tokenizer(prompt, return_tensors="pt").to("cuda")

        outputs = self.model.generate(
            **inputs,
            max_new_tokens=128,
            do_sample=False
        )

        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)

        return response, len(self.tokenizer(prompt)["input_ids"])
