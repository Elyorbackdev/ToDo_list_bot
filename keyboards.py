from telebot import types

def markup():
    main = types.ReplyKeyboardMarkup(row_width=2)
    btn1 = types.KeyboardButton("➕ Add Task")
    btn2 = types.KeyboardButton("📋 My Tasks")
    main.add(btn1, btn2)
    return main
def my_tasks_buttons():
    main = types.ReplyKeyboardMarkup(row_width=2)
    btn1 = types.KeyboardButton("✅ Mark as done")
    btn2 = types.KeyboardButton("🗑 Delete a task")
    btn3 = types.KeyboardButton("🔄 Edit a task")
    btn4 = types.KeyboardButton("Clear completed tasks")
    btn5 = types.KeyboardButton("🔙 Go back")
    main.add(btn1, btn2, btn3, btn4, btn5)
    return main