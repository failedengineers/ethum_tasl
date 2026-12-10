
import pandas as pd

df = pd.read_csv("contacts.csv", dtype=str).fillna("")


clean = []
rejected = []

for _, row in df.iterrows():

    id = row["id"].strip()
    name = row["full_name"].strip().title()
    email = row["email"].strip().lower()
    company = row["company"].strip()
    date = row["updated_at"].strip()

    if not email:
        rejected.append([id, "missing_email"])
        continue

    if email.count("@") != 1 or "." not in email.split("@")[1]:
        rejected.append([id, "invalid_email"])
        continue

    try:
        date = pd.to_datetime(date, format="%Y-%m-%d")
    except:
        rejected.append([id, "invalid_date"])
        continue

    clean.append([name, email, email.split("@")[1], company, date])

clean_df = pd.DataFrame(clean, columns=[
    "full_name", "email", "domain", "company", "updated_at"
])


clean_df = clean_df.sort_values("updated_at", ascending=False)


clean_df = clean_df.groupby("email", as_index=False).first()

clean_df["updated_at"] = clean_df["updated_at"].dt.strftime("%Y-%m-%d")

clean_df.to_csv("clean.csv", index=False)

pd.DataFrame(rejected, columns=["id", "reason"]).to_csv("rejected.csv", index=False)

print("pipeline completed!")
