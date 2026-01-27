from transformers import pipeline

classifier = pipeline("sentiment-analysis")

text = "I love AI and UI design"
result = classifier(text)

print(result)
