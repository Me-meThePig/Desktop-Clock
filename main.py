import customtkinter as ctk
from settings import *
import time

class App(ctk.CTk):
    def __init__(self):
        super().__init__(fg_color = 'black')

        # get rid of title and icon (not really needed because window is borderless)
        self.title('')
        self.iconbitmap('empty.ico')

        # set the app size and location
        self.geometry('380x160+10+40')
        self.resizable(False, False)

        # make the window transparent, borderless, and always on top
        self.attributes('-transparentcolor', 'black')
        self.attributes('-topmost', True)
        self.overrideredirect(True)

        # create clock and menu buttons
        self.create_control_menu()
        self.create_clock()

        # change alpha
        self.alpha_var.trace_add('write', self.change_alpha)

        self.mainloop()

    def set_time(self):
        # time logic
        hour = time.localtime().tm_hour % 12
        minute = time.localtime().tm_min
        meridiem = 'AM' if time.localtime().tm_hour < 12 else 'PM'

        # set time
        self.text_var.set(f'{hour:02}:{minute:02} {meridiem}')

        # restart time logic
        self.after(1000, self.set_time)

    def create_clock(self):
        # clock logic
        self.text_var = ctk.StringVar()
        self.set_time()

        clock = ctk.CTkLabel(self, textvariable = self.text_var, font = ('Calibri bold', 72), text_color=TEXT_COLOR)
        clock.pack(expand = True, fill = 'both', side = 'left')

    def create_control_menu(self):
        frame = ctk.CTkFrame(self, fg_color = 'transparent')
        frame.pack(side = 'left')

        exit_button = ctk.CTkButton(frame,
                                    width = 20,
                                    text = 'X',
                                    font =('Calibri bold', 24),
                                    fg_color = PRIMARY_COLOR,
                                    hover_color=HOVER_COLOR,
                                    text_color = TEXT_COLOR,
                                    corner_radius = 40,
                                    command = self.quit)
        exit_button.pack(side = 'top', pady = 10)

        self.alpha_var = ctk.IntVar(value = 100)
        alpha_slider = ctk.CTkSlider(frame,
                                     orientation = 'vertical',
                                     from_ = 50,
                                     to = 100,
                                     variable = self.alpha_var,
                                     button_color = PRIMARY_COLOR,
                                     button_hover_color = HOVER_COLOR,
                                     fg_color = SLIDER_TOP_COLOR,
                                     progress_color = SLIDER_BOTTOM_COLOR)
        alpha_slider.pack(side = 'top', pady = 10)

    def change_alpha(self, *args):
        # alpha must be divided by 100 because the slider widget only works with integers
        self.attributes('-alpha', self.alpha_var.get() / 100)

if __name__ == '__main__':
    App()