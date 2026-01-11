"""
Patch for torch.xpu compatibility
This fixes the AttributeError when diffusers tries to access torch.xpu on systems without Intel XPU support.
"""
import sys

def patch_torch_xpu():
    """Add dummy xpu module to torch if it doesn't exist"""
    try:
        import torch

        # Check if xpu already exists
        if hasattr(torch, 'xpu'):
            print("torch.xpu already exists, skipping patch")
            return

        # Create a dummy XPU module with required methods
        class DummyXPU:
            """Dummy XPU module for systems without Intel XPU support"""

            @staticmethod
            def empty_cache():
                """Dummy empty_cache method - does nothing on non-XPU systems"""
                pass

            @staticmethod
            def is_available():
                """Returns False since XPU is not available"""
                return False

            @staticmethod
            def device_count():
                """Returns 0 since no XPU devices are available"""
                return 0

        # Patch torch with dummy xpu module
        torch.xpu = DummyXPU()
        print("Successfully patched torch.xpu with dummy module")

    except ImportError:
        print("Warning: torch not installed, skipping xpu patch")
    except Exception as e:
        print(f"Error patching torch.xpu: {e}")

if __name__ == "__main__":
    patch_torch_xpu()
