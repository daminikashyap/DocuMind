from pathlib import Path
import pymupdf

folder = Path("data")
folder.mkdir(exist_ok=True)

docs = {
    "concurrent_manager_guide.pdf": [
        "Concurrent Manager Troubleshooting. If requests stay in Pending status, first check whether the Internal Concurrent Manager is running. Compare the Actual and Target process counts on the Administer Managers screen.",
        "If Actual is lower than Target, read the manager log file for errors. Confirm the database is reachable. Restart the manager only after approval from the on-call lead.",
    ],
    "weblogic_guide.pdf": [
        "WebLogic Slow Response. Check server health in the Administration Console. Look for stuck threads and high heap memory use.",
        "Before restarting a managed server, collect thread dumps and save the server logs. Inform the application owner.",
    ],
    "linux_disk_guide.pdf": [
        "Linux Disk Full. Run df -h to see which file system is full. Run du -sh on its folders to find the largest ones.",
        "Do not delete database files or unknown files. Archive old logs as per the retention rule and raise a ticket if space is still low.",
    ],
    "database_lock_guide.pdf": [
        "Database Blocking Sessions. When users report a frozen screen, check for blocking sessions and note the session ID and user.",
        "Contact the owner of the blocking session and ask them to commit or roll back. Killing a session needs approval from the DBA lead.",
    ],
    "incident_policy.pdf": [
        "Incident Priority Policy. P1 means a full outage and must be acknowledged within 15 minutes. P2 means a major function is affected and must be acknowledged within 30 minutes.",
        "Every P1 incident needs a root cause report within 3 working days.",
    ],
}

for name, pages in docs.items():
    pdf = pymupdf.open()
    for text in pages:
        page = pdf.new_page()
        page.insert_textbox((72, 72, 523, 770), text, fontsize=12)
    pdf.save(folder / name)
    print("Created", name)