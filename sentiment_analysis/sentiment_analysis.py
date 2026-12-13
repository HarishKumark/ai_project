import dotenv
import os
from openai import OpenAI


dotenv.load_dotenv()
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
print(f"api value = {GROQ_API_KEY} ")


class Analyzer:
    def __init__(self):

        self.llm = OpenAI(api_key=GROQ_API_KEY,
                          base_url='https://api.groq.com/openai/v1')

        self.messages = [
            {
                'role': 'system',
                'content': ''' Classify the sentiment of the text as postivie or negative'''
            }
        ]

    def sentiment_analysis(self, text):

        response = self.llm.chat.completions.create(
            model="openai/gpt-oss-20b",
            temperature=0.1,
            messages=[
                *self.messages,
                {'role': 'user', 'content': text}
            ])

        return response.choices[0].message.content


def main():
    analyzer = Analyzer()
    sentiment = analyzer.sentiment_analysis('good food')
    print(sentiment)


if __name__ == "__main__":
    main()
