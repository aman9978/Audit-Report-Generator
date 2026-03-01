from flask import Flask, render_template, request, send_file
from docxtpl import DocxTemplate

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def generate():
    if request.method == "POST":

        doc = DocxTemplate("AUDIT REPORT.docx")

        context = {
            "audit_date": request.form["audit_date"],
            "company_a_name": request.form["company_a_name"],
            "company_b_name": request.form["company_b_name"],
            "company_a_contact": request.form["company_a_contact"],
            "company_b_contact": request.form["company_b_contact"],
            "total_revenue": request.form["total_revenue"],
        }

        doc.render(context)
        doc.save("Generated_Audit_Report.docx")

        return send_file("Generated_Audit_Report.docx", as_attachment=True)

    return render_template("form.html")


if __name__ == "__main__":
    app.run(debug=True)