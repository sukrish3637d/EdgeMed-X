# `toolbox.deployment` — Edge export & app glue (Phases 14-18)

```text
toolbox/deployment/
├── __init__.py
├── onnx_export.py        # PyTorch → ONNX, numerical parity check
├── tflite_export.py      # ONNX → TFLite (via tf-onnx + onnx2tf)
├── quantize.py           # static PTQ + (optional) QAT recipe
├── pruning.py            # magnitude + structured pruning
├── api_server.py         # FastAPI wrapper exposing /predict
├── flutter_bridge.py     # generates Dart classes from JSON schema
└── benchmark.py          # latency / size / energy proxy
```

Status: all unchecked.