import pygame
# RENAME TO AlgoMap IMMEDIATELY!!!!!
font = None
follower = None
mousedown = False
def start():
    global font
    global follower
    pygame.init()
    follower = pygame.Rect(0, 0, 10, 10)
    font = pygame.font.Font(None, 40)
def update():
    pygame.display.update()
def quit():
    pygame.display.quit()
def main_update(buttons: list):
    # Run Every Frame.
    global mousedown
    for event in pygame.event.get():
        if event == pygame.MOUSEBUTTONDOWN:
            mousedown = True
        else:
            mousedown = False
    follower.x, follower.y = pygame.mouse.get_pos()
    for button in buttons:
        if button.rect.colliderect(follower) and mousedown:
            button.clicking = True
        else:
            button.clicking = False

def render_all(screen, items):
    # Draws all items in list order.
    # Items at end of the list are top layer.
    for item in items:
        item.draw(screen)

class Clock():
    # Unnecessary class, but helpful for physics and timing. No clue why you would use it, but it's here if you want to.
    def __init__(self):
        self.fps = 60
    
    def begin(self):
        self.clock = pygame.time.Clock(self.fps)

class Box():
    # A simple Box. Can have text.
    def __init__(self):
        self.x = 0
        self.y = 0
        self.width = 50
        self.height = 50
        self.text = "Box"
        self.color = (0, 0, 0)
        self.textcolor = (255, 255, 255)
        self.text_offset = (5, 5)
        self.highlighted = False
        self.faded = False
        self.textbox = font.render(self.text, True, self.textcolor)
    
    def update(self):
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        self.textbox = font.render(self.text, True, self.textcolor)
        

    def draw(self, screen):
        if not self.faded:
            pygame.draw.rect(screen, self.color, self.rect)
        if self.highlighted:
            pygame.draw.rect(screen, (0, 222, 0), self.rect, 3)
        screen.blit(self.textbox, (self.x + self.text_offset[0], self.y + self.text_offset[1], self.width, self.height))

class image():
    # Useful for rendering images.
    def __init__(self):
        self.x = 0
        self.y = 0
        self.image = 0
    
    def render(self, screen):
        screen.blit(self.image, (self.x, self.y))
class Screen():
    # Create first thing. It's the window. You can fully control it.
    def __init__(self):
        self.width = 1000
        self.height = 1000
        self.color = (225, 225, 225)
        self.caption = "AlgoMap"
    def start(self):
        pygame.display.set_caption(self.caption)
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.screen.fill(self.color)

class HorizontalGridContainer():
    # A container that automatically arranges items in a horizontal line.
    def __init__(self):
        self.items = []
        self.item_rects = []
        self.spacing = 10
        self.x = 0
        self.y = 0
    
    def update(self):
        counter = 0
        for item in self.items:
            item.x = counter * (item.width+self.spacing) + self.x
            item.y = self.y
            item.update()
            self.item_rects.append(item.rect)
            counter += 1

    def render(self, screen):
        for item in self.items:
            item.draw(screen)

class VerticalGridContainer():
    # Sets items in a vertical line. Automatically arranges them.
    def __init__(self):
        self.items = []
        self.item_rects = []
        self.spacing = 10
        self.x = 0
        self.y = 0
    
    def update(self):
        counter = 0
        for item in self.items:
            item.y = counter * (item.height+self.spacing) + self.y
            item.x = self.x
            item.update()
            self.item_rects.append(item.rect)
            counter += 1

    def render(self, screen):
        for item in self.items:
            item.draw(screen)

class TextBox():
    # A text box. Only used for displaying text. No inputting capabilities. Use a button for that.
    def __init__(self):
        self.x = 0
        self.y = 0
        self.width = 50
        self.height = 50
        self.text = "TextBox"
        self.color = (0, 0, 0)
        self.textbox = font.render(self.text, True, self.color)
    
    def update(self):
        self.textbox = font.render(self.text, True, self.color)
    
    def render(self, screen):
        screen.blit(self.textbox, (self.x, self.y, self.width, self.height))

class Button():
    # A button. Can be clicked. Can have text. Can be colored.
    def __init__(self):
        self.x = 0
        self.y = 0
        self.width = 100
        self.height = 50
        self.clicking = False
        self.text = "Button"
        self.color = (0, 0, 0)
        self.textcolor = (255, 255, 255)
        self.text_offset = (5, 5)
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        self.textbox = font.render(self.text, True, self.textcolor)

    def update(self):
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        self.textbox = font.render(self.text, True, self.textcolor)

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        screen.blit(self.textbox, (self.x + self.text_offset[0], self.y + self.text_offset[1]))
