#!/usr/bin/env python3
from blessed import Terminal
import random
import math

class Viewport():
    def __init__(self, term,  starting_x, view_width, view_height):
        self.x = starting_x
        self.width = view_width
        self.height = view_height
        self.term = term

    def to_screen_cords(self, wcords):
        scaled_x = int((wcords.x - self.x)/ self.width * self.term.width)
        scaled_y = int(wcords.y / self.height * self.term.height)
        return ScreenCords(scaled_x, scaled_y)
    
    def to_world_cords(self, scords):
        scaled_x = scords.x * self.width / self.term.width + self.x
        scaled_y = scords.y * self.height / self.term.height
        return WorldCords(scaled_x, scaled_y)

    def advance_world_x(self, x_delta):
        self.x += x_delta

    def check_world_x_scope(self, wcords):
        x_to_check = self.to_screen_cords(wcords).x
        if x_to_check < 0 or x_to_check > self.term.width:
            return False
        else:
            return True

    def find_cut_size(self, blueprints, wcords):
        length = len(blueprints[0])
        distance_available = self.term.width - self.to_screen_cords(wcords).x
        cut_length = max(length - distance_available, 0)
        return cut_length

    def cut_print_string(self, cut_length, blueprints_to_cut):
        new_blueprints = []
        length = len(blueprints_to_cut[0])
        for string_to_cut in blueprints_to_cut:
            new_blueprints.append(string_to_cut[0:length - cut_length])
        return new_blueprints

class WorldCords():
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

class ScreenCords():
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

class SurfaceToAirStation():
    def __init__(self, plane):
        self.wcords = WorldCords(random.random() * 100)
        self.plane_coordinates = plane.wcords

    def fire(self):
        self.locate_plane

    def locate_plane(self, plane):
        self.fire_position = plane.future_position

    def get_sa_blueprints(self):
        return ("  \\\\          ","   \\\\/‾‾‾‾‾‾\\ ","/‾‾‾‾‾‾‾‾‾‾‾‾\\","\\(o)(o)(o)(o)/")
  
class Bomb():
    bomb_count = 0
    def __init__(self, speed, plane, viewport):
        self.wcords = WorldCords()
        self.plane = plane
        self.speed = speed
        self.viewport = viewport

    def advance_bomb_count(self):
        Bomb.bomb_count += 1

    def bomb_explodes(self):
        Bomb.bomb_count -= 1

    def move_bomb(self, plane):
        self.wcords.y += self.speed
        self.wcords.x += plane.plane_speed

    def check_stoppage(self, heights):
        if self.wcords.y + 3 > heights[int(self.wcords.x)]:
            self.bomb_explodes()
            return True
        else:
            return False
    
    def drop_bomb(self, plane):
        self.advance_bomb_count()
        plane_scords =  self.viewport.to_screen_cords(plane.wcords)
        bomb_x = plane_scords.x + 12
        bomb_y = plane_scords.y + 5
        place_cords = ScreenCords(bomb_x, bomb_y)
        self.wcords = self.viewport.to_world_cords(place_cords)

    def get_bomb_blueprints(self):
        return "\\/ ", " ||", "V  "
 
class Level():
    def __init__(self, sa_status, sa_count):
        self.level_width = 100
        self.sa = sa_status
        self.sa_count = sa_count

class Plane():
    def __init__(self):
        self.wcords = WorldCords(4, 15)
        self.normal_plane_speed = .4
        self.plane_speed = self.normal_plane_speed

    def raise_plane(self, term, viewport):
        self.wcords.y -= viewport.height / term.height

    def lower_plane(self, term, viewport, heights):
        self.wcords.y += viewport.height / term.height

    def accelerate(self):
        if self.plane_speed != 0:
            self.plane_speed -= .1

    def deccelerate(self):
        self.plane_speed += .1

    def move_plane(self):
        self.wcords.x += self.plane_speed

    def get_plane_blueprints(self):
        return "           ,-.   ", " _,.      /  /   ", "; \\____,-==-._  )", "//_    `----\' {+>", "`  `\'--/  /-\'`(  ", "      /  /       ", "      `=\'        "

class GameState():
    def __init__(self, term):
        self.term = term

class Terrain():
    def __init__(self, width):
        self.width = width
        self.average_height = 20
        self.slope = random.random()
        self.slope_addition = 0

    def generate_random_terrain(self):
        heights = [self.average_height]
        for i in range(self.width - 1):
            random_number = random.random() * 5
            last_height = heights[-1]
            bias_factor = last_height - self.average_height
            if bias_factor != 0:
                determ = bias_factor / math.fabs(bias_factor)
            else:
                determ = 1
            if random_number > math.fabs(bias_factor):
                self.slope_addition = random.randint(0, 1) * determ * .25
            else:
                self.slope_addition = determ * -.2
            self.slope += self.slope_addition
            new_height = last_height + self.slope
            heights.append(new_height)
        return heights

