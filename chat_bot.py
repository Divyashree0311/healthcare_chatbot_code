from lang.conditions import CONDITIONS
from lang.messages import MESSAGES
import pandas as pd
import numpy as np
import time
from sklearn.tree import DecisionTreeClassifier
from sklearn import preprocessing

training = pd.read_csv("Data/Training.csv")
cols = training.columns[:-1]
X = training[cols]
y = training["prognosis"]

le = preprocessing.LabelEncoder()
y_enc = le.fit_transform(y)

model = DecisionTreeClassifier()
model.fit(X, y_enc)

def chatbot():
    print(MESSAGES["welcome"])
    print(MESSAGES["lang_prompt"])
    print(MESSAGES["lang_options"])
    lang = input("> ")

    name = input(MESSAGES["ask_name"]["en"] + "\n> ")
    print(f"\nHello {name} 👋\n")

    symptom = input(MESSAGES["ask_symptom"]["en"] + "\n> ").lower().replace(" ", "_")
    print(MESSAGES["analyzing"]["en"])
    time.sleep(1)

    vec = np.zeros(len(cols))
    if symptom in cols:
        vec[list(cols).index(symptom)] = 1

    predicted = le.inverse_transform(model.predict([vec]))[0]

    print("\n" + MESSAGES["possible"]["en"])

    if predicted in CONDITIONS:
        print("•", predicted)
        print("\nAnalysis:")
        print(CONDITIONS[predicted]["analysis"])
        print("\nSelf-care advice:")
        for tip in CONDITIONS[predicted]["advice"]:
            print("-", tip)
    else:
        print("• Condition not in common set.")

    print("\n" + MESSAGES["bye"]["en"])

chatbot()
