import os
import platform
from datetime import datetime

print("=== Pipeline Environment Check ===")
print("Run Time:", datetime.now())
print("OS:", platform.system(), platform.release())
print("Python Version:", platform.python_version())
print("Working Directory:", os.getcwd())
print("Files Present:", os.listdir("."))
