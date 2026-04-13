from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv
from datetime import datetime
from job_apply_pro.job_apply_pro import run_recruitment_pipeline
import os
import json
import asyncio
import re

load_dotenv()
app = Flask(__name__)
app.secret_key = "supersecretkey"

# === ROUTES ===
@app.route("/about")
def jobapply_about():
    current_year = datetime.now().year
    return render_template("home_about.html", year=current_year)

@app.route("/", methods=["GET", "POST"])
def jobapply():
    current_year = datetime.now().year

    # Default values (for GET or failed POST)
    old_values = {
        "hiring_manager_email": "virenderfullstack@gmail.com",
        "job_requirement": "",
        "reparse": False
    }
    
    if request.method == "POST":
        # Extract inputs from form
        hiring_manager_email = request.form.get("hiring_manager_email", "").strip()
        job_requirement = request.form.get("job_requirement", "").strip()
        reparse = request.form.get("reparse", "off") == "on"
    
        # Store old values back so template can reuse them
        old_values = {
            "hiring_manager_email": hiring_manager_email,
            "job_requirement": job_requirement,
            "reparse": reparse
        }

        # 1. Empty fields
        if not hiring_manager_email or not job_requirement:
            flash("All fields are required. Please fill out the form completely.", "danger")
            return render_template("home.html", year=current_year, old=old_values)

        # 2. Email format
        email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(email_pattern, hiring_manager_email):
            flash("Invalid email format for Hiring Manager Email.", "danger")
            return render_template("home.html", year=current_year, old=old_values)

        # 3. JD min length
        if len(job_requirement) < 30:
            flash("Job description is too short. Please paste the full requirement.", "warning")
            return render_template("home.html", year=current_year, old=old_values)

        try:
            result = asyncio.run(run_recruitment_pipeline(
                job_requirement,
                hiring_manager_email,
                reparse
            ))

            safe_result = result.to_dict() if hasattr(result, "to_dict") else result
            if isinstance(safe_result, str):
                safe_result = json.loads(safe_result)
            print("Pipeline Result:", safe_result.final_output)
            if safe_result.final_output:

                # Extract email domain
                domain = hiring_manager_email.split("@")[1]     # e.g., gmail.com

                # Timestamp in format: 2025_12_03_01_11_13
                timestamp = datetime.now().strftime("%Y_%m_%d_%H_%M_%S")

                # Filename
                filename = f"{domain}_{timestamp}.json"

                # Folder to store saved pipeline results
                save_dir = "job_apply_pro/history"
                os.makedirs(save_dir, exist_ok=True)

                # Full file path
                filepath = os.path.join(save_dir, filename)

                # Save JSON file
                with open(filepath, "w", encoding="utf-8") as f:
                    json.dump(safe_result.final_output, f, ensure_ascii=False, indent=4)

                flash(f"Job application email sent successfully and saved as {filename}", "success")

            else:
                flash(f"Failed to send email: {safe_result.get('error')}", "danger")

        except Exception as e:
            flash(f"An error occurred: {str(e)}", "danger")

        # Continue to next step
        return redirect(url_for("jobapply"))

    # GET Request
    return render_template("home.html", year=current_year, old=old_values)





# === MAIN ===
if __name__ == "__main__":
    debug_mode = os.getenv("DEBUG", "False").lower() in ("true", "1", "t")
    port = int(os.getenv("PORT", 5000))
    app.run(debug=debug_mode, port=port)