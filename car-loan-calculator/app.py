from flask import Flask, render_template, request

app = Flask(__name__)

# ฟังก์ชันคำนวณสินเชื่อรถยนต์ 1 รุ่น
def calculate(name, price, discount_amount, discount_rate, down_amount, down_rate, interest_rate, years):
    # คำนวณส่วนลด
    if discount_amount > 0:
        discount_rate = (discount_amount / price) * 100 if price else 0
    else:
        discount_amount = price * (discount_rate / 100)
    discounted_price = price - discount_amount

    # คำนวณเงินดาวน์
    if down_amount > 0:
        down_rate = (down_amount / discounted_price) * 100 if discounted_price else 0
    else:
        down_amount = discounted_price * (down_rate / 100)

    # ยอดกู้และดอกเบี้ย
    loan_amount = discounted_price - down_amount
    total_interest = loan_amount * (interest_rate / 100) * years
    total_amount = loan_amount + total_interest

    # งวดการชำระ
    months = years * 12
    monthly_payment = total_amount / months if months else 0

    return {
        "name": name,
        "original_price": price,
        "discount_amount": discount_amount,
        "discount_rate": discount_rate,
        "discounted_price": discounted_price,
        "down_amount": down_amount,
        "down_rate": down_rate,
        "interest_rate": interest_rate,
        "loan_amount": loan_amount,
        "total_interest": total_interest,
        "total_amount": total_amount,
        "monthly_payment": monthly_payment,
        "months": months,
        "years": years
    }

@app.route('/', methods=['GET', 'POST'])
def index():
    results = []
    num_cars = int(request.args.get('num_cars', 1))

    if request.method == 'POST':
        num_cars = int(request.form.get('num_cars', 1))
        for i in range(1, num_cars + 1):
            name = request.form.get(f'car_name{i}')
            price = float(request.form.get(f'car_price{i}', 0))
            disc_amt = float(request.form.get(f'discount_amount{i}', 0))
            disc_pct = float(request.form.get(f'discount_percent{i}', 0))
            down_amt = float(request.form.get(f'down_amount{i}', 0))
            down_pct = float(request.form.get(f'down_percent{i}', 0))
            rate = float(request.form.get(f'interest_rate{i}', 0))
            yrs = int(request.form.get(f'years{i}', 0))
            results.append(calculate(name, price, disc_amt, disc_pct, down_amt, down_pct, rate, yrs))

    return render_template('index.html', results=results, num_cars=num_cars)

if __name__ == '__main__':
    app.run(debug=True)
