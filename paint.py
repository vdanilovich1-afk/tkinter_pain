import tkinter
from tkinter import colorchooser, Scale


class DrawingApp:
    def __init__(self, root):
        self.root = root
        self.root.title('Paint')
        self.canvas = tkinter.Canvas(width=500, height=600, bg='white')
        self.canvas.pack()
        self.current_tool = 'pencil'

        self.setup_toolbar()
        self.setup_binds()

        self.start_x, self.start_y = None, None
        self.color = 'black'
        self.line_width = 2
        self.temp_item = None

    def setup_toolbar(self):
        toolbar = tkinter.Frame(self.root)
        toolbar.pack(fill=tkinter.X)

        tools = [
            ('Карандаш', 'pencil'),
            ('Линия', 'line'),
            ('Прямоугольник', 'rectangle'),
            ('Овал', 'oval'),
            ('Ластик', 'eraser'),
            ('Очистить', 'clear')
        ]

        for text, tool in tools:
            btn = tkinter.Button(toolbar, text=text, command=lambda t=tool: self.set_tool(t))
            btn.pack(side=tkinter.LEFT)

        color_btn = tkinter.Button(toolbar, text='Цвет', command=self.choose_color)
        color_btn.pack(side=tkinter.LEFT)

        width_label = tkinter.Label(toolbar, text='Толщина:')
        width_label.pack(side=tkinter.LEFT)
        self.width_scale = Scale(toolbar, from_=1, to=20, orient=tkinter.HORIZONTAL,
                                 command=self.set_width)
        #self.width_scale.set(self.line_width)
        self.width_scale.pack(side=tkinter.LEFT)

    def set_tool(self, tool):
        if tool == 'clear':
            self.canvas.delete('all')
        else:
            self.current_tool = tool

    def choose_color(self):
        color = colorchooser.askcolor(title="Выберите цвет")[1]
        if color:
            self.color = color

    def set_width(self, value):
        self.line_width = int(value)

    def setup_binds(self):
        self.canvas.bind('<Button-1>', self.start_draw)
        self.canvas.bind('<B1-Motion>', self.draw)
        self.canvas.bind('<ButtonRelease-1>', self.end_draw)

    def start_draw(self, event):
        self.start_x, self.start_y = event.x, event.y

        if self.current_tool == 'pencil':
            self.last_x, self.last_y = event.x, event.y
        elif self.current_tool in ['line', 'rectangle', 'oval']:
            self.create_temp_item(event.x, event.y)

    def draw(self, event):
        if self.current_tool == 'pencil':
            self.canvas.create_line(self.last_x, self.last_y, event.x, event.y,
                                    width=self.line_width, fill=self.color, capstyle=tkinter.ROUND)
            self.last_x = event.x
            self.last_y = event.y
        elif self.current_tool == 'eraser':
            self.canvas.create_line(self.last_x, self.last_y, event.x, event.y,
                                    width=self.line_width, fill='white')
            self.last_x = event.x
            self.last_y = event.y
        elif self.current_tool in ['line', 'rectangle', 'oval']:
            self.update_temp_item(event.x, event.y)

    def end_draw(self, event):
        if self.current_tool in ['line', 'rectangle', 'oval'] and self.temp_item:
            self.create_permanent_item()
            self.canvas.delete(self.temp_item)
            self.temp_item = None

    def create_temp_item(self, x, y):
        if self.current_tool == 'line':
            self.temp_item = self.canvas.create_line(self.start_x, self.start_y, x, y,
                                                     width=self.line_width, fill=self.color)
        elif self.current_tool == 'rectangle':
            self.temp_item = self.canvas.create_rectangle(self.start_x, self.start_y, x, y,
                                                          width=self.line_width, outline=self.color)
        elif self.current_tool == 'oval':
            self.temp_item = self.canvas.create_oval(self.start_x, self.start_y, x, y,
                                                     width=self.line_width, outline=self.color)

    def update_temp_item(self, x, y):
        if self.temp_item:
            if self.current_tool == 'line':
                self.canvas.coords(self.temp_item, self.start_x, self.start_y, x, y)
            elif self.current_tool == 'rectangle':
                self.canvas.coords(self.temp_item, self.start_x, self.start_y, x, y)
            elif self.current_tool == 'oval':
                self.canvas.coords(self.temp_item, self.start_x, self.start_y, x, y)

    def create_permanent_item(self):
        coords = self.canvas.coords(self.temp_item)

        if self.current_tool == 'line':
            self.canvas.create_line(coords[0], coords[1], coords[2], coords[3],
                                    width=self.line_width, fill=self.color)
        elif self.current_tool == 'rectangle':
            self.canvas.create_rectangle(coords[0], coords[1], coords[2], coords[3],
                                         width=self.line_width, outline=self.color)
        elif self.current_tool == 'oval':
            self.canvas.create_oval(coords[0], coords[1], coords[2], coords[3],
                                    width=self.line_width, outline=self.color)

        print('1')
root = tkinter.Tk()
draw = DrawingApp(root)
root.mainloop()