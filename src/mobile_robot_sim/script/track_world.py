import math
from pathlib import Path

# Track dimensions (meters)

LANE_LENGTH = 2.0
NUM_LANES = 6
GAP_BETWEEN_LANES = 0.60
TURN_RADIUS = 0.50
TRACK_WIDTH = 0.40
TRACK_THICKNESS = 0.01
ARC_SEGMENTS = 24

# This makes the geometry fit:
# center spacing = track width + gap = 1.0 m
CENTER_SPACING = TRACK_WIDTH + GAP_BETWEEN_LANES

# Lane centers in x
lane_x = [(-2.5 + i) * CENTER_SPACING for i in range(NUM_LANES)]

# Straights go from y=-1.0 to y=+1.0
Y_BOTTOM = -LANE_LENGTH / 2.0
Y_TOP = LANE_LENGTH / 2.0

OUT = Path("/home/nour/design2_ws/src/mobile_robot_sim/worlds/snake_track_world.sdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

def box_visual(name, x, y, z, sx, sy, sz, yaw, color):
    return f"""
      <visual name="{name}">
        <pose>{x} {y} {z} 0 0 {yaw}</pose>
        <geometry>
          <box>
            <size>{sx} {sy} {sz}</size>
          </box>
        </geometry>
        <material>
          <ambient>{color}</ambient>
          <diffuse>{color}</diffuse>
        </material>
      </visual>
    """

def arc_segments(name_prefix, cx, cy, r, theta_start, theta_end, n, width, thickness, color):
    parts = []
    dtheta = (theta_end - theta_start) / n
    seg_len = abs(r * dtheta) * 1.05  # tiny overlap so no gaps
    for i in range(n):
        theta = theta_start + (i + 0.5) * dtheta
        x = cx + r * math.cos(theta)
        y = cy + r * math.sin(theta)
        yaw = theta - math.pi / 2.0
        parts.append(
            box_visual(
                f"{name_prefix}_{i}",
                x, y, thickness / 2.0,
                seg_len, width, thickness,
                yaw,
                color
            )
        )
    return "".join(parts)

track_color = "0.1 0.6 1.0 1"   # blue track
floor_color = "0.95 0.95 0.95 1"

visuals = []

# Floor
visuals.append(box_visual(
    "floor",
    0, 0, -TRACK_THICKNESS / 2.0,
    8.0, 6.0, TRACK_THICKNESS,
    0.0,
    floor_color
))

# 6 vertical straight lanes
for i, x in enumerate(lane_x):
    visuals.append(box_visual(
        f"lane_{i+1}",
        x, 0.0, TRACK_THICKNESS / 2.0,
        TRACK_WIDTH, LANE_LENGTH, TRACK_THICKNESS,
        0.0,
        track_color
    ))

# 5 U-turns
# top, bottom, top, bottom, top
for i in range(NUM_LANES - 1):
    cx = (lane_x[i] + lane_x[i+1]) / 2.0

    if i % 2 == 0:
        # top U-turn bulging upward
        cy = Y_TOP
        visuals.append(
            arc_segments(
                f"uturn_top_{i+1}",
                cx, cy, TURN_RADIUS,
                math.pi, 0.0,
                ARC_SEGMENTS,
                TRACK_WIDTH, TRACK_THICKNESS,
                track_color
            )
        )
    else:
        # bottom U-turn bulging downward
        cy = Y_BOTTOM
        visuals.append(
            arc_segments(
                f"uturn_bottom_{i+1}",
                cx, cy, TURN_RADIUS,
                0.0, -math.pi,
                ARC_SEGMENTS,
                TRACK_WIDTH, TRACK_THICKNESS,
                track_color
            )
        )

world = f"""<?xml version="1.0" ?>
<sdf version="1.8">
  <world name="snake_track_world">
    <plugin
      filename="gz-sim-physics-system"
      name="gz::sim::systems::Physics">
    </plugin>
    <plugin
      filename="gz-sim-user-commands-system"
      name="gz::sim::systems::UserCommands">
    </plugin>
    <plugin
      filename="gz-sim-scene-broadcaster-system"
      name="gz::sim::systems::SceneBroadcaster">
    </plugin>

    <light name="sun" type="directional">
      <cast_shadows>false</cast_shadows>
      <pose>0 0 10 0 0 0</pose>
      <diffuse>1 1 1 1</diffuse>
      <specular>0.2 0.2 0.2 1</specular>
      <direction>-0.5 0.1 -1</direction>
    </light>

    <model name="snake_track">
      <static>true</static>
      <link name="track_link">
        {"".join(visuals)}
      </link>
    </model>
  </world>
</sdf>
"""

OUT.write_text(world)
print(f"Written: {OUT}")