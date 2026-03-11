import csv

high = medium = low = 0

with open("reports/final_security_report.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["severity"] == "HIGH":
            high += 1
        elif row["severity"] == "MEDIUM":
            medium += 1
        else:
            low += 1

with open("reports/summary_report.txt", "w") as f:
    f.write("CLOUD SECURITY ANALYSIS SUMMARY\n")
    f.write("===============================\n\n")
    f.write(f"HIGH RISK ALERTS   : {high}\n")
    f.write(f"MEDIUM RISK ALERTS : {medium}\n")
    f.write(f"LOW RISK ALERTS    : {low}\n\n")
    f.write("Recommendation:\n")
    f.write("- Review HIGH risk alerts immediately\n")
    f.write("- Apply least privilege principle\n")
    f.write("- Monitor anomalies continuously\n")

print("Summary report generated successfully.")
