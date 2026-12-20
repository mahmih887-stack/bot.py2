import random
import logging
import math
import re
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, WebAppInfo
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "9271862034:AAEseViByo6Bbk8Hf69nkzC5rQxiCheltVM"

logging.basicConfig(level=logging.INFO)

SUBJECTS = [
    "Русский язык",
    "Базовая математика",
    "Профильная математика",
    "Информатика",
    "Обществознание",
    "Биология"
]

MENU = [
    "🎲 Случайное задание",
    "📚 Выбрать тип задания",
    "🏆 Моя статистика",
    "🏠 Главное меню",
    "FAITIapp",
]


def keyboard(items):
    buttons = []
    for x in items:
     if x == "FAITIapp":
      buttons.append([KeyboardButton(x, web_app=WebAppInfo(url='https://exquisite-buttercream-003005.netlify.app/'))])
     else:
      buttons.append([KeyboardButton(x)])
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)


def normalize(s):
    s = str(s).lower().strip().replace(",", ".")
    s = s.replace("ё", "е")
    s = re.sub(r"\s+", "", s)
    return s


def make(q, a, solution, topic):
    return {
        "q": q,
        "a": str(a),
        "s": solution,
        "topic": topic
    }


# =========================
# БАЗОВАЯ МАТЕМАТИКА
# =========================

def base_math():
    t = random.randint(1, 10)

    if t == 1:
        a = random.randint(10, 500)
        p = random.randint(5, 95)
        ans = a * p / 100
        return make(
            f"Найдите {p}% от числа {a}.",
            round(ans, 2),
            f"{a} × {p} / 100 = {ans}",
            "Проценты"
        )

    if t == 2:
        a = random.randint(2, 20)
        x = random.randint(-20, 20)
        b = a * x
        return make(
            f"Решите уравнение: {a}x = {b}.",
            x,
            f"x = {b} / {a} = {x}",
            "Уравнения"
        )

    if t == 3:
        a = random.randint(2, 15)
        b = random.randint(2, 15)
        return make(
            f"Вычислите: {a} × {b}.",
            a * b,
            f"{a} × {b} = {a*b}",
            "Вычисления"
        )

    if t == 4:
        a = random.randint(2, 15)
        b = random.randint(2, 15)
        return make(
            f"Найдите площадь прямоугольника со сторонами {a} и {b}.",
            a * b,
            f"S = a × b = {a} × {b} = {a*b}",
            "Геометрия"
        )

    if t == 5:
        a = random.randint(1, 20)
        b = random.randint(1, 20)
        c = random.randint(1, 20)
        return make(
            f"Вычислите среднее арифметическое чисел {a}, {b}, {c}.",
            round((a+b+c)/3, 4),
            f"({a} + {b} + {c}) / 3 = {(a+b+c)/3}",
            "Статистика"
        )

    if t == 6:
        a = random.randint(1, 10)
        b = random.randint(1, 10)
        return make(
            f"В коробке {a} красных и {b} синих шаров. "
            f"Найдите вероятность достать красный шар.",
            round(a/(a+b), 4),
            f"P = {a} / ({a}+{b}) = {a/(a+b)}",
            "Вероятность"
        )

    if t == 7:
        a = random.randint(2, 15)
        return make(
            f"Найдите периметр квадрата со стороной {a}.",
            4*a,
            f"P = 4 × {a} = {4*a}",
            "Геометрия"
        )

    if t == 8:
        a = random.randint(2, 12)
        x = random.randint(2, 15)
        b = a*x
        c = random.randint(1, 30)
        return make(
            f"Решите уравнение: {a}x + {c} = {b+c}.",
            x,
            f"{a}x = {b}, x = {b}/{a} = {x}",
            "Уравнения"
        )

    if t == 9:
        a = random.randint(2, 15)
        return make(
            f"Вычислите квадрат числа {a}.",
            a*a,
            f"{a}² = {a*a}",
            "Вычисления"
        )

    a = random.randint(2, 15)
    b = random.randint(2, 15)
    return make(
        f"Найдите НОД чисел {a*b} и {a}.",
        a,
        f"{a*b} делится на {a}. НОД = {a}",
        "Вычисления"
    )


# =========================
# ПРОФИЛЬНАЯ МАТЕМАТИКА
# =========================

