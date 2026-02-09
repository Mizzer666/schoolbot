import telebot
from telebot import types
import sqlite3
db = sqlite3.connect("users.db")
import config

bot = telebot.TeleBot(config.api_token)
@bot.message_handler(commands = ['start'])
def start(message):
    if str(message.chat.id)== config.admin_id:
        kb = types.InlineKeyboardMarkup()
        button1 = types.InlineKeyboardButton("Моя история🌸, почему я взяла эту тему ? ", callback_data='History')
        button2 = types.InlineKeyboardButton("Что такое синдром отложенной жизни? 🦋", callback_data='DLS')
        button3 = types.InlineKeyboardButton("«Северный сценарий»( история термина) 🔮", callback_data='North_lore')
        button4 = types.InlineKeyboardButton("Как узнать, что у меня СОЖ? 🧶", callback_data='DLC_HOW_KNOW')
        button5 = types.InlineKeyboardButton("Какие причины возникновения СОЖ? 🧐", callback_data='reasons')
        button6 = types.InlineKeyboardButton("Рассылка", callback_data='sending')
        kb.add(button1)
        kb.add(button2)
        kb.add(button3)
        kb.add(button4)
        kb.add(button5)
        kb.add(button6)
        bot.send_message(message.chat.id, 'Рад тебя видеть! Я - бот🤖\nРасскажу тебе: \n  💟Что такое синдром отложенной жизни?\n  💟Как понять, что у тебя он есть ? \nИ в дальнейшем буду присылать тебе рекомендации, советы по профилактике СОЖ💋',parse_mode = "html",reply_markup=kb)
    else:
        kb = types.InlineKeyboardMarkup()
        button1 = types.InlineKeyboardButton("Моя история🌸, почему я взяла эту тему ? ", callback_data='History')
        button2 = types.InlineKeyboardButton("Что такое синдром отложенной жизни? 🦋", callback_data='DLS')
        button3 = types.InlineKeyboardButton("«Северный сценарий»( история термина) 🔮", callback_data='North_lore')
        button4 = types.InlineKeyboardButton("Как узнать, что у меня СОЖ? 🧶", callback_data='DLC_HOW_KNOW')
        button5 = types.InlineKeyboardButton("Какие причины возникновения СОЖ? 🧐", callback_data='reasons')
        kb.add(button1)
        kb.add(button2)
        kb.add(button3)
        kb.add(button4)
        kb.add(button5)
        bot.send_message(message.chat.id,
                         'Рад тебя видеть! Я - бот🤖\nРасскажу тебе: \n  💟Что такое синдром отложенной жизни?\n  💟Как понять, что у тебя он есть ? \nИ в дальнейшем буду присылать тебе рекомендации, советы по профилактике СОЖ💋',
                         parse_mode="html", reply_markup=kb)
        connection = sqlite3.connect('users.db')
        cursor = connection.cursor()
        user = cursor.execute('SELECT * FROM users WHERE user=%d' % message.chat.id).fetchall();
        if user:
            print("пользователь есть")
        else:
            connection = sqlite3.connect('users.db')
            cursor = connection.cursor()
            cursor.execute("INSERT INTO Users (user) VALUES (?)", (str(message.chat.id),))
            connection.commit()
            connection.close()
