from support import SupportBot
bot = SupportBot()
while True:
    message = input("You: ")
    if bot.make_exit(message):
        print("Bot: Thank you! Have a great day.")
        break
    response = bot.match_reply(message)
    print("Bot:", response)
