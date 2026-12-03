import pandas as pd

excel_path = r"import_data/result.xlsx"

for sheet_name, df in pd.read_excel(excel_path, sheet_name=None).items():
    if sheet_name == "result":
        continue

    if sheet_name == "products":
        df = df.rename(columns={
            "subscategory_id": "subcategory_id",
            "images": "image"
        })

    if sheet_name == "users":
        df = df.rename(columns={
            "role": "role_id",
            "patronymic": "middle_name"
        })

    if sheet_name == "order_item":
        df.columns = df.columns.str.strip()
        df = df.rename(columns={
            "unit-price": "unit_price",
            "unitz-price": "unit_price"
        })
        sheet_name = "order_items"

    df.to_csv(f"csv/{sheet_name}.csv", index=False, encoding="utf-8-sig")