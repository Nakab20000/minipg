import os
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
from flyweight import ProductFactory, ConsignmentItem

app = Flask(__name__)

# ตั้งค่าโฟลเดอร์เก็บไฟล์
UPLOAD_FOLDER = os.path.join(app.root_path, "static", "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# เก็บรายการสินค้า
items = []

@app.route("/")
def index():
    return render_template("index.html", items=items)

@app.route("/add", methods=["GET", "POST"])
def add_item():
    if request.method == "POST":
        name = request.form["product_name"]
        description = request.form["description"]
        price = float(request.form["price"])
        seller = request.form["seller_name"]

        # อัปโหลดรูป
        file = request.files.get("image")
        filename = None
        if file and file.filename != "":
            filename = secure_filename(file.filename)
            os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
            file_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            file.save(file_path)
        else:
            filename = None  # ไม่มีไฟล์ให้บันทึก


        # สร้าง flyweight และ item
        flyweight = ProductFactory.get_flyweight(name, description, filename)
        item = ConsignmentItem(flyweight, price, seller)
        items.append(item)

        return redirect(url_for("index"))  # กลับไปหน้ารายการ

    # GET request
    return render_template("add_item.html")

if __name__ == "__main__":
    app.run(debug=True)
