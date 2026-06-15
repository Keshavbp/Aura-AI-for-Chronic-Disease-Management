import onnx

for model_file in ["models/aura_model.onnx", "models/aura_scaler.onnx"]:
    print(f"Hacking opset of {model_file}...")
    model = onnx.load(model_file)
    # Set the main opset version to 21
    for opset in model.opset_import:
        if opset.domain == "" or opset.domain == "ai.onnx":
            opset.version = 21
    onnx.save(model, model_file)
    print(f"Successfully hacked {model_file} to opset 21.")
