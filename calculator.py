from pyscript import document, display

def compute_performance(event):
    # Clear output
    document.querySelector("#output").innerHTML = ""
    
    # Get all input values
    first_name = document.getElementById("firstName").value.strip()
    last_name = document.getElementById("lastName").value.strip()
    grade_section = document.getElementById("gradeSection").value.strip()
    student_id = document.getElementById("studentID").value.strip()
    
    # Check if student info is filled
    if not first_name or not last_name or not grade_section or not student_id:
        display("⚠️ Please fill in all student information fields!", target="output")
        return
    
    # Get attendance values
    total_days_val = document.getElementById("totalDays").value
    days_present_val = document.getElementById("daysPresent").value
    
    if not total_days_val or not days_present_val:
        display("⚠️ Please fill in attendance record!", target="output")
        return
    
    total_days = float(total_days_val)
    days_present = float(days_present_val)
    
    if total_days <= 0:
        display("⚠️ Total school days must be greater than 0!", target="output")
        return
    
    # Get assessment scores
    drill1_val = document.getElementById("drill1").value
    drill2_val = document.getElementById("drill2").value
    seatwork1_val = document.getElementById("seatwork1").value
    seatwork2_val = document.getElementById("seatwork2").value
    skills_test_val = document.getElementById("skillsTest").value
    
    if not drill1_val or not drill2_val or not seatwork1_val or not seatwork2_val or not skills_test_val:
        display("Please fill in all assessment scores!!!!!!", target="output")
        return
    
    drill1 = float(drill1_val)
    drill2 = float(drill2_val)
    seatwork1 = float(seatwork1_val)
    seatwork2 = float(seatwork2_val)
    skills_test = float(skills_test_val)
    
    # Weights for assessments
    weights = [0.10, 0.10, 0.15, 0.15, 0.50]
    
    # Calculate attendance percentage
    attendance_percentage = (days_present / total_days) * 100
    days_absent = total_days - days_present
    
    # Calculate drill average
    drill_average = (drill1 + drill2) / 2
    
    # Calculate seatwork average
    seatwork_average = (seatwork1 + seatwork2) / 2
    
    # Calculate weighted assessment score
    weighted_assessment_score = (
        drill1 * weights[0] +
        drill2 * weights[1] +
        seatwork1 * weights[2] +
        seatwork2 * weights[3] +
        skills_test * weights[4]
    )
    
    # Final rating (10% attendance + 90% weighted assessment)
    final_rating = (attendance_percentage * 0.10) + (weighted_assessment_score * 0.90)
    
    # Determine remarks
    if final_rating >= 90:
        remarks = "Outstanding!"
    elif final_rating >= 85:
        remarks = "Very Satisfactory!"
    elif final_rating >= 80:
        remarks = "Satisfactory"
    elif final_rating >= 75:
        remarks = "Fairly Satisfactory"
    else:
        remarks = "Needs Improvement"
    
    result = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
STUDENT PERFORMANCE REPORT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⟡ STUDENT INFORMATION
   Name: {first_name} {last_name}
   Grade & Section: {grade_section}
   Student ID: {student_id}

⟡ ATTENDANCE RECORD
   Total School Days: {int(total_days)}
   Days Present: {int(days_present)}
   Days Absent: {int(days_absent)}
   Attendance Rate: {attendance_percentage:.2f}%

⟡ ASSESSMENT SCORES
   Drill 1: {drill1:.2f}
   Drill 2: {drill2:.2f}
   Drill Average: {drill_average:.2f}
   
   Seatwork 1: {seatwork1:.2f}
   Seatwork 2: {seatwork2:.2f}
   Seatwork Average: {seatwork_average:.2f}
   
   Skills Test: {skills_test:.2f}

⟡ COMPUTED GRADES
   Weighted Assessment: {weighted_assessment_score:.2f}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
. ݁₊ ⊹ . ݁˖ . ݁ FINAL RATING: {final_rating:.2f} . ݁₊ ⊹ . ݁˖ . ݁
   Remarks: {remarks}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    
    display(result, target="output")