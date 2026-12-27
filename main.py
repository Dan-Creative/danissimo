import telebot
from telebot.types import Message
import configparser
import random
import time
import re
import pymorphy3
token = "7863640734:AAG6but_roQi4Lj2cV9PF-qNlvZmN2qomHg"
danya = 5709058014
pablik = -1002034646476
bot = telebot.TeleBot(token)
# with open("negr_list.json", "r", encoding="utf-8") as json_file:
#     negr_list = json.load(json_file)

config = configparser.ConfigParser()
config.read("users.ini", encoding="utf-8")

morph = pymorphy3.MorphAnalyzer()

print("main.py запущен ты чужой покинь это место")
print("Даниссимо активен")

# Логгинг
def log(message: Message):
    user_id = message.from_user.id
    username = message.from_user.username
    name = message.from_user.full_name

    if not config.has_section(str(user_id)):
        config.add_section(str(user_id))
        config.set(str(user_id), "username", str(username))
        config.set(str(user_id), "name", name)
        config.set(str(user_id), "messages", "0")
    messages = int(config.get(str(user_id), "messages")) + 1
    config.set(str(user_id), "messages", str(messages))
    if config.get(str(user_id), "username") != str(username):
        config.set(str(user_id), "username", str(username))
    if config.get(str(user_id), "name") != name:
        config.set(str(user_id), "name", name)
    
    with open("users.ini", "w", encoding="utf-8") as configfile:
        config.write(configfile)

    bot.send_message(danya, f"<b>Текст:</b> {message.text}\n<b>От</b> <a href='tg://user?id={str(user_id)}'>{name}</a> <b>ID:</b> {message.from_user.id}\n<b>В</b> {message.chat.title} <b>ID:</b> {message.chat.id}", disable_web_page_preview=True, parse_mode="HTML")

# рубль
@bot.message_handler(commands=["ruble"])
def ruble(message: Message):
    bot.reply_to(message, "<b>Чтобы ввести ₽ на компе: CTRL ALT 8</b>", parse_mode="HTML")

