import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import pandas as pd

# Download required NLTK data (if not already downloaded)
try:
    nltk.data.find('sentiment/vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

# Sample product review data (replace with your actual dataset)
data = {
    'review': [
        "This product is amazing! I love it.",
        "Absolutely terrible. Waste of money.",
        "It's okay, nothing special.",
        "I'm very happy with my purchase.",
        "The product arrived damaged and unusable.",
        "Could be better, but it serves its purpose.",
        "Excellent quality and fast delivery!",
        "Extremely disappointed. Don't buy this.",
        "It's alright, I guess.",
        " exceeded my expectations!"
    ],
    'label': ['positive', 'negative', 'neutral', 'positive', 'negative', 'neutral', 'positive', 'negative', 'neutral', 'positive'] # Optional ground truth labels for evaluation
}

df = pd.DataFrame(data)

# Initialize SentimentIntensityAnalyzer
sid = SentimentIntensityAnalyzer()

# Function to get sentiment label based on compound score
def get_sentiment_label(compound_score):
    if compound_score >= 0.05:
        return 'positive'
    elif compound_score <= -0.05:
        return 'negative'
    else:
        return 'neutral'

# Apply sentiment analysis to each review
df['scores'] = df['review'].apply(lambda review: sid.polarity_scores(review))
df['compound']  = df['scores'].apply(lambda score_dict: score_dict['compound'])
df['predicted_sentiment'] = df['compound'].apply(get_sentiment_label)

# Evaluate the model (if ground truth labels are available)
if 'label' in df.columns:
    print("Evaluation:")
    print(classification_report(df['label'], df['predicted_sentiment']))
    accuracy = accuracy_score(df['label'], df['predicted_sentiment'])
    print(f"Accuracy: {accuracy}")
else:
    print("No ground truth labels provided. Skipping evaluation.")

# Print the results
print("\nSentiment Analysis Results:")
print(df[['review', 'predicted_sentiment']])