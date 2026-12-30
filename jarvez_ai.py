import datetime

NAME = "JARVEZ 7.0"

def jarvez_reply(message):
    message = message.lower()

    if "hello" in message or "नमस्ते" in message:
        return "नमस्ते Boss! मैं आपकी सेवा में हूँ।"

    elif "time" in message:
        return datetime.datetime.now().strftime("%I:%M %p")

    elif "name" in message:
        return "मेरा नाम JARVEZ 7.0 है।"

    else:
        return "जी Boss, बताइए मैं क्या करूँ?"

if __name__ == "__main__":
    print("JARVEZ 7.0 तैयार है!")
    while True:
        user = input("Boss: ")
        if user.lower() == "exit":
            break
        print("JARVEZ:", jarvez_reply(user))
