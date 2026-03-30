import tensorflow as tf

# load exported model (SavedModel format)
converter = tf.lite.TFLiteConverter.from_saved_model("intent_model_tf")

# convert to tflite
tflite_model = converter.convert()

# save file
with open("intent_model.tflite", "wb") as f:
    f.write(tflite_model)

print("TFLite model created successfully")