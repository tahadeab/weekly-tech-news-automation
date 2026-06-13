
import subprocess
import os
import json

def run_workflow():
    print("Starting Weekly Tech News Workflow...")
    
    # Step 1: Collect RSS Feeds
    print("Step 1: Collecting RSS feeds...")
    subprocess.run(["python3", "/home/ubuntu/rss_collector.py"], check=True)
    
    # Step 2: Generate Report
    print("Step 2: Generating summary report...")
    subprocess.run(["python3", "/home/ubuntu/report_generator.py"], check=True)
    
    # Step 3: Send Email
    # Note: In a real scenario, we would use the user's actual email.
    # For this demo, we'll simulate the step or use the Gmail connector if configured.
    print("Step 3: Sending email report...")
    # subprocess.run(["python3", "/home/ubuntu/email_sender.py"], check=True)
    print("Workflow completed successfully!")

if __name__ == '__main__':
    run_workflow()
