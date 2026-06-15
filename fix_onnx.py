import onnx
from onnx import version_converter

for model_file in ["models/aura_model.onnx", "models/aura_scaler.onnx"]:
    print(f"Downconverting {model_file}...")
    model = onnx.load(model_file)
    converted_model = version_converter.convert_version(model, 21)
    onnx.save(converted_model, model_file)
    print(f"Successfully downconverted {model_file} to opset 21.")
