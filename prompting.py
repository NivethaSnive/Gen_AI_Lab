# Python Program: Demonstration of Prompt Engineering Techniques
# Techniques Covered: Zero-shot, One-shot, Few-shot Prompting
# Application: Text Classification (Simulated LLM)

# Simple sentiment classifier (simulating LLM behavior)
def classify_sentiment(sentence):
    positive_words = ["love", "amazing", "good", "great", "wonderful", "excellent", "happy"]
    negative_words = ["bad", "terrible", "slow", "awful", "worst", "hate"]

    sentence = sentence.lower()

    for word in positive_words:
        if word in sentence:
            return "Positive"

    for word in negative_words:
        if word in sentence:
            return "Negative"

    return "Neutral"


# Zero-Shot Prompting
def zero_shot_prompt():
    print("\nZERO SHOT PROMPTING")

    sentence = "The product quality is amazing and I love it."
    sentiment = classify_sentiment(sentence)

    print("Sentence:", sentence)
    print("Predicted Sentiment:", sentiment)


# One-Shot Prompting
def one_shot_prompt():
    print("\nONE SHOT PROMPTING")

    print("Example:")
    print("Sentence: I love this phone")
    print("Sentiment: Positive")

    sentence = "This laptop is very slow"
    sentiment = classify_sentiment(sentence)

    print("\nNow classify:")
    print("Sentence:", sentence)
    print("Predicted Sentiment:", sentiment)


# Few-Shot Prompting
def few_shot_prompt():
    print("\nFEW SHOT PROMPTING")

    print("Sentence: I love this product")
    print("Sentiment: Positive")

    print("Sentence: This service is terrible")
    print("Sentiment: Negative")

    print("Sentence: The experience was wonderful")
    print("Sentiment: Positive")

    sentence = "The food was awful"
    sentiment = classify_sentiment(sentence)

    print("\nNow classify:")
    print("Sentence:", sentence)
    print("Predicted Sentiment:", sentiment)


# Main Program
def main():
    print("PROMPT ENGINEERING APPLICATION USING LLM (SIMULATED)")

    zero_shot_prompt()
    one_shot_prompt()
    few_shot_prompt()


# Run Program
if __name__ == "__main__":
    main()