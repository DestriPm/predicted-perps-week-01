import json

def run():
    print("Bot running")
    with open("PREDICTED.json", "w") as f:
        json.dump({"bot": "active"}, f)

if __name__ == "__main__":
    run()
