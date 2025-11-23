import telebot
import environs
import time
from keyboards import *
from db import conn, cur

env = environs.Env()
env.read_env()

bot = telebot.TeleBot(env.str("TOKEN"))


# ==============================
#  START COMMAND
# ==============================
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Hey, 👋 Welcome to your To-Do Bot!",
        reply_markup=markup()
    )


# ==============================
#  SHOW TASKS
# ==============================
@bot.message_handler(func=lambda msg: msg.text == "📋 My Tasks")
def my_tasks_button(message):
    user_id = message.chat.id

    
    cur.execute("SELECT id, task_text, status FROM todo WHERE user_id = ?", (user_id,))
    rows = cur.fetchall()

    if not rows:
        bot.send_message(user_id, "You have not added your tasks yet")
        return

    text = ""
    for row in rows:
        # row[0] = id, row[1] = task_text, row[2] = status
        text += f"{row[0]}. {row[1]} — status: {row[2]}\n"

    bot.send_message(
        user_id,
        f"Alright, here are your tasks:\n{text}",
        reply_markup=my_tasks_buttons()
    )

    bot.register_next_step_handler(message, on_click)


# ==============================
#  HANDLE MENU BUTTONS
# ==============================
def on_click(message):
    text = message.text

    if text == "✅ Mark as done":
        bot.send_message(message.chat.id, "Write the task number:")
        bot.register_next_step_handler(message, mark_as_done)
        return

    if text == "🗑 Delete a task":
        bot.send_message(message.chat.id, "Write the task number:")
        bot.register_next_step_handler(message, delete)
        return

    if text == "🔄 Edit a task":
        bot.send_message(message.chat.id, "Write the task number:")
        bot.register_next_step_handler(message, edit_a_task)
        return

    if text == "🔙 Go back":
        bot.send_message(message.chat.id, "Okay, you are back:", reply_markup=markup())
        return
    if text == "Clear completed tasks":
        user_id = message.chat.id
        cur.execute("DELETE FROM todo WHERE user_id = ? AND status = ?", (user_id,'done'))
        conn.commit()
        bot.send_message(message.chat.id, "Cleaned!", reply_markup=markup())


# ==============================
#  MARK AS DONE
# ==============================
def mark_as_done(message):
    user_input = message.text

    
    if not user_input.isdigit():
        bot.send_message(message.chat.id, "❌ This is not a number.")
        return

    number = int(user_input)
    user_id = message.chat.id

    cur.execute(
        "UPDATE todo SET status = 'done' WHERE user_id = ? AND id = ?",
        (user_id, number)
    )
    conn.commit()

    bot.send_message(message.chat.id, "✅ Task marked as done!", reply_markup=markup())


# ==============================
#  DELETE TASK
# ==============================
def delete(message):
    user_input = message.text

    if not user_input.isdigit():
        bot.send_message(message.chat.id, "❌ This is not a number.")
        return

    number = int(user_input)
    user_id = message.chat.id

    cur.execute("DELETE FROM todo WHERE user_id = ? AND id = ?", (user_id, number))
    conn.commit()

    bot.send_message(message.chat.id, "🗑 Task deleted!", reply_markup=markup())


# ==============================
#  EDIT TASK (STEP 1)
# ==============================
def edit_a_task(message):
    user_input = message.text

    if not user_input.isdigit():
        bot.send_message(message.chat.id, "❌ This is not a number.")
        return

    number = int(user_input)
    user_id = message.chat.id

    bot.send_message(user_id, "Okay, write the new task text:")

    
    bot.register_next_step_handler(message, set_a_task, number)


# ==============================
#  EDIT TASK (STEP 2)
# ==============================
def set_a_task(message, number):
    new_text = message.text
    user_id = message.chat.id

    
    cur.execute(
        "UPDATE todo SET task_text = ? WHERE user_id = ? AND id = ?",
        (new_text, user_id, number)
    )
    conn.commit()

    bot.send_message(message.chat.id, "✏ Task updated!", reply_markup=markup())   
# ==============================
#  ADD TASK
# ==============================
@bot.message_handler(func=lambda msg: msg.text == "➕ Add Task")
def add_task(message):
    bot.send_message(message.chat.id, "What is your task?")
    bot.register_next_step_handler(message, save_task)


def save_task(message):
    text = message.text
    user_id = message.chat.id

    cur.execute(
        "INSERT INTO todo (user_id, task_text, status) VALUES (?, ?, ?)",
        (user_id, text, "pending")
    )
    conn.commit()

    bot.send_message(message.chat.id, "✅ Task added!", reply_markup=markup())


# ==============================
#  START BOT
# ==============================
bot.polling(none_stop=True)
