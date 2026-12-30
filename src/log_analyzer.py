
import json
import requests
import os
from datetime import datetime

try:
    from .email_alert import send_email_alert
except ImportError:
    from email_alert import send_email_alert



# STEP 1: Read application logs
def read_logs():
    try:
        with open("logs/app.log", "r") as file:
            logs = file.readlines()
        return logs

    except FileNotFoundError:
        print("ERROR: Log file not found")
        return []


# STEP 2: Analyze log levels
def analyze_logs(logs):
    error_count = 0
    info_count = 0
    warning_count = 0
    critical_count = 0
    critical_logs = []
    error_logs =[]

    for log in logs:
        if "CRITICAL" in log:
            critical_count += 1
            critical_logs.append(log.strip())
        elif "ERROR" in logs:
            error_count +=1
            error_logs.append(log.strip())

        elif "ERROR" in log:
            error_count += 1

        elif "INFO" in log:
            info_count += 1

        elif "WARNING" in log:
            warning_count += 1

    return info_count, warning_count, error_count, critical_count, critical_logs,error_logs


# STEP 3: Detect probable root causes
def detect_root_cause(all_incident_logs):
    root_causes = []
    unknown_logs = []

    for log in all_incident_logs:
        matched = False


        if "database" in log.lower():
           if "timeout" in log.lower():
              cause= "Database connection timeout"
           elif "unavailable" in log.lower() or "failed" in log.lower():
              cause ="Database service unavailable"
           else :
              cause = "Possible database connectivity issue"


           if cause not in root_causes:
                root_causes.append(cause)
           matched = True
        if "payment" in log.lower():
            cause =" Possible payment service failure"
            if cause not in root_causes:
                root_causes.append(cause)
            matched = True
        if "connection timeout" in log.lower() or "connection refused" in log.lower():
            cause= "Possible network or connectivity issue"
            if cause not in root_causes:
                root_causes.append(cause)
            matched = True
        if "disk" in log.lower():
            cause=" possible disk space exhaustion"
            if cause not in root_causes:
                root_causes.append(cause)
            matched = True



        if not matched:
            unknown_logs.append(log)

    return root_causes, unknown_logs


# STEP 4: Recommend troubleshooting actions
def recommend_actions(root_causes, unknown_logs):
    actions = []

    for cause in root_causes:

        if "database" in cause.lower():
            actions.append("Check database connectivity and service health")

        if "payment" in cause.lower():
            actions.append("Check payment service logs and API health")

        if "network" in cause.lower():
            actions.append("Check network connectivity and endpoint response")
        if "disk" in cause.lower():
            actions.append("Check disk utilization and clean up unnecessary files")

    if unknown_logs:
        actions.append("Perform manual investigation for unknown incidents")

    return list(dict.fromkeys(actions))
def analyze_severity(incident_status):
    if incident_status == "CRITICAL":
        return "SEV-1:Major production impact"
    elif incident_status == "HIGH":
        return "SEV-2: Significant application impact"
    elif incident_status == "WARNING":
        return "SEV-3: Moderate application impact"
    else:
        return "SEV-4:No major application impact"
def analyze_impact(root_causes):
    impacts = []
    for  cause in root_causes:
        if "database" in cause.lower():
            impacts.append("Database-dependent services may be affected")
        elif "payment" in cause.lower():
            impacts.append("Payment transactions may be affected")
        elif "network" in cause.lower():
            impacts.append("Application connectivity may be affected")
        elif "disk" in cause.lower():
            impacts.append("Application stability may be at risk")
    return impacts
def correlate_incidents(critical_logs):
    correlated = {
        "database":[],
        "payment":[],
        "network":[],
        "disk":[]

    }

    for log in critical_logs:
        log_lower=log.lower()
        if "database" in log_lower:
            correlated["database"].append(log)
        if "payment" in log_lower:
            correlated["payment"].append(log)
        if "network" in log_lower or "connection" in log_lower:
            correlated["network"].append(log)
        if "disk" in log_lower:
            correlated["disk"].append(log)


    return correlated
def generate_incident_summary(critical_count,error_count,warning_count):
    total_incidents=critical_count+error_count+warning_count
    return total_incidents
def identify_most_affected_service(correlated_logs):
    most_affected =max(
        correlated_logs,
        key=lambda service:len(correlated_logs[service])

    )
    if len(correlated_logs[most_affected])==0:
        return "No affected service identified"
    return most_affected
def create_final_summary(total_incidents,incident_status,priority,severity,most_affected_service):
    summary = f"""
PRODUCTION INCIDENT SUMMARY
---------------------------
Total Incidents:{total_incidents}
Incident Status:{incident_status}
Priority:{priority}
severity:{severity}
most affected service:{most_affected_service}
"""
    return summary
