def health():
    return {
        "status":"ok",
        "service":"production-engineering-lab"
         }
if __name__ == "__main__":
         print(health())
