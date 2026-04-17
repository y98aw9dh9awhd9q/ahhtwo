import pygame

pygame.font.init()

class scene:
    def __init__(self, screen, background=None, character=None):
        #none used as default because i dont have any assets yet

        self.screen     = screen
        self.background = background
        self.character  = character
        #set the scene ^

        self.font         = pygame.font.SysFont("Arial", 24)
        self.text         = ""
        self.wrappedLines = []
        self.index        = 0
        self.lastUpdate   = 0
        self.finished     = False
        #text settings ^

        self.choices        = []
        self.choiceSelected = None
        self.showChoices    = False
        self.hoveredChoice  = None
        self.choiceRects    = []
        #choice system ^

        #the equals are aligned per section

    def setText(self, text):
        self.text        = text
        self.index       = 0
        self.lastUpdate  = pygame.time.get_ticks()
        self.finished    = False
        self.showChoices = False
        #initialization ^

        words               = text.split(" ")
        lines               = []
        currentLine         = []
        maxWidth            = self.screen.get_width() - 60

        for word in words:
            testLine        = " ".join(currentLine + [word])
            if self.font.size(testLine)[0] < maxWidth:
                currentLine.append(word)
            else:
                lines.append(" ".join(currentLine))
                currentLine = [word]

        lines.append(" ".join(currentLine))
        self.wrappedLines = lines
        #wrap text ^

    def setChoices(self, choice1, choice2):
        self.choices = [choice1, choice2]

    def update(self, events):
        mousePos = pygame.mouse.get_pos()
        self.hoveredChoice = None

        for i, rect in enumerate(self.choiceRects):
            if rect.collidepoint(mousePos):
                self.hoveredChoice = i
        #hover detection ^

        for event in events:
            if (event.type                   == pygame.KEYDOWN and event.key
                                             == pygame.K_SPACE):
                if not  self.finished:
                        self.finishText()
                elif    self.showChoices:
                        self.choiceSelected = 0

            if event.type                   == pygame.MOUSEBUTTONDOWN:
                if not  self.finished:
                        self.finishText()
                elif    self.showChoices and self.hoveredChoice is not None:
                        self.choiceSelected = self.hoveredChoice
        #input handling ^

        if not self.finished:
            now                  = pygame.time.get_ticks()
            if now - self.lastUpdate > 15:
                self.index      += 1
                self.lastUpdate  = now

            if self.index >= len(self.text):
                self.finished    = True
                self.showChoices = True
                #typewriter effect ^

    def finishText(self):
        self.index       = len(self.text)
        self.finished    = True
        self.showChoices = True

    def draw(self):
        if  self.background:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill((200, 200, 200))
        #draw background ^

        if self.character:
            charRect = self.character.get_rect(center=(self.screen.get_width() // 2, 300))
            self.screen.blit(self.character, charRect)
        #draw character ^

        #MOVE TEXT BOX UP
        boxRect = pygame.Rect(20, self.screen.get_height() - 260, self.screen.get_width() - 40, 140)
        pygame.draw.rect(self.screen, (255, 255, 255), boxRect)
        pygame.draw.rect(self.screen, (0, 0, 0), boxRect, 3)
        #draw text box ^

        charsLeft      = self.index
        yOffset        = boxRect.y + 10

        for line in self.wrappedLines:
            if charsLeft <= 0:
                break

            visible    = line[:charsLeft]
            surf       = self.font.render(visible, True, (0, 0, 0))
            self.screen.blit(surf, (boxRect.x + 10, yOffset))

            charsLeft -= len(line) + 1
            yOffset   += self.font.get_linesize()
        #draw text ^

        self.choiceRects = []

        if self.showChoices and self.choices:
            for i, choice in enumerate(self.choices):
                choiceRect = pygame.Rect(
                    40,
                    boxRect.bottom + 10 + i * 45,
                    self.screen.get_width() - 80,
                    35
                )

                self.choiceRects.append(choiceRect)
            #moves choices

                if self.hoveredChoice == i:
                    color = (220, 220, 255)
                else:
                    color = (180, 180, 180)
                #choice highlighting
                pygame.draw.rect(self.screen, color, choiceRect)
                pygame.draw.rect(self.screen, (0, 0, 0), choiceRect, 2)

                textSurf = self.font.render(choice, True, (0, 0, 0))
                self.screen.blit(textSurf, (choiceRect.x + 10, choiceRect.y + 5))
    #draw choices ^

    def getChoice(self):
        return self.choiceSelected