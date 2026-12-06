#Import module
import tkinter as tk
from tkinter import StringVar

# - WINDOW SETUP -
main_window = tk.Tk() #create main window
main_window.geometry('312x324') #window size
main_window.title('My_Calculator') #window name

# - GLOBAL VARIABLES -
expression = '' #value of the buttons clicked together
input_text = StringVar() #updates with val of expression

# - FUNCTIONS -
#Handles number/operation button click
def btn_click(item):
    global expression
    expression = expression + str(item)
    input_text.set(expression) #what happens in expression affects the input_text

#Clears input field
def btn_clear():
    global expression
    expression = "" #Clears field
    input_text.set("")

#Evaluates the expression
def btn_equal():
    global expression
    # ~ERROR HANDLING~
    try:
        result = str(eval(expression)) #handles operation
        input_text.set(result) #update input_text and display the results
        expression = "" #restart expression for next operation
    except:
        input_text.set('ERROR!') #error handler
        expression = ""

# - FRAMES FOR WIDGET ORGANIZATION -
#~top frame~
input_frame = tk.Frame(main_window, width = 312, height = 50, bd = 0, highlightbackground = 'black',
                       highlightcolor = 'black', highlightthickness = 1)
#~pack frame~
input_frame.pack(side = 'top') #places input box at top


# - ENTRY WIDGET (input field) -
input_field = tk.Entry(input_frame, font = ('Arial', 18, 'bold'), textvariable = input_text,
                       width = 50, bg = "#eee", bd = 0, justify = 'right')
input_field.grid(row = 0, column = 0)
input_field.pack(ipady = 10)

# - BUTTONS FRAME -
btns_frame = tk.Frame(main_window, width = 312, height = 272.5, bg = "grey")
btns_frame.pack() #use pack manager to position the button frame on window

# - CLEAR AND DIVISION BUTTONS -  *FIRST ROW*
# ~CLEAR~
btn_clearing = tk.Button(btns_frame, text = 'clear', fg = 'black', width = 32, height = 3, bd = 0,
                         bg = '#eee', cursor = 'hand2', command = btn_clear) #creates CLEAR button
btn_clearing.grid(row = 0, column = 0, columnspan = 3, padx = 1, pady = 1) #place 'clear' btn in grid
# ~DIVIDE~
btn_div = tk.Button(btns_frame, text = '/', fg = 'black', width = 10, height = 3, bd = 0, bg = '#eee',
               cursor = 'hand2', command = lambda: btn_click('/')) #creates DIVISION op btn
btn_div.grid(row = 0, column = 3, padx = 1, pady =1) #place division op '/' in grid

# - NUMBERS '7', '8', '9', AND MULTIPLICATION BUTTONS -   *SECOND ROW*
# ~SEVEN~
tk.Button(btns_frame, text = "7", fg = 'black', width = 10, height = 3, bd = 0, bg = '#fff',
          cursor = 'hand2', command = lambda: btn_click(7)).grid(row = 1, column = 0, padx = 1, pady = 1)
# ~EIGHT~
tk.Button(btns_frame, text = "8", fg = 'black', width = 10, height = 3, bd = 0, bg = '#fff',
          cursor = 'hand2', command = lambda: btn_click(8)).grid(row = 1, column = 1, padx = 1, pady = 1)
# ~NINE~
tk.Button(btns_frame, text = "9", fg = 'black', width = 10, height = 3, bd = 0, bg = '#fff',
          cursor = 'hand2', command = lambda: btn_click(9)).grid(row = 1, column = 2, padx = 1, pady = 1)
# ~MULTIPLY~
tk.Button(btns_frame, text = "*", fg = 'black', width = 10, height = 3, bd = 0, bg = '#eee',
          cursor = 'hand2', command = lambda: btn_click('*')).grid(row = 1, column = 3, padx = 1, pady = 1)

# - NUMBERS '4', '5', '6', AND SUBTRACTION BUTTONS -   *THIRD ROW*
# ~FOUR~
tk.Button(btns_frame, text = "4", fg = 'black', width = 10, height = 3, bd = 0, bg = '#fff',
          cursor = 'hand2', command = lambda: btn_click(4)).grid(row = 2, column = 0, padx = 1, pady = 1)
# ~FIVE~
tk.Button(btns_frame, text = "5", fg = 'black', width = 10, height = 3, bd = 0, bg = '#fff',
          cursor = 'hand2', command = lambda: btn_click(5)).grid(row = 2, column = 1, padx = 1, pady = 1)
# ~SIX~
tk.Button(btns_frame, text = "6", fg = 'black', width = 10, height = 3, bd = 0, bg = '#fff',
          cursor = 'hand2', command = lambda: btn_click(6)).grid(row = 2, column = 2, padx = 1, pady = 1)
# ~SUBTRACT~
tk.Button(btns_frame, text = "-", fg = 'black', width = 10, height = 3, bd = 0, bg = '#eee',
          cursor = 'hand2', command = lambda: btn_click('-')).grid(row = 2, column = 3, padx = 1, pady = 1)

# - NUMBERS '1', '2', '3', AND ADDITION BUTTONS -   *FOURTH ROW*
# ~THREE~
tk.Button(btns_frame, text = "1", fg = 'black', width = 10, height = 3, bd = 0, bg = '#fff',
          cursor = 'hand2', command = lambda: btn_click(1)).grid(row = 3, column = 0, padx = 1, pady = 1)
# ~TWO~
tk.Button(btns_frame, text = "2", fg = 'black', width = 10, height = 3, bd = 0, bg = '#fff',
          cursor = 'hand2', command = lambda: btn_click(2)).grid(row = 3, column = 1, padx = 1, pady = 1)
# ~ONE~
tk.Button(btns_frame, text = "3", fg = 'black', width = 10, height = 3, bd = 0, bg = '#fff',
          cursor = 'hand2', command = lambda: btn_click(3)).grid(row = 3, column = 2, padx = 1, pady = 1)
# ~ADDITION
tk.Button(btns_frame, text = "+", fg = 'black', width = 10, height = 3, bd = 0, bg = '#eee',
          cursor = 'hand2', command = lambda: btn_click('+')).grid(row = 3, column = 3, padx = 1, pady = 1)

# - NUMBER '0', DECIMAL POINT, EQUAL SIGN - *FIFTH ROW~
# ~ZERO~
tk.Button(btns_frame, text = "0", fg = 'black', width = 21, height = 3, bd = 0, bg = '#fff',
          cursor = 'hand2', command = lambda: btn_click(0)).grid(row = 4, column = 0, columnspan = 2, padx = 1, pady = 1)
# ~DECIMAL POINT~
tk.Button(btns_frame, text = ".", fg = 'black', width = 10, height = 3, bd = 0, bg = '#eee',
          cursor = 'hand2', command = lambda: btn_click('.')).grid(row = 4, column = 2, padx = 1, pady = 1)
# ~EQUAL SIGN~
tk.Button(btns_frame, text = "=", fg = 'black', width = 10, height = 3, bd = 0, bg = '#eee',
          cursor = 'hand2', command = lambda: btn_equal()).grid(row = 4, column = 3, padx = 1, pady = 1)
main_window.mainloop()