# Все команды
@bot.message_handler()
def popa(message: Message):
    if message.chat.id == pablik:
        if message.text[0] == "!" or message.text[0] == "1" or message.text[0] == "₽" or message.text[0] == "?":
            match message.text[1:].lower().split(" ")[0]:
                # Команда помощи
                case "помощь":
                    bot.reply_to(message, "<b>👋Привет! <u>Я</u> - подвяльное дитя <i>дани</i>!\n\n⚙️Вот мои команды:\n₽помощь - незнаю\n₽кик [[причина]] - кикает пользователя из чата, по указанной причине\n₽бан [[причина]] - банит пользователя в чате, по указанной причине\n₽разбан - разбанивает заблокированного пользователя\n₽баны - посмотреть всех забаненных\n\n@mizar228eshkere</b>",parse_mode="HTML")
                # Команда кика
                case "кик":
                    chat_member = bot.get_chat_member(message.chat.id, message.from_user.id)
                    if chat_member.status == "administrator" or chat_member.status == "creator" or message.from_user.id == danya:
                        try:
                            user = message.reply_to_message.from_user
                        except:
                            bot.reply_to(message, "Эту команду нужно использовать ответом на сообщение")
                            return
                        cause = message.text[1:].replace("кик ", "")
                        if cause == "":
                            cause = "<i>[[не указано]]</i>"
                        try:
                            if user.id != danya:
                                bot.ban_chat_member(message.chat.id, user.id)
                                bot.unban_chat_member(message.chat.id, user.id)
                                bot.reply_to(message, f'{user.first_name} был кикнут по причине:\n"{cause}"',parse_mode="HTML")
                            else:
                                bot.reply_to(message, "нет")
                        except:
                            bot.reply_to(message, "косяк")
                    else:
                        bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAEOJf5n4ZlLdnzVzlN3J6Vw5HOKLifzwwACLS0AAlY6-UnB7OrMWBkEMzYE")
                # Команда бана
                case "бан":
                    chat_member = bot.get_chat_member(message.chat.id, message.from_user.id)
                    if chat_member.status == "administrator" or chat_member.status == "creator" or message.from_user.id == danya:
                        try:
                            user = message.reply_to_message.from_user
                        except:
                            bot.reply_to(message, "Эту команду нужно использовать ответом на сообщение")
                            return
                        cause = message.text[1:].replace("бан ", "")
                        if cause == "":
                            cause = "<i>[[не указано]]</i>"
                        try:
                            if user.id != danya:
                                # negr_list[user.username] = {"name": user.first_name, "username": user.username, "id": user.id, "cause": cause}
                                # with open("negr_list.json", "w") as json_file:
                                #     json.dump(negr_list, json_file, indent=4)
                                bot.ban_chat_member(message.chat.id, user.id, 0)
                                bot.reply_to(message, f"{user.first_name} был забанен по причине:\n{cause}")
                            else:
                                bot.reply_to(message, "нет")
                        except:
                            bot.reply_to(message, "косяк")
                    else:
                        bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAEOJf5n4ZlLdnzVzlN3J6Vw5HOKLifzwwACLS0AAlY6-UnB7OrMWBkEMzYE")
                # Команда разбана
                case "!разбан":
                    chat_member = bot.get_chat_member(message.chat.id, message.from_user.id)
                    if chat_member.status == "administrator" or chat_member.status == "creator" or message.from_user.id == danya:
                        try:
                            user = message.reply_to_message.from_user
                        except:
                            bot.reply_to(message, "Эту команду нужно использовать ответом на сообщение")
                        try:
                            #negr_list[user.username] = {"name": user.first_name, "username": user.username, "id": user.id, "cause": cause}
                            # del negr_list[user.username]
                            # with open("negr_list.json", "w") as json_file:
                            #     json.dump(negr_list, json_file, indent=4)
                            bot.unban_chat_member(message.chat.id, user.id)
                            bot.reply_to(message, f"{user.first_name} был разбанен ;)")
                        except:
                            bot.reply_to(message, "Хз, ошибка")
                    else:
                        bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAEOJf5n4ZlLdnzVzlN3J6Vw5HOKLifzwwACLS0AAlY6-UnB7OrMWBkEMzYE")
                # Посмотреть всех забаненных
                case "!баны":
                    negr = ""
                    # for i in negr_list:
                    #     negr += f"\n\n<a href='https://t.me/{negr_list[i]["username"]}'>{negr_list[i]["name"]}</a>\nПричина: {negr_list[i]["cause"]}"
                    bot.reply_to(message, f"<b>все <i>ебланы</i>:{negr}</b>", disable_web_page_preview=True, parse_mode="HTML")
                # Получить админку
                case "!+админ":
                    if message.from_user.id == danya:
                        user_id = message.from_user.id
                        bot.promote_chat_member(message.chat.id, user_id, True, True, True, True, True, True, True, True, False, True, True, True, True)
                # Убрать админку
                case "!-админ":
                    if message.from_user.id == danya:
                        user_id = message.from_user.id
                        bot.promote_chat_member(message.chat.id, user_id, False, False, False, False, False, False, False, False, False, False, False, False)
                # Команда мута
                case "!мут":
                    chat_member = bot.get_chat_member(message.chat.id, message.from_user.id)
                    if chat_member.status == "administrator" or chat_member.status == "creator" or message.from_user.id == danya:
                        try:
                            user = message.reply_to_message.from_user
                        except:
                            bot.reply_to(message, "Эту команду нужно использовать ответом на сообщение.")
                        cause = ""
                        try:
                            cause = message.text.split("\n")[1]
                        except:
                            cause = "[не указано]"
                        try:
                            pattern = r'/tempmute (\d+)'
                            temp = re.search(pattern, message.text).group(1)
                            mute_duration = int(temp) * 60
                            until_date = int(time.time()) + mute_duration
                            if message.reply_to_message.from_user.id != 5074758380:
                                bot.restrict_chat_member(message.chat.id, user.id, until_date=until_date, can_send_messages=False)
                                bot.reply_to(message, f"{user.first_name} был замучен на {temp} минут по причине:\n{cause}")
                            else:
                                bot.reply_to(message, "нет")
                        except:
                            bot.reply_to(message, "Хз, ошибка")
                    else:
                        bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAEOJf5n4ZlLdnzVzlN3J6Vw5HOKLifzwwACLS0AAlY6-UnB7OrMWBkEMzYE")

                # Остальное
                case "!ранди":
                    chislo = random.randrange(int(message.text.lower().split()[1]), int(message.text.lower().split()[2]))
                    bot.reply_to(message, f"🎲Выпало {chislo}")
                case "!рандф":
                    chislo = round(random.uniform(float(message.text.lower().split()[1]), float(message.text.lower().split()[2])), 3)
                    bot.reply_to(message, f"🎲Выпало {chislo}")
                case "!инфа":
                    bot.reply_to(message, f"🤔Хмм, думаю где-то на {random.randrange(0, 100)}%")
                case "!выбор":
                    putin = [message.text.split()[1], message.text.split()[2]]
                    bot.reply_to(message, f"🗓Выбираю {random.choice(putin)}")
                case "!данет":
                    bot.reply_to(message, random.choice(["✅Ну конечно!", "❌Боюсь что нет!", "🤔Не знаю"]))
                # case "!кто":
                #     bro = random.choice(list(users.items()))
                #     bot.reply_to(message, f"<a href='https://t.me/{users[bro]["username"]}'>{users[bro]["first_name"]}</a>", disable_web_page_preview=True, parse_mode="HTML")
                #     bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAEOKO5n5AQ7O4HKGMPyvDJBfSpqAfEM7QACM1sAArs9WUvrTEBe6SABrDYE")
                case "трахнуть":
                    if message.reply_to_message.from_user.id != danya:
                        bot.reply_to(message, f"{message.from_user.first_name} трахнул {message.reply_to_message.from_user.first_name} 👉🏿👌🏿")
                        bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAEOMBBn6UXSQtZ3oViNBUMdKjxX7mPTDQACGmMAAiGTyUrUShqnuZLh6zYE")
                    else:
                        bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAESY7lrLA1CZJfrzGRHTJPeY1rggI2tOQACVWAAApRUAUu7ZtLKLmFaHT0E", message.reply_to_message.id)
                case "выебать":
                    if message.reply_to_message.from_user.id != danya:
                        bot.reply_to(message, f"{message.reply_to_message.from_user.first_name.upper()} БЫЛ ЖЁСТКО ВЫЕБАН {morph.parse(message.from_user.first_name)[0].inflect({'ablt'}).word.upper()} 👉🏿👌🏿")
                        bot.send_sticker(message.chat.id, "CAACAgQAAxkBAAESY7trLA8WvZ_ShLzvvT_lm3eio2569gAC2xAAAlEUEVB9T04BqJriFz0E")
                    else:
                        bot.send_sticker(message.chat.id, "CAACAgIAAxkBAAESY7lrLA1CZJfrzGRHTJPeY1rggI2tOQACVWAAApRUAUu7ZtLKLmFaHT0E", message.reply_to_message.id)
                
                    
                # Ранг
                case "!ранг":
                    bot.reply_to(message, f"Ваш уровень Ш.И.З. - ")
    log(message)

@bot.message_handler(content_types=['new_chat_members'])
def hui(message: Message):
    if message.chat.id != pablik:
        bot.send_message(danya, f"<b>🚨<i>АХТУНГ</i>🚨\nКакой-то пидор добавил бота в свою обдристанную группу\nВся инфа:\nID: {message.chat.id}\nТип: {message.chat.type}\nЮз: {message.chat.username}\nНазвание: {message.chat.title}</b>\n\nВ срочном порядке поймать и выебать", disable_web_page_preview=True, parse_mode="HTML")
        bot.send_message(message.chat.id, "идите нахуй пидорасы ебаные")
        bot.leave_chat(message.chat.id)

bot.polling()