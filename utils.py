def print_report(results):
    print("\n" + "=" * 60)
    print(" MALICIOUS JAVASCRIPT SCAN REPORT ..")
    print("=" * 80 + "\n")

    total_scripts = len(results)
    high_risk = sum(1 for r in results if r["risk"] == "HIGH")

    print(f" Total Scripts Scanned: {total_scripts}")
    print(f" High Risk Scripts: {high_risk}\n")

    for i, result in enumerate(results, start=1):
        print(f"Script #{i}")
        print("-" * 80)

        print(f"Source: {result['source']}")
        print(f"Risk Level: {result['risk']} (Score: {result['score']})")

        
        if result["risk"] == "HIGH":
            print("🧠 Insight: This script shows strong indicators of malicious behavior.")
        elif result["risk"] == "MEDIUM":
            print("🧠 Insight: This script contains some suspicious patterns. Review recommended.")
        else:
            print("🧠 Insight: No major threats detected from this script.")

        
        if result["findings"]:
            print("\n🔎 Detailed Findings:")
            for issue in result["findings"]:
                print(f"  ➤ {issue}")
        else:
            print("\n No suspicious activity has been detected.")

        print("\n" + "=" * 80 + "\n")