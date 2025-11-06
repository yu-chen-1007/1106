from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        height = float(request.form['height']) / 100  # cm -> m
        weight = float(request.form['weight'])
        bmi = round(weight / (height ** 2), 2)

        # 判斷健康狀態
        if bmi < 18.5:
            status = "體重過輕"
        elif 18.5 <= bmi < 24:
            status = "正常範圍"
        elif 24 <= bmi < 27:
            status = "過重"
        elif 27 <= bmi < 30:
            status = "輕度肥胖"
        elif 30 <= bmi < 35:
            status = "中度肥胖"
        else:
            status = "重度肥胖"

        return render_template('result.html', bmi=bmi, status=status)
    except:
        return render_template('result.html', bmi=None, status="輸入有誤，請重新輸入")

if __name__ == '__main__':
    app.run(debug=True)