@bot.callback_query_handler(func=lambda call: True)
def answer(call):
    kb = types.InlineKeyboardMarkup()
    button1 = types.InlineKeyboardButton("Назад", callback_data='back')
    kb.add(button1)
    if call.data == 'History':
        bot.send_message(call.message.chat.id,"Я выбрала эту тему, так как она мне близка на эмоциональном уровне.\n Я сама сталкиваюсь с проявлениям этого синдрома и многие мои знакомые ведь это является распространенной проблемой в современном обществе.",parse_mode = "html",reply_markup=kb)
    elif call.data == "DLS":
        bot.send_message(call.message.chat.id,"Синдром отложенной жизни — это представления и убеждения, из-за которых человек воспринимает свою жизнь как подготовку к какому-то важному событию в будущем. Он полагает, что только после этого события он станет счастлив и заживет по-настоящему. Официально это не заболевание и не психическое расстройство, но тем не менее синдром отложенной жизни может негативно влиять на человека.",reply_markup=kb)
    elif call.data == "DLC_HOW_KNOW":
        bot.send_message(call.message.chat.id,"🔅Для того утобы начать действовать, мне всегда чего-то не хватает: сбросить пару лишних килограммов, сменить гардероб, уволиться с работы.\n🔅Я коплю вещи и деньги до лучших времён и на «чёрный день», Вещи лежат годами, а подходищего повода всё не находится.\n🔅Настоищее не радует. Если мне удаётся чего-то достичь, это достижение сразу обесценивается, ведь можно было сделать еще лучше.\n🔅Я постоянно живу в предвкушении какого-либо события или в ожидании подюдящего времени: выподных, отпуска, новогодних каникул.",reply_markup=kb)
    elif call.data == "reasons":
        bot.send_message(call.message.chat.id,"💙Из-за воспитания. Ребёнок, который слышит от взрослых фразы наподобие «Когда наступят каникулы, то сможешь смотреть телевизор допоздна», «Когда 18 лет будет, тогда и начнёшь принимать решения», может обзавестись психологической установкой, что приятные эмоции можно получить только за особые заслуги и когда-нибудь потом.\n💙Из-за заниженной самооценки. Если человек не уверен в себе, то он может думать, что недостаточно хорош для жизни, о которой мечтает.\n💙Из-за неумения планировать. Иногда кажется, будто работа, вуз и школа — это то, что мешает жить полноценно. Как правило, на самом деле главный враг — это неумение расставлять приоритеты и планировать своё время.\n💙Из-за перфекционизма. Если человек хочет делать всё идеально, он может откладывать дела на потом или бояться показать неидеальный результат. Но правда в том, что стремление к придуманному идеалу только тратит ваше время.",reply_markup=kb)
    elif call.data == "North_lore":
        bot.send_message(call.message.chat.id,"Термин придумал в середине 1990-х российский психолог Владимир Серкин.\n\nТогда он занимался изучением жизненных сценариев жителей российских северных городов❄️ и сел и обнаружил, что многие из них живут в ожидании переезда в теплые регионы🐦‍⬛Они воспринимали будущий переезд как началосвоей настоящей жизни, а текущий этап жизни исключительно как подготовку.\nК примеру, у опрошенных Серкиным студентов из Магадана Север не ассоциировался с возможностью обзавестись домом, найти любимого человека, построить карьеру🧳Они считали, что все это ждет их после переселения в южные и центральные регионы России.\nСеркин отмечает, что сценарий отложенной жизни свойственен не только жителям российских северных территорий. Ярким примером этого феномена он считает в частности описанные Редьярдом Киплингом представления англичан🏴󠁧󠁢󠁥󠁮󠁧󠁿, служивших по 20—30 лет — в конце 19 и в начале 20 века — в колониальной Индии. Многие из них искренне верили, что их настоящая жизнь начнется лишь после возвращения в Англию, где они обзаведутся домиком в деревне с идиллическими пейзажами и дружелюбными соседями.",reply_markup=kb)
    elif call.data == "sending":
        def test(message):
            connection = sqlite3.connect('users.db')
            cursor = connection.cursor()
            cursor.execute('SELECT * FROM Users')
            users = cursor.fetchall()
            for i in users:
                bot.send_message(i[0],message.text)


        kb = types.InlineKeyboardMarkup()
        button1 = types.InlineKeyboardButton("Отмена", callback_data='exit')
        kb.add(button1)
        mesg =  bot.send_message(call.message.chat.id,"Напишите сообщение для рассылки",reply_markup=kb)
        bot.register_next_step_handler(mesg, test)

    elif call.data == "exit":
        bot.clear_step_handler_by_chat_id(chat_id=call.message.chat.id)
    elif call.data == "back":
        if str(call.message.chat.id) == config.admin_id:
            kb = types.InlineKeyboardMarkup()
            button1 = types.InlineKeyboardButton("Моя история🌸, почему я взяла эту тему ? ", callback_data='History')
            button2 = types.InlineKeyboardButton("Что такое синдром отложенной жизни? 🦋", callback_data='DLS')
            button3 = types.InlineKeyboardButton("«Северный сценарий»( история термина) 🔮", callback_data='North_lore')
            button4 = types.InlineKeyboardButton("Как узнать, что у меня СОЖ? 🧶", callback_data='DLC_HOW_KNOW')
            button5 = types.InlineKeyboardButton("Какие причины возникновения СОЖ? 🧐", callback_data='reasons')
            button6 = types.InlineKeyboardButton("Рассылка", callback_data='sending')
            kb.add(button1)
            kb.add(button2)
            kb.add(button3)
            kb.add(button4)
            kb.add(button5)
            kb.add(button6)
            bot.send_message(call.message.chat.id,
                             'Рад тебя видеть! Я - бот🤖\nРасскажу тебе: \n  💟Что такое синдром отложенной жизни?\n  💟Как понять, что у тебя он есть ? \nИ в дальнейшем буду присылать тебе рекомендации, советы по профилактике СОЖ💋',
                             parse_mode="html", reply_markup=kb)
        else:
            kb = types.InlineKeyboardMarkup()
            button1 = types.InlineKeyboardButton("Моя история🌸, почему я взяла эту тему ? ", callback_data='History')
            button2 = types.InlineKeyboardButton("Что такое синдром отложенной жизни? 🦋", callback_data='DLS')
            button3 = types.InlineKeyboardButton("«Северный сценарий»( история термина) 🔮", callback_data='North_lore')
            button4 = types.InlineKeyboardButton("Как узнать, что у меня СОЖ? 🧶", callback_data='DLC_HOW_KNOW')
            button5 = types.InlineKeyboardButton("Какие причины возникновения СОЖ? 🧐", callback_data='reasons')
            kb.add(button1)
            kb.add(button2)
            kb.add(button3)
            kb.add(button4)
            kb.add(button5)
            bot.send_message(call.message.chat.id,
                             'Рад тебя видеть! Я - бот🤖\nРасскажу тебе: \n  💟Что такое синдром отложенной жизни?\n  💟Как понять, что у тебя он есть ? \nИ в дальнейшем буду присылать тебе рекомендации, советы по профилактике СОЖ💋',
                             parse_mode="html", reply_markup=kb)
bot.polling(none_stop=True, interval=0)