import sys

import aiogram
import pydantic
import pygame
import requests

print('Python executable:', sys.executable)

print('Requests version:', requests.__version__)
print('Pydantic version:', pydantic.__version__)
print('Aiogram version:', aiogram.__version__)
print('Pygame version:', pygame.version.ver)