#!/usr/bin/env python3
"""
SMART RESUME 3.0 — Quick Start Helper
======================================
Setup and validation script for the hybrid LLM system.
"""
import os
import sys
import subprocess
import json
from pathlib import Path

print("""
╔════════════════════════════════════════════════════════════════════╗
║          SMART RESUME 3.0 — HYBRID LLM SYSTEM                     ║
║              (Ollama Phi-3 + Groq Fallback)                       ║
╚════════════════════════════════════════════════════════════════════╝
""")

# Step 1: Check Ollama Installation
print("\n[STEP 1] Checking Ollama Installation")
print("─" * 70)

try:
    result = subprocess.run(["ollama", "--version"], capture_output=True, text=True, timeout=5)
    ollama_version = result.stdout.strip()
    print(f"✓ Ollama installed: {ollama_version}")
except FileNotFoundError:
    print("✗ Ollama not installed")
    print("\n   Download from: https://ollama.ai")
    print("   After install, run: ollama pull phi3")
    sys.exit(1)
except subprocess.TimeoutExpired:
    print("⚠ Ollama command timed out (might still be running)")
except Exception as e:
    print(f"⚠ Could not verify Ollama: {e}")

# Step 2: Check Phi-3 Model
print("\n[STEP 2] Checking Phi-3 Model")
print("─" * 70)

try:
    result = subprocess.run(
        ["ollama", "list"],
        capture_output=True,
        text=True,
        timeout=5
    )
    
    if "phi3" in result.stdout.lower():
        print("✓ Phi-3 model found")
    else:
        print("✗ Phi-3 model not installed")
        print("\n   Run: ollama pull phi3")
        print("   This downloads ~2.3 GB to ~/.ollama/models/")
        sys.exit(1)
except Exception as e:
    print(f"⚠ Could not check models: {e}")

# Step 3: Check Ollama Server Status
print("\n[STEP 3] Checking Ollama Server Status")
print("─" * 70)

try:
    import requests
    response = requests.get("http://localhost:11434/api/tags", timeout=2)
    if response.status_code == 200:
        print("✓ Ollama server is RUNNING on http://localhost:11434")
    else:
        print(f"⚠ Ollama server responded but with status {response.status_code}")
except requests.ConnectionError:
    print("✗ Ollama server is NOT RUNNING")
    print("\n   Start in a new terminal:")
    print("   $ ollama serve")
    print("\n   Or on Windows:")
    print("   > ollama serve")
except Exception as e:
    print(f"⚠ Could not contact Ollama: {e}")

# Step 4: Check Groq API
print("\n[STEP 4] Checking Groq API Key")
print("─" * 70)

from dotenv import load_dotenv
load_dotenv()

groq_key = os.getenv("GROQ_API_KEY", "")
if groq_key:
    key_preview = f"{groq_key[:15]}...{groq_key[-5:]}"
    print(f"✓ Groq API key configured: {key_preview}")
else:
    print("✗ GROQ_API_KEY not set in .env")

# Step 5: System Status
print("\n[STEP 5] System Configuration Summary")
print("─" * 70)

from core.llm_config import (
    OLLAMA_ENABLED, GROQ_ENABLED, JD_MODE,
    select_llm_engine, TaskType
)

config = {
    "Ollama Enabled": OLLAMA_ENABLED,
    "Groq Enabled": GROQ_ENABLED,
    "JD Mode": JD_MODE.value,
    "Parse Task LLM": select_llm_engine(TaskType.PARSE_RESUME),
    "Format Task LLM": select_llm_engine(TaskType.FORMAT_RESUME),
}

for key, value in config.items():
    print(f"  {key:.<40} {value}")

# Step 6: Next Steps
print("\n" + "="*70)
print("NEXT STEPS")
print("="*70)

print("""
1. START OLLAMA SERVER (in a new terminal):
   
   $ ollama serve
   
   Wait for: "listening on 127.0.0.1:11434"

2. RUN TEST SUITE:
   
   $ python tests/test_phase2.py
   
   Or run resumeoptimizer API:
   
   $ python api/main.py

3. USE API:
   
   POST http://localhost:8000/api/v1/optimize-resume
   
   With JSON:
   {
     "resume_raw_text": "...",
     "job_description_raw_text": "...",
     "target_role": "ML Engineer",
     "selected_template": "fresher-academic"
   }

ARCHITECTURE:
  • Ollama Phi-3: Heavy lifting (parsing, analysis, planning)
  • Groq API: Formatting and structuring
  • Optional JD: System infers skills if not provided
  • Dynamic Rules: Context-aware optimization

DOCS:
  • QUICK_START.md - 5-minute setup
  • HYBRID_LLM_SETUP.md - Full documentation  
  • IMPLEMENTATION_GUIDE.md - Architecture & design
""")

print("="*70)
print("Ready to optimize resumes! 🚀")
print("="*70)
