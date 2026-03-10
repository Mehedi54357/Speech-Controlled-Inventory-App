import tensorflow as tf

model = tf.keras.models.load_model("intent_model")

converter = tf.lite.TFLiteConverter.from_keras_model(model)

tflite_model = converter.convert()

open("intent_model.tflite","wb").write(tflite_model)

print("TFLite model exported")