def profile_math():
    t = random.randint(1, 12)

    if t == 1:
        a = random.randint(2, 12)
        x = random.randint(-10, 10)
        b = a*x
        return make(
            f"Решите уравнение: {a}x = {b}.",
            x,
            f"x = {b}/{a} = {x}",
            "Линейные уравнения"
        )

    if t == 2:
        x = random.randint(2, 15)
        return make(
            f"Решите уравнение x² = {x*x}. Введите больший корень.",
            x,
            f"Корни: {x} и -{x}. Больший корень: {x}",
            "Квадратные уравнения"
        )

    if t == 3:
        a = random.randint(2, 10)
        x = random.randint(1, 6)
        return make(
            f"Вычислите log по основанию {a} от {a**x}.",
            x,
            f"{a}^{x} = {a**x}, поэтому логарифм равен {x}",
            "Логарифмы"
        )

    if t == 4:
        a = random.randint(1, 10)
        x = random.randint(1, 10)
        return make(
            f"Найдите производную функции y = {a}x² в точке x = {x}.",
            2*a*x,
            f"y' = 2·{a}x. При x={x}: y'={2*a*x}",
            "Производные"
        )

    if t == 5:
        a = random.randint(2, 10)
        x = random.randint(1, 6)
        return make(
            f"Решите уравнение: {a}^x = {a**x}.",
            x,
            f"{a}^{x} = {a**x}, следовательно x={x}",
            "Показательные уравнения"
        )

    if t == 6:
        a = random.randint(2, 10)
        b = random.randint(2, 10)
        return make(
            f"Вычислите: sin(30°) + cos(60°).",
            1,
            "sin(30°)=1/2, cos(60°)=1/2. Сумма равна 1",
            "Тригонометрия"
        )

    if t == 7:
        a = random.randint(2, 15)
        b = random.randint(1, 15)
        c = random.randint(1, 15)
        return make(
            f"Вычислите: {a} + {b} × {c}.",
            a+b*c,
            f"Сначала умножаем: {b}×{c}={b*c}. Затем прибавляем {a}. Ответ {a+b*c}",
            "Вычисления"
        )

    if t == 8:
        a = random.randint(2, 10)
        x = random.randint(1, 10)
        return make(
            f"Найдите значение функции y = {a}x в точке x={x}.",
            a*x,
            f"y={a}×{x}={a*x}",
            "Функции"
        )

    if t == 9:
        a = random.randint(2, 10)
        x = random.randint(1, 10)
        return make(
            f"Найдите первообразную F(x)={a}x², если F(0)=0. "
            f"Вычислите F({x}).",
            round(a*x**3/3, 4),
            f"F(x)={a}x³/3. F({x})={a*x**3}/3",
            "Первообразные"
        )

    if t == 10:
        a = random.randint(2, 10)
        b = random.randint(1, 10)
        return make(
            f"Вычислите: log₂ {2**a}.",
            a,
            f"2^{a}={2**a}, поэтому log₂ {2**a}={a}",
            "Логарифмы"
        )

    if t == 11:
        a = random.randint(2, 12)
        return make(
            f"Найдите сумму первых {a} членов арифметической прогрессии "
            f"1, 2, 3, 4, ...",
            a*(a+1)//2,
            f"S = n(n+1)/2 = {a}×{a+1}/2 = {a*(a+1)//2}",
            "Прогрессии"
        )

    a = random.randint(2, 10)
    x = random.randint(1, 10)
    return make(
        f"Найдите значение выражения {a}² + {x}².",
        a*a+x*x,
        f"{a}² + {x}² = {a*a} + {x*x} = {a*a+x*x}",
        "Вычисления"
    )


# =========================
# ИНФОРМАТИКА
# =========================

def informatics():
    t = random.randint(1, 8)

    if t == 1:
        n = random.randint(10, 255)
        return make(
            f"Переведите число {n} из десятичной системы в двоичную.",
            bin(n)[2:],
            f"{n} в двоичной системе = {bin(n)[2:]}",
            "Системы счисления"
        )

    if t == 2:
        n = random.randint(1, 10)
        return make(
            f"Сколько бит содержится в {n} байтах?",
            n*8,
            f"1 байт = 8 бит. {n}×8 = {n*8}",
            "Информация"
        )

    if t == 3:
        a = random.randint(2, 15)
        b = random.randint(2, 15)
        return make(
            f"Вычислите: {a} AND {b}.",
            a & b,
            f"Побитовое AND: {a} & {b} = {a&b}",
            "Логика"
        )

    if t == 4:
        a = random.randint(2, 10)
        return make(
            f"Сколько различных комбинаций можно составить "
            f"из {a} двоичных бит?",
            2**a,
            f"Количество комбинаций: 2^{a} = {2**a}",
            "Комбинаторика"
        )

    if t == 5:
        a = random.randint(2, 10)
        b = random.randint(2, 10)
        return make(
            f"Вычислите: {a} OR {b}.",
            a | b,
            f"Побитовое OR: {a} | {b} = {a|b}",
            "Логика"
        )

    if t == 6:
        a = random.randint(1, 20)
        b = random.randint(1, 20)
        return make(
            f"Чему равно значение выражения {a} + {b} * 2 "
            f"в Python?",
            a+b*2,
            f"Умножение выполняется первым: {a} + {b*2} = {a+b*2}",
            "Программирование"
        )

    if t == 7:
        n = random.randint(2, 10)
        return make(
            f"Сколько различных строк длины {n} можно составить "
            f"из символов 0 и 1?",
            2**n,
            f"Для каждого символа 2 варианта. Всего 2^{n} = {2**n}",
            "Комбинаторика"
        )

    a = random.randint(10, 100)
    return make(
        f"Переведите число {a} из десятичной системы в шестнадцатеричную.",
        hex(a)[2:].upper(),
        f"{a} в шестнадцатеричной системе = {hex(a)[2:].upper()}",
        "Системы счисления"
    )


