import pytesseract
from pdf2image import convert_from_path
import pandas as pd
import os

# path tesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

from pdf2image import convert_from_path

pdf_path = r"C:\Users\User\Pytron\input\sample.pdf"

images = convert_from_path(
    pdf_path,
    poppler_path=r"C:\poppler\Library\bin"
)

print(len(images))

data = []

for img in images:

    text = pytesseract.image_to_string(img, lang="tha+eng")

    lines = text.split("\n")

    name = ""
    age = ""
    province = ""

    for line in lines:

        if "ชื่อ" in line:
            name = line.replace("ชื่อ:", "").strip()

        if "อายุ" in line:
            age = line.replace("อายุ:", "").strip()

        if "จังหวัด" in line:
            province = line.replace("จังหวัด:", "").strip()

            data.append({
                "ชื่อ": name,
                "อายุ": age,
                "จังหวัด": province
            })

df = pd.DataFrame(data)

os.makedirs("output", exist_ok=True)

df.to_excel("output/result.xlsx", index=False)

print("บันทึกไฟล์สำเร็จ").0