#!/usr/bin/env python3
from blessed import Terminal
import time
import random
import math
from terrain import Terrain

TERRAIN_FRACTION = .02
# BOMB_SPEED = .01
# TIME_INTERVAL = 0.5

class Level:
  def __init__(self):
    self.width = 1000
    self.terrain = Terrain(self.width)
    self.shrubs = make_shrubs(100, self.width)
    #self.average_height = .25

class Shrub:
  def __init__(self, position):
    self.position_x = position
    
def make_shrubs(count, levelwidth):
  result = []
  for i in range(count):
    result.append(Shrub(random.rand(0,levelwidth)))
  return result


# class Terrain:
#   def __init__(self, width):
#     #self.heights = self.generate_constant(width, 0.1)
#     self.average_height = 20
#     # self.height_alteration = .15
#     self.slope = random.random()
#     self.width = width
#     self.slope_addition = 0

#   def generate_constant(width, height):
#     return [height] * width

#   def generate_terrain(self):
#       heights = [self.average_height]
#       for i in range(self.width):
#          random_number = random.random() * 20
#          last_height = heights[-1] + self.slope
#          random_bias = last_height - self.average_height
#          if random_bias > 0:
#              if random_number > random_bias:
#                  _slope_addition = random.randint(0,1)
#              elif random_number < random_bias:
#                  _slope_addition = -1
#          elif random_bias < 0:
#              if random_number > -random_bias:
#                  _slope_addition = random.randint(-1,0)
#              elif random_number < -random_bias:
#                  _slope_addition = 1
#          elif random_bias == 0:
#              determinant = random.randint(0, 1)
#              if determinant == 0:
#                  _slope_addition = 1
#              else:
#                  _slope_addition = -1
#          self.slope += _slope_addition
#          heights.append(last_height)
#       return heights





class GameState:
    def __init__(self):

      self.level = Level()
      # Maybe??
      self.left_x = 0
      # self.bomb_dropping = False
      # self.bomb_position = 1.0
      #Not sure we need to keep this...
      self.last_action=time.time()

    def get_current_level(self):
      return self.level

    def advance_time(self):
      self.left_x += 1
         #move game state forward in some way because time is advancing
      # self.bomb_position -= BOMB_SPEED

         #check if the bomb has hit the ground/ 
      # if self.bomb_position <= self.terrain_height:
      #  self.bomb_dropping = False

    # def drop_bomb(self):
         # begin dropping the bomb
      # self.bomb_dropping = True
      # self.bomb_position = 1.0
      # pass


class TerminalView:
    def __init__(self, term, gamestate):
        self.gstate = gamestate
        self.term = term
    
    def render(self):
        print(self.term.clear)

        # 1. Determine what parts of the world will be visible. That is,
        #  what's the clipping for x and then what's the formula to map
        #  world X into terminal X. Y is easier since we decided that it's just
        #  [0-1] -> [0, term_height].

        # Perhaps this needs to take some projection?
        #self.gstate.get_current_level().render(self.term)

        # terrain_height_lines = round(self.term.height * .25)
        # bomb_row = self.term.height - round(self.term.height * self.gstate.bomb_position)
        # bomb_column = round(self.term.width * 0.5)

        # with self.term.location(0, self.term.height - terrain_height_lines):
        #   # First, draw the terrain itself
        #   for i in range(terrain_height_lines):
        #     print("#" * self.term.width)

        # If there's a falling bomb, draw that
        # if self.gstate.bomb_dropping:
        #   with self.term.location(bomb_column, bomb_row):
        #       print("v")
        # with self.term.location(bomb_column,0):
        #  print("  ______")
        # with self.term.location(bomb_column,1):
        #  print("»|___v__)¦")
          

def main():
  # Initialize the terminal
  term = Terminal()
  gstate = GameState()
  view = TerminalView(term, gstate)
  
  # Wait for a keypress
  #print("\nPress q to exit...")
  with term.cbreak():
    val = ''
    while val.lower() != 'q':
  #    val = term.inkey(timeout=.01)
  #    if val.name == 'KEY_UP':
  #      pass
  #    elif val.name == 'KEY_DOWN':
  #      pass
  #    elif val.lower() == 'b':
  #      gstate.drop_bomb()

      view.render()

      # Should the time advance? It could be that we need to keep track of this if, perhaps, a key is held down
      # current_time = time.time()
      # if current_time - gstate.last_action >= gstate.time_interval:
      # gstate.last_action = current_time
      #gstate.advance_time()

print('bye!')

if __name__ == "__main__":
    main()
