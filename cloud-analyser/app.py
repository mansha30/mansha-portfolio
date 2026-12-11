from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/check', methods=['POST'])
def check_security():
    public_access = request.form.get('public_access')
    encryption = request.form.get('encryption')
    mfa = request.form.get('mfa')

    checks = {
        "Public Access": "Risk" if public_access == "yes" else "Safe",
        "Data Encryption": "Safe" if encryption == "yes" else "Risk",
        "Multi-Factor Authentication": "Safe" if mfa == "yes" else "Risk"
    }

    risk_count = list(checks.values()).count("Risk")

    if risk_count >= 2:
        risk_level = "High"
    elif risk_count == 1:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return render_template(
        'index.html',
        checks=checks,
        risk_level=risk_level
    )


if __name__ == '__main__':
    app.run(debug=True)