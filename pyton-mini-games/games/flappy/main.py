import pygame
import random
import os

from common.colors import *
from common.constants import *
from common.ui import draw_score, draw_paused, draw_start_msg

def run_flappy(screen):

    clock = pygame.time.Clock()

    base = os.path.abspath(os.path.join(os.path.dirname(__file__), "../ ../assets/flappy"))

    bg = pygame.image.load(os.path.join(base, "bg.png")).convert()
    bg = pygame.transform.smoothscale(bg,(width,height))

    bird_img = pygame.image.load(os.path.join(base,"bird.png")).convert_alpha()
    bird_img = pygame.transform.smoothscale(bird_img,(40,40))

    bird_w, bird_h = bird_img.get_size