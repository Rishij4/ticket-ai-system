import os
import google.generativeai as genai
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-pro")
def analyze_ticket(text):
    prompt = f"""
You are an intelligent IT support assistant.


Analyze the user issue and return ONLY JSON:


{{
  "category": "",
  "summary": "",
  "severity": "",
  "sentiment": "",
  "department": "",
  "priority": "",
  "resolution_path": "",
  "auto_reply": ""
}}


Rules:


1. Category must be one of:
Database, Server, Access, Payroll, HR, Bug, Marketing, Legal


2. Match category STRICTLY based on issue meaning.


3. Priority:
- Critical → system down, server crash
- High → login/access issues
- Medium → bugs
- Low → general queries


4. Resolution:
- Critical/High → Assign
- Medium/Low → Auto


5. Auto reply must be:
- Human-like
- Specific to issue
- Helpful


Example:
User: "server down"
→ "We are experiencing a server outage. Our DevOps team has been notified and is working to resolve it urgently."


User Issue:
{text}
"""

    try:
        response = model.generate_content(prompt)
        output = response.text


        import json


        # ✅ STEP 1: Extract JSON
        start = output.find("{")
        end = output.rfind("}") + 1
        json_str = output[start:end]


        # ✅ STEP 2: Convert to dict
        result = json.loads(json_str)


        # ✅ STEP 3: Fix category (fallback)
        valid_categories = [
            "Database", "Server", "Payroll",
            "HR", "Access", "Bug",
            "Marketing", "Legal"
        ]


        if result.get("category") not in valid_categories:
            text_lower = text.lower()


            if "server" in text_lower:
                result["category"] = "Server"
            elif "database" in text_lower:
                result["category"] = "Database"
            elif "password" in text_lower or "login" in text_lower:
                result["category"] = "Access"
            elif "salary" in text_lower or "payroll" in text_lower:
                result["category"] = "Payroll"
            elif "leave" in text_lower:
                result["category"] = "HR"
            else:
                result["category"] = "Access"


        # ✅ STEP 4: Return final data
        return {
            "category": result.get("category", "Access"),
            "summary": result.get("summary", text),
            "severity": result.get("severity", "Low"),
            "sentiment": result.get("sentiment", "Neutral"),
            "department": result.get("department", "General"),
            "priority": result.get("priority", "Low"),
            "confidence": 90,
            "time_estimate": "30 minutes",
            "resolution_path": result.get("resolution_path", "Auto")
        }


    except Exception as e:
        print("Gemini Error:", e)


        return {
            "category": "Access",
            "summary": text,
            "severity": "Low",
            "sentiment": "Neutral",
            "department": "General",
            "priority": "Low",
            "confidence": 50,
            "time_estimate": "30 minutes",
            "resolution_path": "Auto"
        }

def generate_auto_reply(text, result):
    category = result.get("category")


    if category == "HR":
        return "Please use the HR portal.\nWas this helpful? Yes / No"


    elif category == "Billing":
        return "Please check your transactions or contact finance.\nWas this helpful? Yes / No"


    elif category == "Server":
        return "Server issue detected. Team is working on it.\nWas this helpful? Yes / No"


    elif category == "Access":
        return "Try resetting your password or contact IT.\nWas this helpful? Yes / No"


    else:
        return "Issue handled automatically. Contact support if needed.\nWas this helpful? Yes / No"
def route_ticket(category, severity):
    mapping = {
        "Database": ("Engineering", "Critical"),
        "Server": ("DevOps", "Critical"),
        "Payroll": ("Finance", "Low"),
        "HR": ("HR", "Low"),
        "Access": ("IT", "High"),
        "Bug": ("Engineering", "Medium"),
        "Marketing": ("Marketing", "Low"),
        "Legal": ("Legal", "High"),
    }


    return mapping.get(category, ("General", "Low"))
