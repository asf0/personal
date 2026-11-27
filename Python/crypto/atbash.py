TEXT = "YV MLG ZUIZRW LU GSVRI UZXVH ULI R ZN DRGS GSVV GL WVOREVI GSVV, HZRGS OLIW"
TRANS = str.maketrans(
    "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ",
    "zyxwvutsrqponmlkjihgfedcbaZYXWVUTSRQPONMLKJIHGFEDCBA",
)

def atbash(text: str) -> str:
    return text.translate(TRANS)

if __name__ == "__main__":
    print(atbash(TEXT))
