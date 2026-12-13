
import dotenv
import os
from openai import OpenAI
import tiktoken

dotenv.load_dotenv()
GROQ_API_KEY = os.getenv('GROQ_API_KEY')


class ChatBot:
    def __init__(self):
        self.total_tokens = 0
        self.input_tokens = 0
        self.output_tokens = 0
        self.llm = OpenAI(api_key=GROQ_API_KEY,
                          base_url='https://api.groq.com/openai/v1')
        self.messages = [
            {
                'role': 'system',
                'content': '''You are a helpfule assistant. Your name is Rocky.
                        Introduce yourself in the first messgae, give short and helpful answers.l̥'''
            }
        ]

    def bot(self, message: str):

        self.messages.append({
            'role': 'user',
            'content': message
        })

        response = self.llm.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=self.messages,
            stream=True)

        response_text = ''
        for chunk in response:
            if chunk.choices:
                delta = chunk.choices[0].delta.content
                if delta:
                    print(delta, end='', flush=True)
                    response_text += delta
                if chunk.usage:
                    self.total_tokens += chunk.usage.total_tokens
                    self.input_tokens += chunk.usage.prompt_tokens
                    self.output_tokens += chunk.usage.completion_tokens

        self.messages.append({
            'role': 'assistant',
            'content': response_text
        })

        return response_text

    def chat(self):
        encoding = tiktoken.get_encoding('cl100k_base')

        while True:
            user_input = input("Ask something: (q for quit)").strip().lower()

            if (user_input == 'q'):
                print('Have Fun!!!! See you later')
                break

            input_len = len(encoding.encode(user_input))

            if (input_len > 10):
                print(' input tokens exceed the len')
                continue

            print(f'input tokens sent : {input_len}')

            self.bot(user_input)
            # print(bot_answer)

    def report(self):
        for message in self.messages:
            print(message)
        print(f'Total tokens used : {self.total_tokens}')
        print(
            f'${(self.input_tokens * 0.05 + self.output_tokens *00.08)/1_000_000}')


def main():
    bot = ChatBot()
    bot.chat()
    bot.report()


if __name__ == "__main__":
    main()
