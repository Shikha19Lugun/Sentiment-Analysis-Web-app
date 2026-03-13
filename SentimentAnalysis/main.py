# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


# def print_hi(name):
#     # Use a breakpoint in the code line below to debug your script.
#     print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
# if __name__ == '__main__':
#     print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

import matplotlib.pyplot as plt
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.sentiment.vader import SentimentIntensityAnalyzer

from collections import Counter
import string
text = open('read.txt',encoding='utf-8').read()
lowercase = text.lower()
# print(lowercase)
cleaned_text = lowercase.translate(str.maketrans('', '', string.punctuation))
# print(cleaned_text)
#  tokenized_words= cleaned_text.split()
tokenized_words = word_tokenize(cleaned_text,"english")
# print(tokenized_words)

# stop_words = ["i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", "yours", "yourself",
#               "yourselves", "he", "him", "his", "himself", "she", "her", "hers", "herself", "it", "its", "itself",
#               "they", "them", "their", "theirs", "themselves", "what", "which", "who", "whom", "this", "that", "these",
#               "those", "am", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had", "having", "do",
#               "does", "did", "doing", "a", "an", "the", "and", "but", "if", "or", "because", "as", "until", "while",
#               "of", "at", "by", "for", "with", "about", "against", "between", "into", "through", "during", "before",
#               "after", "above", "below", "to", "from", "up", "down", "in", "out", "on", "off", "over", "under", "again",
#               "further", "then", "once", "here", "there", "when", "where", "why", "how", "all", "any", "both", "each",
#               "few", "more", "most", "other", "some", "such", "no", "nor", "not", "only", "own", "same", "so", "than",
#               "too", "very", "s", "t", "can", "will", "just", "don", "should", "now"]

final_words = []
for word in tokenized_words:
    # if word not in stop_words:
    if word not in stopwords.words('english'):
        final_words.append(word)

# print(final_words)

emotion_list = []
with open("emotions.txt", 'r') as file:
    for line in file:
        clear_line = line.replace('\n','').replace(',','').replace("'",'').strip()
        word, emotion = clear_line.split(':')
        # print("Word: "+ word + ",Emotion: "+ emotion )

        if word in final_words:
            emotion_list.append(emotion)

print(emotion_list)
w= Counter(emotion_list)
print(w)

def sentiment_analysis(sentiment_text):
    score = SentimentIntensityAnalyzer().polarity_scores(sentiment_text)
    # print(score)
    neg=score['neg']
    pos=score['pos']
    if neg > pos:
        print("Negative Sentiment")
    elif neg < pos:
        print("Positive Sentiment")
    else:
        print("Neutral Sentiment")

sentiment_analysis(cleaned_text)

fig, ax1 = plt.subplots()
ax1.bar(w.keys(), w.values())
fig.autofmt_xdate()

# plt.bar(w.keys(), w.values())
plt.savefig('graph.png')
plt.show()
