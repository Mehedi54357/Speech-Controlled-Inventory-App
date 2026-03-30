import pandas as pd
import tensorflow as tf
from sklearn.model_selection import train_test_split

# load dataset
data = pd.read_csv("dataset/commands.csv")

texts = data["text"].astype(str)
labels = data["intent"]

# label encode
label_map = {"ADD":0,"REMOVE":1}
labels = labels.map(label_map)

# tokenize
tokenizer = tf.keras.preprocessing.text.Tokenizer(num_words=1000)
tokenizer.fit_on_texts(texts)

X = tokenizer.texts_to_sequences(texts)
X = tf.keras.preprocessing.sequence.pad_sequences(X, maxlen=10)

# train-test split
X_train, X_test, y_train, y_test = train_test_split(X, labels, test_size=0.2)

# model
model = tf.keras.Sequential([
    tf.keras.layers.Embedding(1000,16,input_length=10),
    tf.keras.layers.GlobalAveragePooling1D(),
    tf.keras.layers.Dense(16,activation='relu'),
    tf.keras.layers.Dense(2,activation='softmax')
])

model.compile(
    loss='sparse_categorical_crossentropy',
    optimizer='adam',
    metrics=['accuracy']
)

# train
model.fit(X_train, y_train, epochs=10)

# save model (IMPORTANT CHANGE)
model.export("intent_model_tf")

print("TensorFlow model ready")