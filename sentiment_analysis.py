from collections import defaultdict, Counter
import re
from nltk.tokenize import sent_tokenize
import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
# nltk.download('stopwords')

stemmer=PorterStemmer()
stop_words=set(stopwords.words('english'))
git branch -M main
aspects = ['cooler', 'sound', 'speed', 'performance', 'price', 'design', 'speaker', 'quality', 'battery backup']

aspect_sentiment_scores = defaultdict(list)
data=pd.read_csv(r"D:\Data Sets\Book1.csv")

def clean_text(text):
    filtered_words=[]
    text=re.sub('[^a-zA-z]',' ',text).lower()
    words=text.split()
    for word in words:
        if word not in stop_words:
            stemmed_word=stemmer.stem(word)
            filtered_words.append(stemmed_word)
    return ' '.join(filtered_words)
data['Cleaned_Review'] = data['Summary'].apply(clean_text)

def predict_sentiment(review):
    cleaned = clean_text(review)
    vector = tfidf.transform([cleaned]).toarray()
    probs = model.predict_proba(vector)[0]
    predicted_class = model.predict(vector)[0]
    confidence = max(probs) * 100
    return f"Sentiment: {predicted_class} (Confidence: {confidence:.2f}%)"

tfidf = TfidfVectorizer(max_features=3000,ngram_range=(1, 2))
X = tfidf.fit_transform(data['Cleaned_Review']).toarray()
y = data['Sentiment']

X_train, X_test, y_train, y_test =train_test_split(X,y,test_size=0.2,random_state=42)
model=MultinomialNB()
model.fit(X_train,y_train)

for review in data['Summary'].dropna():
    review = review.lower()
    sentences = sent_tokenize(review)

    for aspect in aspects:
        pattern = r'\b' + re.escape(aspect) + r'\b'
        for sentence in sentences:
            if re.search(pattern, sentence):
                result = predict_sentiment(sentence)
                
                sentiment_match = re.search(r'Sentiment:\s*(\w+)', result)
                confidence_match = re.search(r'Confidence:\s*([\d.]+)', result)
                if sentiment_match and confidence_match:
                    sentiment = sentiment_match.group(1).lower()
                    confidence = float(confidence_match.group(1))
                    aspect_sentiment_scores[aspect.capitalize()].append((sentiment, confidence))
                break

print("\nASPECT-BASED SENTIMENT ANALYSIS:\n")
for aspect, values in aspect_sentiment_scores.items():
    sentiments = [s for s, _ in values]
    confidences = [c for _, c in values]

    if sentiments:
        most_common_sentiment = Counter(sentiments).most_common(1)[0][0].capitalize()
        average_confidence = round(sum(confidences) / len(confidences), 2)
        print(f"{aspect}: Sentiment: {most_common_sentiment} (Confidence: {average_confidence}%)")
    else:
        print(f"{aspect}: No data")
