"""Run me once before you start:  python check_setup.py

Checks your setup, so that every later failure is one the README told you to expect, not a broken install.
Costs nothing: it lists the models your key can use, and sends no question.
"""
import os
import sys


def ok(msg):
    print(f"  ✅ {msg}")


def bad(msg):
    print(f"  ❌ {msg}")
    return False


def main():
    good = True
    print("Checking your setup...\n")

    if sys.version_info < (3, 9):
        good = bad(f"Python 3.9 or newer needed, you have {sys.version.split()[0]}")
    else:
        ok(f"Python {sys.version.split()[0]}")

    for lib, name in (("requests", "requests"), ("dotenv", "python-dotenv"), ("tiktoken", "tiktoken"),
                      ("sentence_transformers", "sentence-transformers")):
        try:
            __import__(lib)
            ok(f"import {lib}")
        except ImportError:
            good = bad(f"missing library: {name}  (pip install -r requirements.txt)")

    try:
        from dotenv import load_dotenv

        load_dotenv()
    except ImportError:
        pass
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key.startswith("gsk_"):
        good = bad("no GROQ_API_KEY  (make a file called .env in this folder: GROQ_API_KEY=your key)")
    else:
        ok("GROQ_API_KEY found")
        try:
            import requests

            r = requests.get("https://api.groq.com/openai/v1/models", headers={"Authorization": "Bearer " + key}, timeout=20)
            if r.status_code == 401:
                good = bad("Groq did not accept that key. Copy the whole key again from console.groq.com/keys")
            elif "openai/gpt-oss-120b" not in [m["id"] for m in r.json().get("data", [])]:
                good = bad("your key cannot use openai/gpt-oss-120b")
            else:
                ok("Groq accepts the key, and it can use openai/gpt-oss-120b")
        except Exception as e:
            good = bad(f"could not reach Groq: {e}")

    try:
        import requests

        r = requests.get("https://docs.google.com/spreadsheets/d/1Kg6T-dJWaYx_JCPiRk3u0nBuAQcsCVRDPj1NFKP4WzM"
                         "/gviz/tq?tqx=out:csv&headers=0&gid=368290478", timeout=20)
        if "Building with tool calling and MCP" in r.text:
            ok("the course sheet is reachable (Lecture 12's tool reads it)")
        else:
            good = bad("the course sheet did not come back as expected")
    except Exception as e:
        good = bad(f"could not reach the course sheet: {e}")

    try:
        import tiktoken

        n = len(tiktoken.get_encoding("o200k_base").encode("retrieval-augmented generation"))
        ok(f"tiktoken works ({n} tokens in 'retrieval-augmented generation')")
    except Exception as e:
        good = bad(f"tiktoken failed: {e}")

    if "--download-model" in sys.argv:
        print("\nDownloading the embedding model for Modules 2 and 3 (about 70 MB, once)...")
        from sentence_transformers import SentenceTransformer

        SentenceTransformer("thenlper/gte-small")
        ok("gte-small is on your laptop")
    else:
        print("\n  Optional: python check_setup.py --download-model")
        print("  fetches the embedding model for Modules 2 and 3 now, so it does not surprise you mid-exercise.")

    print()
    if good:
        print("All good. Start with module1_find_the_chunks/README.md")
    else:
        print("Fix the ❌ lines above before you start.")
        sys.exit(1)


if __name__ == "__main__":
    main()
