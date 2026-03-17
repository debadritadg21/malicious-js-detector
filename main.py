from extractor import extract_scripts
from analyzer import analyze_script
from utils import print_report


def main():
    print("\n" + "=" * 80)
    print(" Malicious JavaScript Detector")
    print("=" * 80)

    url = input("\nEnter website URL to scan: ").strip()

    if not url.startswith("http"):
        print("Please enter a valid URL (include http/https)")
        return

    print("\n[+] Connecting to target website...")
    
    
    scripts = extract_scripts(url)

    if not scripts:
        print(" No JavaScript found on this page.")
        return

    print(f"[+] Successfully extracted {len(scripts)} scripts.")
    print("[+] Starting security analysis...\n")

    results = []

   
    for i, script in enumerate(scripts, start=1):
        print(f"Analyzing script {i}/{len(scripts)}...")
        result = analyze_script(script)
        results.append(result)

    print("\n[+] Analysis complete. Generating report...\n")

   
    print_report(results)

    print(" Scan finished.\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n Scan interrupted by user.")
    except Exception as e:
        print(f"\n Unexpected error occurred: {e}")