def save_incident_history(incident_data):
    try:
        with open ("reports/incident_history.json","r") as file:
            history =json.load(file)
    except FileNotFoundError:
       history=[]
    history.append(incident_data)
    with open ("reports/incident_history.json","w") as file:
        json.dump(history,file,indent=4)
def read_incident_history():
    try:
        with open("reports/incident_history.json","r") as file:
            history = json.load(file)
        return history
    except FileNotFoundError:
        return[]
def detect_recurring_incidents(current_root_causes,history):
    recurring =[]
    for cause in current_root_causes:
        count=0
        for old_report in history [:-1]:
            if cause in old_report["root_causes"]:
                count +=1
        if count > 0:
            recurring.append(cause)
    return recurring
def analyze_incident_trend(current_critical,history):
    if len(history)<2:
        return "Not enough historical data"
    previous_critical =history[-2]["critical_count"]
    difference=current_critical-previous_critical
    if difference > 0:
        return f"Critical incidents increased by {difference}"
    elif difference < 0:
        return f"Critical incidents increased by {difference}"
    else:
        return "Critical incidents remain unchanged"
def prepare_ai_input(incident_data):
    ai_input={
        "incident status":incident_data["incident_status"],
        "priority":incident_data["priority"],
        "severity":incident_data["severity"],
        "root_causes":incident_data["root_causes"],
        "incident_impacts":incident_data["incident_impacts"],
        "recommended_actions":incident_data["recommended_actions"],
        "most_affected_service":incident_data["most_affected_service"],
        "recurring_incidents":incident_data["recurring_incidents"],
        "incident_trend":incident_data["incident_trend"]
    }
    return ai_input


# STEP 5: Generate incident reports

def create_ai_prompt(ai_input):

    prompt = f"""
You are an experienced Production Support and DevOps engineer.

Analyze the following production incident:

{json.dumps(ai_input, indent=4)}

Provide:

1. Incident explanation.
2. Probable root cause.
3. Business and application impact.
4. Recommended troubleshooting steps.
5. Preventive measures.

Do not assume unknown facts. Clearly identify uncertainty.
"""

    return prompt

def get_ai_analysis(ai_prompt):

    ollama_url = os.getenv(
        "OLLAMA_URL",
        "http://host.docker.internal:11434/api/generate"
    )

    try:
        response = requests.post(
            ollama_url,
            json={
                "model": "llama3.2:3b",
                "prompt": ai_prompt,
                "stream": False
            },
            timeout=120
        )

        if response.status_code == 200:
            result = response.json()
            return result["response"]
        else:
            return f"AI analysis failed: {response.status_code}"

    except requests.exceptions.RequestException as error:
        return f"AI connection error: {error}"


