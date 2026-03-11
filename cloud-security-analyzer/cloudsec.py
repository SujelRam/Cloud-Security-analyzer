import argparse
import subprocess
import os

# Get the directory where cloudsec.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def run(cmd):
    """Run a command in the cloud-security-analyzer directory"""
    subprocess.run(cmd, shell=True, cwd=BASE_DIR)

def scan(services):
    print("🔍 Starting Cloud Security Scan...\n")

    if "s3" in services:
        run("python collector/s3_collector.py")
        run("python processor/s3_processor.py")
        run("python detector/s3_detector.py")
        run("python detector/s3_ml_detector.py")

    if "iam" in services:
        run("python collector/iam_collector.py")
        run("python processor/iam_processor.py")
        run("python detector/iam_detector.py")
        run("python detector/iam_ml_detector.py")
    
    if "ec2" in services:
        run("python collector/ec2_collector.py")
        run("python processor/ec2_processor.py")
        run("python detector/ec2_detector.py")

    run("python reporter/final_report_generator.py")
    run("python reporter/summary_generator.py")

    print("\n✅ Security scan completed.")
    print("📄 Reports generated in /reports folder")

parser = argparse.ArgumentParser(
    description="Intelligent Cloud Infrastructure Security Analyzer (CLI)"
)

parser.add_argument(
    "command",
    choices=["scan"],
    help="Action to perform"
)

parser.add_argument(
    "--services",
    nargs="+",
    choices=["iam", "s3", "EC2"],
    default=["iam", "s3", "EC2"],
    help="Cloud services to analyze"
)

args = parser.parse_args()

if args.command == "scan":
    scan(args.services)

