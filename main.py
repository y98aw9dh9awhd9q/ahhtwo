#benjamin lam , keyahhno acarkey
#2026-04-17
#visual novel


import pygame
from scene import scene
from story import story
import os

pygame.init()
width      = 800
height     = 600
fps        = 60
flags      = pygame.RESIZABLE
screen     = pygame.display.set_mode((width, height), flags)
pygame.display.set_caption("key and a car key ")
clock      = pygame.time.Clock()
fullscreen = False
#initilaieation

def loadAssets(name):
    folder     = f"assets/scene/{name}"
    background = None
    character  = None

    if os.path.exists(folder):
        for file in os.listdir(folder):
            path = os.path.join(folder, file)

            if file.lower().startswith("background"):
                background = pygame.image.load(path).convert()
            #startswith because images can have many extensions
            elif file.lower().startswith("character"):
                character  = pygame.image.load(path).convert_alpha()

    return background, character
    #i sure wonder what this does

def loadScene(name):
    data     = story[name]
    bg, char = loadAssets(name)
    s        = scene(screen, bg, char)
    s.setText(data["text"])

    if data["choices"]:
        s.setChoices(data["choices"][0], data["choices"][1])
    return s
#loads scene

currentSceneName = "scene1"
currentScene     = loadScene(currentSceneName)

running = True
while running:
    events = pygame.event.get()

    for event in events:
        if event.type              == pygame.QUIT:
            running                 = False

        if event.type              == pygame.KEYDOWN:
            if event.key           == pygame.K_F11:
                fullscreen          = not fullscreen
                if fullscreen:
                    screen          = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
                else:
                    screen          = pygame.display.set_mode((width, height), pygame.RESIZABLE)
                currentScene.screen = screen

        if event.type              == pygame.VIDEORESIZE and not fullscreen:
            width, height           = event.w, event.h
            screen                  = pygame.display.set_mode((width, height), pygame.RESIZABLE)
            currentScene.screen     = screen
            #update screen ref ^

    currentScene.update(events)
    currentScene.draw()
    #update and draw scene ^

    choice = currentScene.getChoice()

    if choice is not None:
        data                     = story[currentSceneName]
        if currentSceneName     == "ending":
            if choice           == 0:
                currentSceneName = "scene1"
                currentScene     = loadScene(currentSceneName)
            else:
                running          = False
        else:
            currentSceneName     = data["next"][choice]
            currentScene         = loadScene(currentSceneName)
        #scene switching ^

    pygame.display.flip()
    clock.tick(fps)

pygame.quit()