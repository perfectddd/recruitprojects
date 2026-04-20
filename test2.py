import os
import re
import cv2
import pytesseract
import pandas as pd
from pdf2image import convert_from_path
import tkinter as tk
from tkinter import filedialog, messagebox
import numpy as np

# path tesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

poppler_path = r"C:\poppler\Library\bin"

output_folder = "output"
os.makedirs(output_folder, exist_ok=True)


def preprocess(image):

    img = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    img = cv2.threshold(img,150,255,cv2.THRESH_BINARY)[1]

    return img


def extract_data(text):

    id_pattern = r"\d{13}"

    date_pattern = r"\d{1,2}/\d{1,2}/\d{4}"

    name_pattern = r"[ก-๙]+\s[ก-๙]+"

    id_card = re.findall(id_pattern, text)

    dates = re.findall(date_pattern, text)

    names = re.findall(name_pattern, text)

    return id_card, names, dates


def process_pdf(file_path):

    images = convert_from_path(file_path, poppler_path=poppler_path)

    data = []

    for img in images:

        img = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)

        img = preprocess(img)

        text = pytesseract.image_to_string(img, lang="tha+eng")

        ids, names, dates = extract_data(text)

        for i in range(len(ids)):

            data.append({
                "เลขบัตร": ids[i] if i < len(ids) else "",
                "ชื่อ": names[i] if i < len(names) else "",
                "วันที่": dates[i] if i < len(dates) else ""
            })

    df = pd.DataFrame(data)

    output_file = os.path.join(output_folder, "result.xlsx")

    df.to_excel(output_file, index=False)

    return output_file


def select_pdf():

    file_path = filedialog.askopenfilename(filetypes=[("PDF files","*.pdf")])

    if file_path:

        output = process_pdf(file_path)

        messagebox.showinfo("เสร็จแล้ว", f"บันทึกไฟล์\n{output}")


root = tk.Tk()

root.title("PDF OCR Reader")

root.geometry("400x200")

label = tk.Label(root, text="โปรแกรมอ่าน PDF → Excel", font=("Arial",14))

label.pack(pady=20)

btn = tk.Button(root, text="เลือก PDF", command=select_pdf)

btn.pack()

root.mainloop()