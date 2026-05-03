import sys
import os

# Project folder ko Python ke search path me add karo
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.analyzer import analyze_thread
# ... (baki code neeche same rahega)
from src.analyzer import analyze_thread

def main():
    print("🔍 AI Thread Analyzer - Cybersecurity Edition")
    print("="*45)
    
    file_path = os.path.join("data", "sample_threads.txt")
    if not os.path.exists(file_path):
        print(" data/sample_threads.txt not found!")
        return

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # "Thread " se split karke clean list banana
    threads = [t.strip() for t in content.split("Thread ") if t.strip()]

    for idx, thread in enumerate(threads, 1):
        print(f"\n Thread #{idx}: {thread[:60]}...")
        result = analyze_thread(thread)
        
        if "error" in result:
            print(f" AI Error: {result['error']}")
            continue

        level = result["threat_level"].upper()
        category = result["category"]
        iocs = ", ".join(result["iocs"]) if result["iocs"] else "None"
        
        print(f"Threat Level : {level}")
        print(f"Category    : {category}")
        print(f"IOCs Found  : {iocs}")
        print(f" Summary     : {result['summary']}")
        print("-" * 45)

    print("\n✅ Analysis complete!")

if __name__ == "__main__":
    main()