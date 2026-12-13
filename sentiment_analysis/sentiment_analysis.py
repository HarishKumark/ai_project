import dotenv
import os
from openai import OpenAI
from transformers import pipeline


dotenv.load_dotenv()
GROQ_API_KEY = os.getenv('GROQ_API_KEY')


class Analyzer:
    def __init__(self):
        self.classifier = pipeline(
            'zero-shot-classification', model='typeform/distilbert-base-uncased-mnli')

        self.llm = OpenAI(api_key=GROQ_API_KEY,
                          base_url='https://api.groq.com/openai/v1')

        self.messages = [
            {
                "role": "system",
                        "content": """
                        You are a sentiment analysis expert.

                        Classify the sentiment of the user's text
                        into one of the following categories:

                        - positive
                        - negative
                        - neutral
                        - mixed

                        Return only the sentiment label.
                        Do not provide explanations.
                        """
            },
            {
                "role": "user",
                        "content": "The food was amazing."
            },
            {
                "role": "assistant",
                        "content": "positive"
            },
            {
                "role": "user",
                        "content": "The customer service was terrible."
            },
            {
                "role": "assistant",
                        "content": "negative"
            },
            {
                "role": "user",
                        "content": "The shop opens at 9 am."
            },
            {
                "role": "assistant",
                        "content": "neutral"
            },
            {
                "role": "user",
                        "content": "The food was great but the service was slow."
            },
            {
                "role": "assistant",
                        "content": "mixed"
            }
        ]

    def sentiment_analysis(self, text):
        labels = ['postivie', 'negative', 'neutral']

        result = self.classifier(text, candidate_labels=labels)

        # response = self.llm.chat.completions.create(
        #     model="openai/gpt-oss-20b",
        #     temperature=0.1,
        #     messages=[
        #         *self.messages,
        #         {'role': 'user', 'content': text}
        #     ])

        # return response.choices[0].message.content
        return result


def main():
    analyzer = Analyzer()
    examples = [
        "Good food",
        "Terrible customer service",
        "The train leaves at 10 am",
        "Excellent product and fast delivery",
        "I will never buy this product again",
        "The food was delicious but overpriced",
        "The meeting is scheduled for Monday",
        "I absolutely love this application",
        "The application keeps crashing",
        "Great, another software bug. Just what I needed!"
    ]

    for text in examples:

        sentiment = analyzer.sentiment_analysis(text)

        print(f"Text      : {text}")
        print(f"Sentiment : {sentiment}")
        print("-" * 60)


if __name__ == "__main__":
    main()