# =========================
# РУССКИЙ ЯЗЫК
# =========================

RUSSIAN = [
    ("В каком слове пишется НН: деревянный, ветреный, юный?",
     "деревянный", "Деревянный — исключение, пишется НН."),
    ("Укажите часть речи слова «быстро».",
     "наречие", "Быстро — наречие, отвечает на вопрос как?"),
    ("Как называется раздел науки о языке, изучающий звуки?",
     "фонетика", "Фонетика изучает звуковую сторону языка."),
    ("Как называется главная часть грамматической основы, "
     "обозначающая действие?",
     "сказуемое", "Сказуемое сообщает, что делает подлежащее."),
    ("Укажите антоним слова «смелый».",
     "трусливый", "Смелый — трусливый."),
    ("Как называется слово, противоположное по значению другому?",
     "антоним", "Антонимы имеют противоположные значения."),
    ("Сколько букв в русском алфавите?",
     "33", "В русском алфавите 33 буквы."),
    ("Как называется переносное значение слова?",
     "метафора", "Метафора — перенос значения по сходству."),
    ("Как называется раздел языка, изучающий части речи?",
     "морфология", "Морфология изучает грамматические свойства слов."),
    ("Как называется словарь, объясняющий значения слов?",
     "толковый", "Толковый словарь объясняет значения слов."),
    ("Укажите часть речи слова «красивый».",
     "прилагательное", "Красивый — имя прилагательное."),
    ("Как называется раздел, изучающий словосочетания и предложения?",
     "синтаксис", "Синтаксис изучает строение словосочетаний и предложений."),
    ("Как называется устойчивое выражение?",
     "фразеологизм", "Фразеологизм — устойчивое сочетание слов."),
    ("Как называется слово, имеющее несколько значений?",
     "многозначное", "Многозначное слово имеет несколько значений."),
    ("Укажите часть речи слова «три».",
     "числительное", "Три — имя числительное.")
]


# =========================
# ОБЩЕСТВОЗНАНИЕ
# =========================

SOCIAL = [
    ("Как называется форма правления с наследственной властью монарха?",
     "монархия", "Монархия предполагает наследственную власть монарха."),
    ("Как называется власть народа?",
     "демократия", "Демократия — народовластие."),
    ("Как называется основной закон государства?",
     "конституция", "Конституция обладает высшей юридической силой."),
    ("Как называется способность человека мыслить и осознавать себя?",
     "сознание", "Сознание позволяет отражать действительность и осознавать себя."),
    ("Как называется обмен товарами и услугами?",
     "обмен", "Обмен является частью экономической деятельности."),
    ("Как называется доход владельца капитала?",
     "прибыль", "Прибыль — разница между доходами и расходами."),
    ("Как называется социальная группа, основанная на родстве?",
     "семья", "Семья основана на браке и родственных отношениях."),
    ("Как называется форма государства с разделением властей?",
     "правовое государство", "Правовое государство обеспечивает верховенство закона."),
    ("Как называется способность товара удовлетворять потребность?",
     "полезность", "Полезность отражает способность удовлетворять потребности."),
    ("Как называется процесс усвоения человеком социальных норм?",
     "социализация", "Социализация — освоение норм и ценностей общества."),
    ("Как называется обязательный платёж государству?",
     "налог", "Налог — обязательный платёж в бюджет."),
    ("Как называется соперничество производителей?",
     "конкуренция", "Конкуренция — борьба за лучшие условия производства и продажи.")
]


# =========================
# БИОЛОГИЯ
# =========================

