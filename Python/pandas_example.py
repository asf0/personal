# import pandas as pd

# data = {
#     "A": [5, 6, 8, 9, 7],
#     "B": ["Flamingo", "Zebra", "Cart", "Bucket", "Samantha"],
#     "C": ["Some", "Alex", "Apple", 5, "Art"]
# }

# df = pd.DataFrame(data)

# print(df)
# max_value = df[df["B"].str.len() > 4 & df["C"].str.startswith("A")]["A"].max()
# print(max_value)

import pandas as pd

# data = {
#     "Receipt ID": ["124DC", "4442A", "222BZ", None, "5421T"],
#     "Waiter/Waitress Name": ["Todd", None, "Lenny", "Jennifer", "Yazmin"],
#     "Tip Amount": [12, 4, 3, 44, 29]
# }

# df = pd.DataFrame(data)

# df["Receipt ID"] = df["Receipt ID"].fillna("Unknown")
# print(df)

filename = "6XWX_bike_rides - 6XWX_bike_rides.csv.csv"
df = pd.read_csv(filename)
# print(df.head(), df.columns)

df["date"] = pd.to_datetime(df["date"], errors="coerce")

df_2022 = df[df["date"].dt.year == 2022]

avg_group_size = df_2022["group_size"].mean()

print(round(avg_group_size, 2))