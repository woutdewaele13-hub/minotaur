from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import time
import os
import random

# ---------------------------
# GLOBALE VARIABELEN
# ---------------------------
spel_bezig = False
thread_timer = 0
last_player_pos = Vec3(0,0,0)
player_lives = 3
hearts = []
thread_points = []

app = Ursina()
window.shadows = False
camera.clip_far = 90



# ---------------------------
# UI & MENU
# ---------------------------
title_parent = Entity(parent=camera.ui)
title_text = Text(parent=title_parent, text="Theseus vs Minotaur\nDood de Minotaur!", origin=(0,0), scale=2, background=True, position=(0,0.25))
controls_text = Text(text="[WASD] Lopen | [Muis links] Aanvallen | [R] Schild oppakken | [T] Kaart | [ESC] Menu", origin=(0, 0), position=(0, -0.45), scale=1.2, color=color.white, background=True)
controls_text.background.color = color.black66


# ---------------------------
# DOOLHOF DATA
# ---------------------------
original_maze = [


[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,1],
[1,0,1,0,1,0,1,1,1,1,1,0,1,0,1,0,1,0,1,1,1,1,1,0,1,0,1,1,1,0,1,0,1,0,1,1,1,1,1,0,1],
[1,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,1,0,0,0,1,0,0,0,1],
[1,0,1,1,1,1,1,0,1,0,1,1,1,1,1,1,1,0,1,0,1,0,1,1,1,1,1,0,1,1,1,0,1,1,1,0,1,0,1,1,1],
[1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,0,0,1,0,1,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,1,0,0,0,1],
[1,1,1,1,1,0,1,0,1,1,1,1,1,0,1,0,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,1,1,0,1,0,1,1,1,0,1],
[1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,1,0,1,0,0,0,0,0,0,0,1,0,1],
[1,0,1,0,1,1,1,0,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1,0,1,0,1,0,1,1,1,1,1,0,1,0,1],
[1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,1,0,1,0,1,0,0,0,0,0,1,0,1],
[1,0,1,1,1,1,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,0,1,1,1,0,1,0,1,0,1,0,1,1,1,1,1,1,1,0,1],
[1,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,1,0,1,0,1,0,0,0,0,0,0,0,1,0,1],
[1,1,1,1,1,1,1,0,1,1,1,1,1,0,1,0,1,0,1,1,1,0,1,0,1,1,1,0,1,0,1,1,1,1,1,1,1,0,1,0,1],
[1,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,1,0,1,0,0,0,1,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,1],
[1,0,1,1,1,0,1,1,1,0,1,0,1,1,1,0,1,0,1,0,1,1,1,0,1,0,1,1,1,1,1,0,1,1,1,0,1,1,1,0,1],
[1,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1],
[1,0,1,0,1,1,1,1,1,0,1,1,1,0,1,1,1,1,1,0,1,0,1,1,1,1,1,1,1,0,1,0,1,0,1,1,1,1,1,0,1],
[1,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,1],
[1,1,1,1,1,0,1,1,1,1,1,0,1,1,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,0,1,1,1,1,1,0,1,1,1,1,1],
[1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
[1,0,1,1,1,0,0,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,0,0,0,0,1,1,1,0,1],
[1,0,1,1,1,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,1,0,0,0,1,0,0,0,0,1,1,1,0,1],
[1,0,1,1,1,0,0,0,0,1,0,1,0,1,1,1,1,1,0,1,1,1,1,1,1,1,0,1,0,1,1,1,0,0,0,0,1,1,1,0,1],
[1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
[1,1,1,1,1,0,1,1,1,1,1,0,1,1,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,0,1,1,1,1,1,0,1,1,1,1,1],
[1,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,1],
[1,0,1,1,1,0,1,1,1,0,1,0,1,1,1,0,1,0,1,0,1,1,1,0,1,0,1,1,1,1,1,0,1,1,1,0,1,1,1,0,1],
[1,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,1,0,1],
[1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,1,1,1,1,0,1,0,1,1,1,1,1,1,1,0,1,0,1,0,1,1,1,1,1,0,1],
[1,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,0,0,0,0,1],
[1,0,1,1,1,0,1,1,1,1,1,0,1,1,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,0,1,1,1,1,1,0,1,1,1,1,1],
[1,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,0,0,1,0,0,0,1],
[1,0,1,1,1,1,1,0,1,0,1,1,1,0,1,0,1,1,1,0,1,0,1,0,1,0,1,1,1,0,1,0,1,1,1,1,1,0,1,0,1],
[1,0,1,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,1,0,0,0,1,0,1,0,0,0,0,0,1,0,1],
[1,0,1,0,1,1,1,1,1,1,1,0,1,1,1,1,1,0,1,1,1,1,1,1,1,0,1,0,1,1,1,0,1,0,1,1,1,1,1,0,1],
[1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1],
[1,1,1,0,1,0,1,1,1,0,1,1,1,1,1,1,1,0,1,0,1,1,1,1,1,1,1,1,1,0,1,1,1,1,1,1,1,0,1,0,1],
[1,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,1],
[1,0,1,1,1,0,1,0,1,1,1,1,1,0,1,0,1,1,1,1,1,1,1,0,1,0,1,1,1,1,1,0,1,1,1,1,1,1,1,0,1],
[1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]

    ]

expanded_maze = []
for row in original_maze:
    wide = []
    for c in row: wide.extend([c]*3)
    for _ in range(3): expanded_maze.append(wide)

maze_width = len(expanded_maze[0])
maze_depth = len(expanded_maze)





# ---------------------------
# OPTIMIZED MINOTAUR CREATION
# ---------------------------
def create_minotaur(position=(67, 0, 62)):
    """
    Creates an optimized minotaur with ~100 parts (instead of 1000+)
    Much better performance while still looking scary!
    """
    minotaur = Entity(model=None, position=position)
    
    # Colors
    skin_col = color.rgb(70, 60, 55)    # Gray skin
    fur_col = color.rgb(30, 25, 20)     # Dark fur
    horn_col = color.rgb(150, 140, 130) # Bone color
    
    def add_part(parent, scale, pos, col, shape='cube'):
        return Entity(parent=parent, model=shape, color=col, scale=scale, position=pos)
    
    # --- TORSO (Muscular human upper body) ---
    torso = add_part(minotaur, (1.2, 2, 0.8), (0, 2, 0), skin_col)
    
    # Chest muscles (only 20 parts instead of 250!)
    for i in range(20):
        x_offset = random.uniform(-0.5, 0.5)
        y_offset = 1.5 + (i * 0.05)
        z_offset = random.uniform(-0.3, 0.4)
        add_part(minotaur, (random.uniform(0.15, 0.3), 0.12, 0.15), 
                 (x_offset, y_offset, z_offset), skin_col)
    
    # --- HEAD (Bull head) ---
    head_root = Entity(parent=minotaur, position=(0, 3.5, 0.3))
    
    # Main skull
    skull = add_part(head_root, (0.9, 0.7, 1.2), (0, 0, 0), fur_col)
    
    # Snout (extends forward)
    snout = add_part(head_root, (0.6, 0.4, 0.8), (0, -0.2, 0.6), fur_col)
    
    # Nostrils
    add_part(head_root, (0.15, 0.12, 0.1), (-0.15, -0.25, 1.0), color.black, 'sphere')
    add_part(head_root, (0.15, 0.12, 0.1), (0.15, -0.25, 1.0), color.black, 'sphere')
    
    # Horns (curved and menacing)
    for side in [-1, 1]:
        horn_base = Entity(parent=head_root, position=(0.4 * side, 0.3, 0))
        for i in range(12):
            curve_out = i * 0.08 * side
            curve_up = i * 0.12
            curve_forward = -i * 0.05
            scale = 0.22 - (i * 0.015)
            add_part(horn_base, scale, (curve_out, curve_up, curve_forward), horn_col, 'sphere')
    
    # Eyes (glowing red)
    eye_l = add_part(head_root, 0.12, (-0.25, 0.15, 0.8), color.red, 'sphere')
    eye_r = add_part(head_root, 0.12, (0.25, 0.15, 0.8), color.red, 'sphere')
    eye_l.unlit = eye_r.unlit = True
    
    # --- ARMS (Long, powerful) ---
    for side in [-1, 1]:
        # Shoulder
        add_part(minotaur, (0.5, 0.5, 0.5), (0.8 * side, 2.8, 0), skin_col, 'sphere')
        
        # Upper arm
        for i in range(8):
            y_pos = 2.6 - (i * 0.25)
            x_pos = (0.85 * side) + (sin(i * 0.3) * 0.05)
            add_part(minotaur, (0.35, 0.25, 0.35), (x_pos, y_pos, 0), skin_col)
        
        # Forearm
        for i in range(8):
            y_pos = 0.6 - (i * 0.08)
            x_pos = 0.85 * side
            add_part(minotaur, (0.3, 0.1, 0.3), (x_pos, y_pos, 0.2), skin_col)
        
        # Hand/Claws
        hand = add_part(minotaur, (0.4, 0.3, 0.3), (0.85 * side, -0.2, 0.3), skin_col)
        for f in range(4):
            claw_x = (f - 1.5) * 0.12
            add_part(hand, (0.05, 0.35, 0.05), (claw_x, -0.15, 0.1), color.black, 'cube')
    
    # --- LEGS (Digitigrade bull legs) ---
    for side in [-1, 1]:
        # Hip
        add_part(minotaur, (0.5, 0.4, 0.6), (0.5 * side, 0.8, 0), fur_col, 'sphere')
        
        # Thigh (thick and furry)
        for i in range(6):
            y_pos = 0.7 - (i * 0.12)
            add_part(minotaur, (0.45, 0.2, 0.5), (0.5 * side, y_pos, 0), fur_col)
        
        # Lower leg (bends backward)
        for i in range(6):
            y_pos = 0.1 - (i * 0.02)
            z_pos = -0.1 - (i * 0.08)
            add_part(minotaur, (0.35, 0.18, 0.35), (0.5 * side, y_pos, z_pos), fur_col)
        
        # Hoof (solid black block)
        add_part(minotaur, (0.5, 0.25, 0.7), (0.5 * side, -0.4, -0.6), color.black, 'cube')
    
    # --- TAIL ---
    tail_root = Entity(parent=minotaur, position=(0, 1.5, -0.5))
    for i in range(8):
        y_offset = -i * 0.15
        z_offset = -i * 0.12
        scale = 0.15 - (i * 0.015)
        add_part(tail_root, (scale, scale, 0.2), (0, y_offset, z_offset), fur_col)
    
    # Tail tuft
    add_part(tail_root, (0.25, 0.25, 0.15), (0, -1.2, -1), color.black, 'sphere')
    
    # Add collider to entire entity
    minotaur.collider = 'box'
    
    return minotaur

# ---------------------------
# MINOTAUR AI
# ---------------------------
class MinotaurAI:
    """Simple AI that makes the minotaur chase the player"""
    def __init__(self, minotaur_entity, player_entity, chase_speed=3, patrol_speed=1):
        self.minotaur = minotaur_entity
        self.player = player_entity
        self.chase_speed = chase_speed
        self.patrol_speed = patrol_speed
        self.state = 'patrol'
        self.patrol_target = None
        self.detection_range = 15
        self.attack_range = 2.5
        self.attack_cooldown = 0
        
    def update(self):
        if not hasattr(self.player, 'position') or not spel_bezig:
            return
            
        distance_to_player = distance(self.minotaur.position, self.player.position)
        
        # Check if player is in range
        if distance_to_player < self.detection_range:
            self.state = 'chase'
        elif distance_to_player > self.detection_range * 1.5:
            self.state = 'patrol'
        
        if self.state == 'chase':
            self._chase_player()
        else:
            self._patrol()
        
        # Update attack cooldown
        if self.attack_cooldown > 0:
            self.attack_cooldown -= time.dt
    
    def _chase_player(self):
        """Move toward player"""
        direction = (self.player.position - self.minotaur.position).normalized()
        new_pos = self.minotaur.position + direction * self.chase_speed * time.dt
        
        # Check for wall collision before moving
        if self._can_move_to(new_pos):
            self.minotaur.position = new_pos
        
        # Look at player
        self.minotaur.look_at(self.player.position)
        
        # Check for attack range
        if distance(self.minotaur.position, self.player.position) < self.attack_range:
            self._attack()
    
    def _patrol(self):
        """Wander around when not chasing"""
        if self.patrol_target is None or distance(self.minotaur.position, self.patrol_target) < 1:
            # Pick new random point
            self.patrol_target = Vec3(
                random.uniform(10, maze_width - 10),
                self.minotaur.y,
                random.uniform(10, maze_depth - 10)
            )
        
        direction = (self.patrol_target - self.minotaur.position).normalized()
        new_pos = self.minotaur.position + direction * self.patrol_speed * time.dt
        
        # Check for wall collision before moving
        if self._can_move_to(new_pos):
            self.minotaur.position = new_pos
            self.minotaur.look_at(self.patrol_target)
        else:
            # Hit a wall, pick new target
            self.patrol_target = None
    
    def _can_move_to(self, position):
        """Check if minotaur can move to this position (no wall collision)"""
        # Convert world position to maze grid
        grid_x = int(position.x)
        grid_z = int(position.z)
        
        # Check bounds
        if grid_x < 0 or grid_x >= maze_width or grid_z < 0 or grid_z >= maze_depth:
            return False
        
        # Check if it's a wall (1 = wall, 0 = path)
        if expanded_maze[grid_z][grid_x] == 1:
            return False
        
        return True
    
    def _attack(self):
        """Attack the player"""
        global player_lives, hearts
        
        if self.attack_cooldown <= 0:
            print("MINOTAUR ATTACKS!")
            player_lives -= 1
            self.attack_cooldown = 2.0  # 2 second cooldown
            
            # Remove a heart
            if len(hearts) > 0:
                h = hearts.pop()
                destroy(h)
            
            # Check game over
            if player_lives <= 0:
                print("GAME OVER!")
                global spel_bezig
                spel_bezig = False
                title_parent.enabled = True
                mouse.visible = True
                minimap_parent.enabled = False
                player.enabled = False

# ---------------------------
# WERELD BOUWEN
# ---------------------------
ground = Entity(model='quad', scale=(maze_width, maze_depth), position=(maze_width/2, 0, maze_depth/2),
                rotation_x=90, texture='kasseien.png', collider='box')
ground.texture_scale = (maze_width, maze_depth)

wall_parent = Entity(model=None)
for z in range(maze_depth):
    x = 0
    while x < maze_width:
        if expanded_maze[z][x] == 1:
            start = x
            while x < maze_width and expanded_maze[z][x] == 1: x += 1
            length = x - start
            Entity(parent=wall_parent, model='cube', position=(start + length/2, 2.5, z+0.5), 
                   scale=(length, 5, 1), texture='muur.png', texture_scale=(length, 5), collider='box')
        else: x += 1

# Create the optimized minotaur
minotaur = create_minotaur(position=(61.5, 2.5, 61.5))  # Raised to 2.5

# ---------------------------
# SHIELD (Pickup item)
# ---------------------------
def create_shield(position=(70, 1, 70)):
    """Creates a Greek shield (aspis) that can be picked up"""
    shield = Entity(model=None, position=position)
    
    # Main shield circle (bronze texture)
    main = Entity(parent=shield, model='sphere', texture='shield_bronze.png', 
                  scale=(1.2, 1.2, 0.2), rotation=(0, 0, 0))
    
    # Center boss (raised center - darker bronze)
    boss = Entity(parent=shield, model='sphere', texture='sword_bronze.png', 
                  scale=(0.4, 0.4, 0.3), position=(0, 0, 0.1))
    
    # Decorative rings (dark metal)
    for r in [0.6, 0.9]:
        Entity(parent=shield, model='sphere', texture='sword_dark.png', 
               scale=(r, r, 0.15), position=(0, 0, 0.05))
    
    shield.collider = 'box'
    shield.is_shield = True
    shield.is_picked_up = False
    
    # Make it slowly rotate
    shield.animate_rotation_y(360, duration=4, loop=True)
    
    return shield

# Create the shield
greek_shield = create_shield(position=(70, 1, 70))


# ---------------------------
# SPELER
# ---------------------------
player = FirstPersonController(x=4.5, y=2, z=4.5, speed=5, origin_y=-.5, model='cube')

for i in range(player_lives):
    heart = Entity(parent=camera.ui, model='quad', texture='hartje.png', color=color.red, scale=0.05, position=(-0.85 + i*0.08, 0.45))
    hearts.append(heart)

# ---------------------------
# MINI-MAP SETUP
# ---------------------------
minimap_scale = 0.25
minimap_offset = Vec2(-0.82, 0.42)

def world_to_minimap(world_pos):
    rel_x = world_pos.x / maze_width
    rel_z = world_pos.z / maze_depth
    map_x = minimap_offset.x + (rel_x * minimap_scale)
    map_y = minimap_offset.y - (rel_z * minimap_scale)
    return Vec2(map_x, map_y)

minimap_parent = Entity(parent=camera.ui, enabled=False, z=-10)

minimap_bg = Entity(
    parent=minimap_parent, 
    model='quad', 
    color=color.black66, 
    scale=minimap_scale, 
    origin=(-0.5, 0.5), 
    position=minimap_offset,
    z=1
)

# Draw walls according to the new expanded_maze
for z in range(0, maze_depth, 3):
    for x in range(0, maze_width, 3):
        if expanded_maze[z][x] == 1:
            Entity(
                parent=minimap_parent,
                model='quad',
                scale=minimap_scale / (maze_width / 3),
                color=color.gray,
                position=world_to_minimap(Vec3(x, 0, z)),
                z=0.5
            )

# Player, Minotaur, Shield dots remain unchanged
player_dot = Entity(parent=minimap_parent, model='quad', scale=0.015, color=color.green, z=-1)
minotaur_dot = Entity(parent=minimap_parent, model='sphere', scale=0.015, color=color.red, z=-1)
shield_dot = Entity(parent=minimap_parent, model='sphere', scale=0.012, color=color.yellow, z=-1)

# ---------------------------
# ZWAARD (Using textures for colors)
# ---------------------------
# Main sword entity (parent for all parts)
sword_parent = Entity(parent=camera, position=(0.4, -0.15, 0.5), rotation=(20, -10, 0), scale=1.8)

# Blade (silver texture)
for i in range(6):
    width = 0.08 - (i * 0.01)
    y_pos = i * 0.08
    Entity(parent=sword_parent, model='cube', texture='sword_silver.png', 
           scale=(width, 0.08, 0.02), position=(0, y_pos, 0))

# Blade tip
Entity(parent=sword_parent, model='cube', texture='sword_silver.png',
       scale=(0.02, 0.05, 0.02), position=(0, 0.52, 0))

# Fuller (darker groove)
for i in range(5):
    y_pos = i * 0.08 + 0.04
    Entity(parent=sword_parent, model='cube', texture='sword_dark.png', 
           scale=(0.015, 0.08, 0.025), position=(0, y_pos, 0))

# Crossguard (bronze texture)
Entity(parent=sword_parent, model='cube', texture='sword_bronze.png', 
       scale=(0.3, 0.03, 0.03), position=(0, -0.05, 0))

# Crossguard ends (bronze balls)
Entity(parent=sword_parent, model='sphere', texture='sword_bronze.png', 
       scale=0.04, position=(-0.15, -0.05, 0))
Entity(parent=sword_parent, model='sphere', texture='sword_bronze.png', 
       scale=0.04, position=(0.15, -0.05, 0))

# Handle/Grip (brown texture)
for i in range(4):
    y_pos = -0.1 - (i * 0.05)
    Entity(parent=sword_parent, model='cube', texture='sword_brown.png', 
           scale=(0.045, 0.045, 0.045), position=(0, y_pos, 0))
    if i < 3:
        Entity(parent=sword_parent, model='cube', texture='sword_dark.png', 
               scale=(0.05, 0.01, 0.05), position=(0, y_pos - 0.022, 0))

# Pommel (bronze ball)
Entity(parent=sword_parent, model='sphere', texture='sword_bronze.png', 
       scale=0.06, position=(0, -0.32, 0))

# Keep reference for animation
sword = sword_parent

sword_attacking = False

def swing_sword():
    global sword_attacking
    if sword_attacking:
        return
    
    sword_attacking = True
    sword.animate_rotation((60, -20, 10), duration=0.1)
    invoke(setattr, sword, 'rotation', (30, -20, 10), delay=0.2)
    
    def reset_attack():
        global sword_attacking
        sword_attacking = False
    
    invoke(reset_attack, delay=0.2)
    
    # Check if hit minotaur
def direction_to_minotaur():
        return (minotaur.position - player.position).normalized()
    
forward = player.forward

# Dot product check (must be looking at minotaur)
if distance(player.position, minotaur.position) < 3 and forward.dot(direction_to_minotaur()) > 0.6:
        if not hasattr(minotaur, 'health'):
            minotaur.health = 5  # Minotaur starts with 5 health
        
        minotaur.health -= 1
        print(f"HIT THE MINOTAUR! Health remaining: {minotaur.health}")
        
        # Minotaur dies
        if minotaur.health <= 0:
            print("MINOTAUR DEFEATED! Return to the start to win!")
            minotaur.visible = False
            minotaur.collider = None
            minotaur.position = Vec3(0, -100, 0)  # Move far away
            controls_text.text = "Minotaur defeated! Return to the start to WIN!"
            minotaur.is_dead = True



# Initialize AI
minotaur_ai = None

def start_game():
    global spel_bezig, last_player_pos, minotaur_ai, player_lives, hearts
    spel_bezig = True
    title_parent.enabled = False
    mouse.visible = False
    player.enabled = True
    last_player_pos = Vec3(player.position)
    minimap_parent.enabled = True
    
    # Reset player lives and hearts
    player_lives = 3
    for h in hearts:
        destroy(h)
    hearts.clear()
    for i in range(player_lives):
        heart = Entity(parent=camera.ui, model='quad', texture='hartje.png', color=color.red, scale=0.05, position=(-0.85 + i*0.08, 0.45))
        hearts.append(heart)
    
    # Reset minotaur
    minotaur.position = Vec3(61.5, 2.5, 61.5)  # Raised to 2.5
    minotaur.visible = True
    minotaur.collider = 'box'
    minotaur.health = 5
    minotaur.is_dead = False
    
    # Reset controls text
    controls_text.text = "[WASD] Lopen | [Muis links] Aanvallen | [R] Schild oppakken | [T] Kaart | [ESC] Menu"
    
    # Initialize AI
    minotaur_ai = MinotaurAI(minotaur, player, chase_speed=3)

start_button = Button(parent=title_parent, text='Start', scale=(0.25,0.12), position=(0,0), on_click=start_game)
quit_button = Button(parent=title_parent, text='Quit', scale=(0.25,0.12), position=(0,-0.18), on_click=lambda: application.quit())

# ---------------------------
# UPDATE LOOP
# ---------------------------
def update():
    global thread_timer, last_player_pos, spel_bezig
    
    if not spel_bezig:
        return

    # Update AI
    if minotaur_ai:
        minotaur_ai.update()
    
    # Check win condition - player at start after killing minotaur
    if hasattr(minotaur, 'is_dead') and minotaur.is_dead:
        if distance(player.position, Vec3(4.5, 2, 4.5)) < 5:  # Near starting position
            print("YOU WIN! You defeated the Minotaur and escaped the labyrinth!")
            spel_bezig = False
            title_text.text = "VICTORY!\nYou defeated the Minotaur!"
            title_parent.enabled = True
            mouse.visible = True
            minimap_parent.enabled = False
            player.enabled = False

    # Update map positions
    player_dot.position = world_to_minimap(player.position)
    player_dot.rotation_z = -player.rotation_y + 180
    
    # Always show minotaur dot (even if dead, helps player navigate)
    if hasattr(minotaur, 'is_dead') and minotaur.is_dead:
        minotaur_dot.color = color.gray  # Gray out when dead
    else:
        minotaur_dot.color = color.red
    minotaur_dot.position = world_to_minimap(minotaur.position)
    
    # Show shield dot if not picked up
    if not greek_shield.is_picked_up:
        shield_dot.visible = True
        shield_dot.position = world_to_minimap(greek_shield.position)
    else:
        shield_dot.visible = False

    # Ariadne thread
    thread_timer += time.dt
    if (player.position - last_player_pos).length() > 0.5 and thread_timer > 0.3:
        thread_timer = 0
        p = Entity(model='sphere', scale=0.1, color=color.red, position=player.position + Vec3(0,0.1,0))
        thread_points.append(p)
        if len(thread_points) > 200:
            destroy(thread_points.pop(0))
        last_player_pos = Vec3(player.position)

# ---------------------------
# INPUT LOGICA
# ---------------------------
def input(key):
    global spel_bezig
    
    if not spel_bezig:
        return

    if key == 't':
        minimap_parent.enabled = not minimap_parent.enabled

    if key == 'left mouse down':
        swing_sword()
    
    # Pick up shield with R key
    if key == 'r':
        if hasattr(greek_shield, 'is_shield') and not greek_shield.is_picked_up:
            dist = distance(player.position, greek_shield.position)
            if dist < 3:
                # Equip shield to player
                greek_shield.is_picked_up = True
                greek_shield.parent = camera
                greek_shield.position = (-0.4, -0.2, 0.5)
                greek_shield.scale = 0.4
                greek_shield.rotation = (0, 0, 0)
                print("Shield equipped! You have extra protection!")
                controls_text.text = "Shield equipped! Press R to drop it."
        elif greek_shield.is_picked_up:
            # Drop shield
            greek_shield.is_picked_up = False
            greek_shield.parent = scene
            greek_shield.position = player.position + Vec3(1, 1, 0)
            greek_shield.scale = 1
            controls_text.text = "[WASD] Lopen | [Muis links] Aanvallen | [R] Schild oppakken | [T] Kaart | [ESC] Menu"

    if key == 'escape':
        spel_bezig = False
        title_parent.enabled = True
        mouse.visible = True
        minimap_parent.enabled = False
        player.enabled = False

# Strong fog settings
scene.fog_density = 0.08  # Double the original density
scene.fog_color = color.black

app.run()