class TerminalView():
    def __init__(self, term, heights, viewport):
        self.term = term
        self.code_view_length = viewport.width
        self.left_x = 0
        self.heights = heights
        self.viewport = viewport

    def get_current_view(self, left_x):
        self.left_x = left_x

    def render_terrain(self):
        print(self.term.clear)
        for i in range(self.term.width):
            _code_index = int(i * self.code_view_length / self.term.width) + self.left_x
            _curr_height = self.heights[_code_index]
            _starting_y = self.term.height - _curr_height
            marks = ""
            for num in range(_curr_height):
                marks = marks + self.term.move(_starting_y + num, i) + "#"
            print(marks, end="", flush=True)

    def render_bomb(self, bomb):
        _bomb_blueprints = bomb.get_bomb_blueprints
        for i in range(len(_bomb_blueprints)):
            scords = self.viewport.to_screen_cords(bomb.wcords)
            print(self.term.move(scords.y + i, scords.x) + _bomb_blueprints[i], end="")

    def render_plane(self, plane):
        _plane_blueprints = plane.get_plane_blueprints()
        cut_length = self.viewport.find_cut_size(_plane_blueprints, plane.wcords)
        _plane_blueprints = self.viewport.cut_print_string(cut_length, _plane_blueprints)
        for i in range(len(_plane_blueprints)):
            scords = self.viewport.to_screen_cords(plane.wcords)
            print(self.term.move(scords.y + i, scords.x) + self.term.bold(_plane_blueprints[i]), end="")

    def render_sa(self, sa, blueprints):
        _sa_blueprints = blueprints
        for i, str in enumerate(_sa_blueprints):
            scords = self.viewport.to_screen_cords(sa.wcords)
            print(self.term.move((self.term.height - self.heights[int(sa.wcords.x)]) + i - 4, scords.x) + self.term.bold(str), end="")

    def render(self, plane, sa_list, bomb_list):
        self.render_terrain()
        self.render_plane(plane)
        for elem in sa_list:
            if self.viewport.check_world_x_scope(elem.wcords):
                blueprints = elem.get_sa_blueprints()
                cut_length = self.viewport.find_cut_size(blueprints, elem.wcords)
                new_blueprint = self.viewport.cut_print_string(cut_length, blueprints)
                self.render_sa(elem, new_blueprint)
        if Bomb.bomb_count > 0:
            for elem in bomb_list:
                if self.viewport.check_world_x_scope(elem.wcords):
                    self.render_bomb(elem)

def main():
    term = Terminal()
    gstate = GameState(term)
    current_level = Level(True, 3)
    plane = Plane()
    viewport = Viewport(term, 0, 20, 100)
    terrain = Terrain(current_level.level_width)
    sa_list = []
    if current_level.sa:
        for i in range(current_level.sa_count):
            sa_list.append(SurfaceToAirStation(plane))
    heights = terrain.generate_random_terrain()
    heights = [int(i / viewport.height * term.height) for i in heights]
    view = TerminalView(term, heights, viewport)
    var = ""
    bomb_list = []
    counter = 0
    while (var.lower() != 'q') and (viewport.check_world_x_scope(plane.wcords)):
        with term.hidden_cursor():
            with term.cbreak():
                var = term.inkey(timeout=.05)
                if var.code == term.KEY_UP and plane.wcords != 0:
                    plane.raise_plane(term, viewport)
                elif var.code == term.KEY_DOWN:
                    plane.lower_plane(term, viewport, heights)
                elif var.lower() == 'b':
                    bomb = Bomb(.5, plane, viewport)
                    bomb.drop_bomb(plane)
                    bomb_list.append(bomb)
                    counter += 1
            plane.move_plane()
            if Bomb.bomb_count > 0:
                for i, elem in enumerate(bomb_list):
                    if viewport.check_world_x_scope(elem.wcords):
                        elem.move_bomb(plane)
                        if elem.check_stoppage(heights):
                            bomb_list.pop(i)
            if int((term.width - 1) * view.code_view_length / term.width) + viewport.x + plane.plane_speed < current_level.level_width:
                viewport.advance_world_x(plane.plane_speed)
                view.get_current_view(int(viewport.x))
            view.render(plane, sa_list, bomb_list)
    print(term.clear, len(bomb_list), counter, Bomb.bomb_count)

if __name__ == "__main__":
    main()