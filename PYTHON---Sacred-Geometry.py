import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from itertools import combinations

def draw_circle(ax, center, r):
    c = Circle(center, r, fill=False, linewidth=1)
    ax.add_patch(c)

def hex_centers(radius, rings=2):
    centers = [(0.0, 0.0)]
    if rings == 0:
        return centers
    step = radius
    for q in range(-rings, rings+1):
        rmin = max(-rings, -q-rings)
        rmax = min(rings, -q+rings)
        for s in range(rmin, rmax+1):
            x = step * (q + s/2.0) * np.sqrt(3)
            y = step * (3/2.0) * s
            centers.append((x, y))
    return centers

def plot_seed_of_life(radius=1.0):
    centers = hex_centers(radius, rings=1)
    fig, ax = plt.subplots(figsize=(5,5))
    for (x,y) in centers:
        draw_circle(ax, (x,y), radius)
    ax.set_aspect('equal')
    ax.autoscale_view()
    ax.axis('off')
    ax.set_title('Seed of Life')
    plt.show()

def plot_flower_of_life(radius=1.0, rings=3):
    centers = hex_centers(radius, rings=rings)
    fig, ax = plt.subplots(figsize=(6,6))
    for (x,y) in centers:
        draw_circle(ax, (x,y), radius)
    ax.set_aspect('equal')
    ax.autoscale_view()
    ax.axis('off')
    ax.set_title('Flower of Life (rings={})'.format(rings))
    plt.show()
    return centers

def plot_metatron_like(centers, connect_threshold=2.05):
    pts = np.array(centers)
    fig, ax = plt.subplots(figsize=(6,6))
    for (x,y) in centers:
        ax.plot(x, y, marker='o', markersize=3)
    for (i, j) in combinations(range(len(pts)), 2):
        p, q = pts[i], pts[j]
        dist = np.linalg.norm(p - q)
        if dist <= connect_threshold:
            ax.plot([p[0], q[0]], [p[1], q[1]], linewidth=0.8)
    ax.set_aspect('equal')
    ax.autoscale_view()
    ax.axis('off')
    ax.set_title("Metatron-like connections (threshold={})".format(connect_threshold))
    plt.show()

# Example run:
plot_seed_of_life(radius=1.0)
centers = plot_flower_of_life(radius=1.0, rings=3)
plot_metatron_like(centers, connect_threshold=2.05)
