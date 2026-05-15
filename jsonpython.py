import json

# اسم الملف الأصلي
input_file = "dataset_semi_final.json"

# اسم الملف الجديد
output_file = "darjaBrk.json"

# قراءة الملف
with open(input_file, "r", encoding="utf-8") as f:
    data = json.load(f)

# استخراج darja فقط
new_data = []

for item in data:
    if "darja" in item:
        new_data.append({
            "darja": item["darja"]
        })

# حفظ الملف الجديد
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(new_data, f, ensure_ascii=False, indent=2)

print("تم إنشاء الملف:", output_file)