from random import choice
from tkinter import Button, Canvas, PhotoImage, Tk
from pandas import DataFrame, read_csv
from constants import BACKGROUND_COLOR, TITLE_FONT, WORD_FONT, FRONT_IMAGE, BACK_IMAGE, RIGHT_IMAGE, WORDS_TO_LEARN_CSV_FILE, WRONG_IMAGE, CSV_DATA_FILE

current_card_record:dict = {}

try:
  words_data = read_csv(WORDS_TO_LEARN_CSV_FILE).to_dict(orient='records')
except FileNotFoundError:
  words_data = read_csv(CSV_DATA_FILE).to_dict(orient='records')

# ---------------------------------- SAVING PROGRESS -------------------------- #

def remove_and_save_remaining(data, record):
  data.remove(record)
  new_dataframe:DataFrame = DataFrame(data=data)
  new_dataframe.to_csv(WORDS_TO_LEARN_CSV_FILE, index=False)

def got_right():
  remove_and_save_remaining(words_data, current_card_record)
  generate_flash_card()

# ---------------------------------- CREATING NEW FLASH CARDS ----------------- #

def generate_flash_card() -> None:
  global bg_image, current_card_record
  bg_image = PhotoImage(file=FRONT_IMAGE)
  canvas.itemconfig(bg_image_container, image=bg_image)

  random_data_record = choice(words_data)
  current_card_record = random_data_record
  lang_list = [lang for lang in random_data_record.keys()]
  word_list = [word for word in random_data_record.values()]

  canvas.itemconfig(title_text, text=lang_list[0])
  canvas.itemconfig(word_text, text=word_list[0])

  tk_window.after(3000, get_translation, random_data_record)

# ---------------------------------- SHOW TRANSLATION ------------------------- #

def get_translation(card):
  global bg_image
  bg_image = PhotoImage(file=BACK_IMAGE)
  canvas.itemconfig(bg_image_container, image=bg_image)
  lang_list = [lang for lang in card.keys()]
  word_list = [word for word in card.values()]
  canvas.itemconfig(title_text, text=lang_list[1])
  canvas.itemconfig(word_text, text=word_list[1])

# ---------------------------------- UI SETUP --------------------------------- #

tk_window:Tk = Tk()
tk_window.config(padx=50, pady=50, background=BACKGROUND_COLOR)

# ---------------------------------- SETTING UP CANVAS ------------------------ #

canvas:Canvas = Canvas(height=530, width=800, background=BACKGROUND_COLOR, highlightthickness=0) 
canvas.grid(row=0, column=0, columnspan=2)

bg_image = PhotoImage(file=FRONT_IMAGE)
bg_image_container = canvas.create_image(400, 270, image=bg_image)

title_text = canvas.create_text(400, 150, text='', font=TITLE_FONT)
word_text = canvas.create_text(400, 270, text='', font=WORD_FONT)

right_button_image = PhotoImage(file=RIGHT_IMAGE)
got_right_button:Button = Button(image=right_button_image, command=got_right)
got_right_button.grid(row=1, column=0, pady=20)

wrong_button_image = PhotoImage(file=WRONG_IMAGE)
got_wrong_button:Button = Button(image=wrong_button_image, command=generate_flash_card)
got_wrong_button.grid(row=1, column=1, pady=20)

generate_flash_card()

tk_window.mainloop()