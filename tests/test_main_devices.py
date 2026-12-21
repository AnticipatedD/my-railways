from main_devices import main
import importlib.util
from pathlib import Path

def test_main_runs_without_error():
    main()
    
spec = importlib.util.spec_from_file_location(
    "main_devices", Path(__file__).resolve().parent.parent / "main-devices.py"
)
main_devices = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main_devices)
main = main_devices.main
