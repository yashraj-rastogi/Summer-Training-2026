import nltk
from nltk.tokenize import sent_tokenize
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
text= """ This is my AI ML internship practice session. Today is the 7th day of my internship """
stop_words=set(stopwords.words('english'))
word_tokens= word_tokenize(text)
filtered_sentence=[]
for w in word_tokens:
    if w not in stop_words:
        if w not in stop_words:
            filtered_sentence.append(w)