def generate_report(info_count, warning_count, error_count, critical_count, critical_logs):

    report_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 1. Determine incident status
    if critical_count > 0:
        incident_status = "CRITICAL"
    elif error_count > 0:
        incident_status = "HIGH"
    elif warning_count > 0:
        incident_status = "WARNING"
    else:
        incident_status = "HEALTHY"

    # 2. Determine priority
    if incident_status == "CRITICAL":
        priority = "P1"
    elif incident_status == "HIGH":
        priority = "P2"
    elif incident_status == "WARNING":
        priority = "P3"
    else:
        priority = "P4"

    if priority == "P1":
        priority_description = "Immediate action required"
    elif priority == "P2":
        priority_description = "Urgent investigation required"
    elif priority == "P3":
        priority_description = "Monitor and investigate"
    else:
        priority_description = "No immediate action required"

    # 3. Detect root causes and recommend actions
    root_cause, unknown_logs = detect_root_cause(all_incident_logs)

    impacts = analyze_impact(root_cause)
    correlated_logs = correlate_incidents(critical_logs)

    # 4. Read historical incidents
    history = read_incident_history()

    recurring_incidents = detect_recurring_incidents(
        root_cause, history
    )

    incident_trend = analyze_incident_trend(
        critical_count, history
    )

    print("INCIDENT TREND:", incident_trend)

    # 5. Generate recommendations and severity
    actions = recommend_actions(root_cause, unknown_logs)
    severity = analyze_severity(incident_status)

    total_incidents = generate_incident_summary(
        critical_count, error_count, warning_count
    )

    most_affected_service = identify_most_affected_service(
        correlated_logs
    )

    print("MOST AFFECTED SERVICE:", most_affected_service)

    # 6. Generate final summary
    final_summary = create_final_summary(
        total_incidents,
        incident_status,
        priority,
        severity,
        most_affected_service
    )

    # 7. Create structured incident data
    incident_data = {
        "report_generated_at": report_time,
        "info_count": info_count,
        "warning_count": warning_count,
        "error_count": error_count,
        "critical_count": critical_count,
        "incident_status": incident_status,
        "priority": priority,
        "root_causes": root_cause,
        "unknown_incidents": unknown_logs,
        "recommended_actions": actions,
        "priority_description": priority_description,
        "severity": severity,
        "incident_impacts": impacts,
        "correlated_incidents": correlated_logs,
        "total_incidents": total_incidents,
        "most_affected_service": most_affected_service,
        "final_summary": final_summary,
        "recurring_incidents": recurring_incidents,
        "incident_trend": incident_trend,
        "critical_logs": critical_logs,
    }

    # 8. Prepare AI input
    ai_input = prepare_ai_input(incident_data)

    print("\nSTRUCTURED AI INPUT:")
    print(ai_input)

    # 9. Generate AI prompt
    ai_prompt = create_ai_prompt(ai_input)

    print("\nGENERATED AI PROMPT:")
    print(ai_prompt)

    # 10. Get AI analysis
    ai_analysis = get_ai_analysis(ai_prompt)

    print("\nAI-GENERATED INCIDENT ANALYSIS:")
    print(ai_analysis)

    # Add AI analysis to structured data
    incident_data["ai_analysis"] = ai_analysis

    # 11. Create text report
    report = f"""
=========== PRODUCTION INCIDENT REPORT ================

INFO COUNT: {info_count}
WARNING COUNT: {warning_count}
ERROR COUNT: {error_count}
CRITICAL COUNT: {critical_count}

REPORT GENERATED AT: {report_time}
INCIDENT STATUS: {incident_status}
INCIDENT PRIORITY: {priority}
PRIORITY DESCRIPTION: {priority_description}
SEVERITY: {severity}

TOTAL INCIDENTS: {total_incidents}
MOST AFFECTED SERVICE: {most_affected_service}
FINAL SUMMARY: {final_summary}

INCIDENT TREND: {incident_trend}

PROBABLE ROOT CAUSES:
{chr(10).join(root_cause)}

INCIDENT IMPACTS:
{chr(10).join(impacts)}

CORRELATED INCIDENTS:
{chr(10).join(
    [f"Database: {log}" for log in correlated_logs["database"]] +
    [f"Payment: {log}" for log in correlated_logs["payment"]] +
    [f"Network: {log}" for log in correlated_logs["network"]] +
    [f"Disk: {log}" for log in correlated_logs["disk"]]
)}

RECOMMENDED ACTIONS:
{chr(10).join(actions)}

RECURRING INCIDENTS:
{chr(10).join(recurring_incidents) if recurring_incidents else "No recurring incidents detected"}

AI-GENERATED INCIDENT ANALYSIS:
{ai_analysis}

CRITICAL INCIDENTS:
"""

    # 12. Add critical incidents
    for incident in critical_logs:
        report += incident + "\n"

    # 13. Add unknown incidents
    report += "\nUNKNOWN INCIDENTS:\n"

    if unknown_logs:
        for incident in unknown_logs:
            report += incident + "\n"
    else:
        report += "No unknown incidents detected\n"

    report += "\n===============================================\n"

    # 14. Save incident history after AI analysis is included
    save_incident_history(incident_data)

    history = read_incident_history()
    print("TOTAL HISTORICAL REPORTS:", len(history))

    # 15. Save JSON report
    with open("reports/incident_data.json", "w") as file:
        json.dump(incident_data, file, indent=4)

    # 16. Save text report
    with open("reports/incident_report.txt", "w") as file:
        file.write(report)
    # send  auatomated p1 email alert
    send_email_alert(incident_data)

    # 17. Display reports
    print("CHECK AI IN REPORT:", "AI-GENERATED INCIDENT ANALYSIS:" in report)
    print("CHECK REPORT LENGTH:", len(report))

    print("\nREPORT GENERATED SUCCESSFULLY!")
    print(report)
    print(incident_data)



# STEP 6: Main program execution
def run_analysis():

    global all_incident_logs

    logs = read_logs()

    if not logs:
        return {
            "status": "error",
            "message": "No logs available"
        }

    info, warning, error, critical, critical_logs, error_logs = analyze_logs(logs)

    all_incident_logs = error_logs + critical_logs

    generate_report(
        info,
        warning,
        error,
        critical,
        critical_logs
    )

    with open("reports/incident_data.json", "r") as file:
        data = json.load(file)

    return data


if __name__ == "__main__":
    result = run_analysis()
    print(result)
