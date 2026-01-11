"""
Wrapper script for StreamDiffusion webui.py
This patches torch.xpu before importing any modules from StreamDiffusion or diffusers
"""
import sys
import os

# Add the current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import and apply the torch XPU patch FIRST, before any other imports
from fix_torch_xpu import patch_torch_xpu
patch_torch_xpu()

# Now run the actual webui.py from StreamDiffusion
if __name__ == "__main__":
    webui_path = os.path.join(os.path.dirname(__file__), "StreamDiffusion", "webui.py")

    if not os.path.exists(webui_path):
        print(f"Error: StreamDiffusion/webui.py not found at {webui_path}")
        print("Please make sure StreamDiffusion is cloned correctly.")
        sys.exit(1)

    # Execute the webui.py script
    with open(webui_path) as f:
        code = compile(f.read(), webui_path, 'exec')
        exec(code, {'__name__': '__main__', '__file__': webui_path})
