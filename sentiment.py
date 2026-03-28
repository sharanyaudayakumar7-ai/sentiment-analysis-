# import library
from transformers import pipeline
#print the model
print("Loading model...")
# classiflying the model
classifier = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

print("Model loaded!")

text = input("Enter your text: ")

result = classifier(text)

print("Result:", result)
