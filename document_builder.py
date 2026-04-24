import pandas as pd
from langchain_core.documents import Document

# read dataset
df = pd.read_csv("FashionDataset.csv")

# clean MRP column
df["MRP"] = (
    df["MRP"]
    .astype(str)
    .str.replace("Rs", "", regex=False)
    .str.replace("\n", "", regex=False)
    .str.strip()
)
df["MRP"] = pd.to_numeric(df["MRP"], errors="coerce")
df["MRP"] = df["MRP"].fillna(-1)

df["Category"] = (
    df["Category"].astype(str).str.replace("-Women","",regex=False)
)

# creates structured product catalog.
def structure_product():
    hierarchy = {}
    for _, row in df.iterrows():
        category = row["Category"]
        brand = row["BrandName"]
        product = {
            "description": row["Deatils"],
            "sizes": row["Sizes"],
            "price": row["SellPrice"],
            "mrp": row["MRP"],
            "discount": row["Discount"]
        }
        if category not in hierarchy:
            hierarchy[category] = {}
        if brand not in hierarchy[category]:
            hierarchy[category][brand] = []
        hierarchy[category][brand].append(product)
    return hierarchy

# Each (Category + Brand) becomes one document and 
def langchain_docs():
    hierarchy = structure_product()
    documents = []
    for category in hierarchy:
        for brand in hierarchy[category]:
            product_block = ""
            for product in hierarchy[category][brand]:
                product_block += f"""
    Description: {product['description']}
    Sizes: {product['sizes']}
    Price: {product['price']}
    MRP: {product['mrp']}
    Discount: {product['discount']}
    ---
    """
            doc = Document(
                page_content=f"""
    Category: {category}
    Brand: {brand}
    Products:
    {product_block}
    """,
                metadata={
                    "category": category,
                    "brand": brand
                }
            )
            documents.append(doc)
    return documents


if __name__  == "__main__":
    docs = langchain_docs()
    print("Total documents created:", len(docs))