BIOLOGY = [
    ("Какой органоид клетки отвечает за синтез белка?",
     "рибосома", "Рибосомы участвуют в синтезе белка."),
    ("Как называется молекула, хранящая наследственную информацию?",
     "днк", "ДНК хранит наследственную информацию."),
    ("Какой пигмент обеспечивает фотосинтез?",
     "хлорофилл", "Хлорофилл поглощает свет для фотосинтеза."),
    ("Как называется процесс образования органических веществ на свету?",
     "фотосинтез", "Фотосинтез использует световую энергию."),
    ("Сколько хромосом обычно в соматической клетке человека?",
     "46", "Соматические клетки человека содержат 46 хромосом."),
    ("Как называется органоид, обеспечивающий клеточное дыхание?",
     "митохондрия", "Митохондрии участвуют в клеточном дыхании."),
    ("Какая система органов обеспечивает транспорт веществ у человека?",
     "кровеносная", "Кровеносная система переносит вещества по организму."),
    ("Как называется процесс деления соматических клеток?",
     "митоз", "Митоз обеспечивает образование генетически сходных клеток."),
    ("Какой витамин образуется в коже под действием солнечного света?",
     "витамин d", "Под действием ультрафиолета образуется витамин D."),
    ("Как называется единица наследственности?",
     "ген", "Ген — участок ДНК, определяющий наследственный признак."),
    ("Как называется совокупность всех генов организма?",
     "генотип", "Генотип — совокупность генов организма."),
    ("Как называется наука о взаимоотношениях организмов и среды?",
     "экология", "Экология изучает взаимодействия организмов и среды.")
]


# =========================
# ВЫБОР ЗАДАНИЯ
# =========================

def generate(subject):
    if subject == "Базовая математика":
        return base_math()

    if subject == "Профильная математика":
        return profile_math()

    if subject == "Информатика":
        return informatics()

    if subject == "Русский язык":
        q = random.choice(RUSSIAN)
        return make(q[0], q[1], q[2], "Русский язык")

    if subject == "Обществознание":
        q = random.choice(SOCIAL)
        return make(q[0], q[1], q[2], "Обществознание")

    if subject == "Биология":
        q = random.choice(BIOLOGY)
        return make(q[0], q[1], q[2], "Биология")

    return None


# =========================
# СТАРТ И МЕНЮ
# =========================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()

    await update.message.reply_text(
        "🎓 ЕГЭ с FAITI | Тренажёр\n\n"
        "Выбери предмет:",
        reply_markup=keyboard(SUBJECTS)
    )


async def main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Выбери режим подготовки:",
        reply_markup=keyboard(MENU)
    )


async def ask_question(update: Update, context: ContextTypes.DEFAULT_TYPE):
    subject = context.user_data.get("subject")

    if not subject:
        await start(update, context)
        return

    q = generate(subject)

    context.user_data["question"] = q

    await update.message.reply_text(
        f"📘 {subject}\n"
        f"📚 Тип: {q['topic']}\n\n"
        f"📝 Задание:\n{q['q']}\n\n"
        "Напиши ответ сообщением.\n"
        "Для дробных ответов используй точку или запятую."
    )


# =========================
# ОБРАБОТКА СООБЩЕНИЙ
# =========================

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    if text in SUBJECTS:
        context.user_data["subject"] = text

        context.user_data.setdefault("correct", 0)
        context.user_data.setdefault("total", 0)

        await main_menu(update, context)
        return

    if text == "🏠 Главное меню":
        await start(update, context)
        return

    if text == "🎲 Случайное задание":
        await ask_question(update, context)
        return

    if text == "📚 Выбрать тип задания":
        subject = context.user_data.get("subject")

        if not subject:
            await start(update, context)
            return

        await update.message.reply_text(
            f"Предмет: {subject}\n"
            "Выбирай режим:\n"
            "🎲 Случайное задание — случайный тип\n"
            "Для продолжения нажми кнопку ниже.",
            reply_markup=keyboard([
                "🎲 Случайное задание",
                "🏆 Моя статистика",
                "🏠 Главное меню"
            ])
        )
        return

    if text == "🏆 Моя статистика":
        total = context.user_data.get("total", 0)
        correct = context.user_data.get("correct", 0)

        percent = round(correct / total * 100) if total else 0

        await update.message.reply_text(
            f"🏆 Твоя статистика\n\n"
            f"Всего заданий: {total}\n"
            f"Правильных ответов: {correct}\n"
            f"Процент правильных: {percent}%"
        )
        return

    q = context.user_data.get("question")

    if not q:
        await start(update, context)
        return

    answer = q["a"]

    if normalize(text) == normalize(answer):
        context.user_data["correct"] = context.user_data.get("correct", 0) + 1

        result = "✅ ПРАВИЛЬНО!"
    else:
        result = f"❌ НЕПРАВИЛЬНО!\nПравильный ответ: {answer}"

    context.user_data["total"] = context.user_data.get("total", 0) + 1

    total = context.user_data["total"]
    correct = context.user_data["correct"]

    await update.message.reply_text(
        f"{result}\n\n"
        f"📖 Решение:\n{q['s']}\n\n"
        f"🏆 Результат: {correct}/{total}\n"
        f"📊 Точность: {round(correct/total*100)}%\n\n"
        "Следующее задание можно получить кнопкой ниже.",
        reply_markup=keyboard(MENU)
    )


# =========================
# ЗАПУСК
# =========================

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

    print("ЕГЭ с FAITI запущен!")

    app.run_polling()


if __name__ == "__main__":
    main()