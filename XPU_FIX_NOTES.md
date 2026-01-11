# XPU Compatibility Fix

## Problem
The `diffusers` library used by StreamDiffusion tries to access `torch.xpu` (Intel's XPU backend for PyTorch), which is not available in standard PyTorch installations. This causes an `AttributeError: module 'torch' has no attribute 'xpu'` error.

## Solution
This repository includes a fix that patches PyTorch with a dummy XPU module before any imports from diffusers/StreamDiffusion occur.

### Files Added:
1. **fix_torch_xpu.py** - Contains the patch function that adds a dummy `torch.xpu` module
2. **webui_wrapper.py** - Wrapper script that applies the patch before running webui.py

### Files Modified:
1. **webui.bat** - Now uses `webui_wrapper.py` instead of directly calling `StreamDiffusion/webui.py`
2. **TouchDiffusionExt.py** - Imports and applies the patch before importing StreamDiffusion modules

## How It Works
The fix adds a dummy `torch.xpu` module with the methods that diffusers expects:
- `empty_cache()` - Does nothing (no-op)
- `is_available()` - Returns False
- `device_count()` - Returns 0

This allows diffusers to import successfully without requiring Intel XPU hardware or drivers.

## Usage
Simply run `webui.bat` as normal. The patch will be applied automatically before any problematic imports occur.

## Technical Details
The error was occurring in:
```
.venv\Lib\site-packages\diffusers\utils\torch_utils.py, line 33
"xpu": torch.xpu.empty_cache
```

By patching torch before this module loads, we prevent the AttributeError and allow the application to run on systems without XPU support.
